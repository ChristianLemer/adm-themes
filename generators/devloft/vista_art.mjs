// Dev Loft's vista: wooded hills under a mountain range (docs/theme-packs.md "The vista", "The sky"), vista3d "terrain".
// Run from the Administratum root: node <this file>. Slots: 1 the woods, 2 the hills, 3 the rock, 4 the snow, 5 the sky bodies.
import fs from 'node:fs';
import { writeSheet, sheet } from '../workplace/kit.mjs';
const { SIZES, NAMES, ANCHORS, HORIZON, lcg, int, Layer } = await import(process.cwd() + '/tools/vista_art/kit.mjs');
const { checkVista } = await import(process.cwd() + '/ui/artcheck.js');
const wrap = (x, c, W) => ((((x - c) % W) + W + W / 2) % W) - W / 2;
function range() { // the mountains: overlapping peaks, the high ones under snow
  const r = lcg(0xde01), [W, H] = SIZES.far, hz = HORIZON.far, L = new Layer(W, H), top = Array(W).fill(6);
  for (let i = 0; i < 9; i++) { const c = Math.round((i + .2 + .6 * r()) * W / 9), h = int(r, 26, 64), s = .7 + .6 * r(); for (let x = 0; x < W; x++) top[x] = Math.max(top[x], Math.round(h - Math.abs(wrap(x, c, W)) * s)); }
  for (let x = 0; x < W; x++) for (let y = hz - top[x]; y < H; y++) { const up = hz - y; L.set(x, y, up > 40 + 3 * Math.sin(x * .9) ? '4' : up > 16 + 3 * Math.sin(x * .5) ? '3' : '2'); }
  return L.rows();
}
function hills(name, seed, base, amp, firs, [h0, h1]) { // rolling ground, firs standing on it
  const r = lcg(seed), [W, H] = SIZES[name], hz = HORIZON[name], L = new Layer(W, H), k = 2 * Math.PI / W, g = x => Math.round(base + amp * (Math.sin(x * k * 3 + 1) + .5 * Math.sin(x * k * 7)));
  for (let x = 0; x < W; x++) for (let y = hz - g(x); y < H; y++) L.set(x, y, '2');
  for (let i = 0; i < firs; i++) {
    const c = Math.min(W - 16, Math.max(16, Math.round((i + r()) * W / firs))), h = int(r, h0, h1), y0 = hz - g((c + W) % W) + 3;
    for (let y = 0; y < h; y++) { const tier = h / 3, w = Math.round(1 + (y / h) * h * .2 + (y % tier) / tier * h * .1); for (let x = -w; x <= w; x++) L.set(c + x, y0 - h + y, '1'); }
  }
  return L.rows();
}
function low() { // the woods from above, clearings between: round crowns, all of one size since it repeats down the screen
  const r = lcg(0xde04), [W, H] = SIZES.low, L = new Layer(W, H); L.fill(0, 0, W, H, '2');
  for (let i = 0; i < 420; i++) { const cx = int(r, 0, W - 1), cy = int(r, 4, H - 5), R = int(r, 2, 4); if (Math.sin(cx * 2 * Math.PI * 3 / W) + Math.sin(cy * .17) > .9) continue; for (let y = -R; y <= R; y++) for (let x = -R; x <= R; x++) if (x * x + y * y <= R * R) L.set(cx + x, cy + y, '1'); }
  return L.rows();
}
const base = sheet('vista', 'workplace'), sky = { 'sky sun': base.frames['sky sun'], 'sky moon': base.frames['sky moon'] };
const frames = { far: range(), mid: hills('mid', 0xde02, 18, 7, 46, [16, 30]), near: hills('near', 0xde03, 10, 5, 34, [22, 42]), low: low(), ...sky }, anchors = { ...ANCHORS, 'sky sun': base.meta.anchors['sky sun'], 'sky moon': base.meta.anchors['sky moon'], stars: { density: 0.003 } };
const ink = JSON.parse(fs.readFileSync('ui/art/devloft/theme.json', 'utf8')).ink, bad = checkVista({ frames, anchors }, { day: ink.vistaDay, night: ink.vistaNight });
if (bad.length) throw Error(bad.join('\n'));
writeSheet('devloft/vista', frames, [NAMES, Object.keys(sky)], { app: 'adm-themes generators/devloft/vista_art.mjs', anchors }); console.log('vista');
