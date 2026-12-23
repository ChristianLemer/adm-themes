// Shared by Workplace's generators: the flat drawing helper (generators/breakingbad/flat_kit.mjs), the sheet writer of the
// Administratum checkout they are run from, and `sheet`, which reads a sheet already drawn (rows of key.gpl chars), for the
// pieces this world takes as they are from the superlab.
import fs from 'node:fs';
import zlib from 'node:zlib';
export { flat, mirror } from '../breakingbad/flat_kit.mjs';
export const { writeSheet, keyPalette } = await import(process.cwd() + '/tools/sheet_writer.mjs');

const at_ = (world, file) => new URL(`../../${world}/${file}`, import.meta.url);
export function sheet(family, world = 'breakingbad') { // -> { frames: { name: rows }, meta }
  const LAB = at_(world, ''), j = JSON.parse(fs.readFileSync(new URL(`${family}.json`, LAB), 'utf8')), b = fs.readFileSync(new URL(`${family}.png`, LAB));
  let W, H, bits, type, pal, clear; const idat = [];
  for (let p = 8; p < b.length;) {
    const n = b.readUInt32BE(p), t = b.toString('latin1', p + 4, p + 8), d = b.subarray(p + 8, p + 8 + n); p += 12 + n;
    if (t === 'IHDR') { W = d.readUInt32BE(0); H = d.readUInt32BE(4); bits = d[8]; type = d[9]; }
    if (t === 'IDAT') idat.push(d); if (t === 'PLTE') pal = d; if (t === 'tRNS') clear = d;
  }
  const px = bits * { 6: 4, 2: 3, 3: 1, 0: 1 }[type], step = Math.max(1, px >> 3), line = Math.ceil(W * px / 8), raw = zlib.inflateSync(Buffer.concat(idat)), o = Buffer.alloc(line * H);
  for (let y = 0; y < H; y++) for (let i = 0; i < line; i++) { // PNG's five filters undone
    const a = i >= step ? o[y * line + i - step] : 0, u = y ? o[(y - 1) * line + i] : 0, c = i >= step && y ? o[(y - 1) * line + i - step] : 0;
    const pa = Math.abs(u - c), pb = Math.abs(a - c), pc = Math.abs(a + u - 2 * c);
    o[y * line + i] = raw[y * (line + 1) + 1 + i] + [0, a, u, (a + u) >> 1, pa <= pb && pa <= pc ? a : pb <= pc ? u : c][raw[y * (line + 1)]];
  }
  const key = new Map(Object.entries(keyPalette()).map(([k, v]) => [v.join(), k]));
  const at = (x, y) => {
    if (type !== 3) { const i = y * line + x * 4; return o[i + 3] ? key.get([o[i], o[i + 1], o[i + 2]].join()) : '.'; }
    const i = bits === 8 ? o[y * line + x] : (o[y * line + (x * bits >> 3)] >> (8 - bits - (x * bits & 7))) & ((1 << bits) - 1);
    return clear && clear[i] === 0 ? '.' : key.get([pal[i * 3], pal[i * 3 + 1], pal[i * 3 + 2]].join());
  };
  const frames = Object.fromEntries(Object.entries(j.frames).map(([n, { frame: r }]) => [n, Array.from({ length: r.h }, (_, y) => Array.from({ length: r.w }, (_, x) => at(r.x + x, r.y + y)).join(''))]));
  return { frames, meta: j.meta };
}
// a sheet of the lab's (or of the world `from`) with some frames drawn again and some slots changed, written as this world's
// (or the style `to`'s, by its generators in `by`)
export function redraw(family, drawn, { anchors, swap = {}, app, from, to = 'workplace', by = 'workplace' } = {}) {
  const { frames, meta } = sheet(family, from), sw = rows => rows.map(r => [...r].map(c => swap[c] ?? c).join(''));
  const all = { ...Object.fromEntries(Object.entries(frames).map(([n, r]) => [n, sw(r)])), ...drawn };
  for (const [n, r] of Object.entries(drawn)) if (frames[n] && (r.length !== frames[n].length || r[0].length !== frames[n][0].length)) throw Error(`${family} ${n}: ${r[0].length}x${r.length}, want ${frames[n][0].length}x${frames[n].length}`);
  const { W, H } = writeSheet(`${to}/${family}`, all, [Object.keys(all)], { app: `adm-themes generators/${by}/${app}`, anchors: { ...meta.anchors, ...anchors }, tiles: meta.tiles });
  console.log(to, family, `${W}x${H}`);
}
