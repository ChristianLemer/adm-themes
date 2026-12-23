// Head Office's vista: a business district of glass towers seen from high up (docs/theme-packs.md "The vista", "The sky").
// Run from the Administratum root: node <this file>. vista3d "towers", so its contract holds: one span a row, towers two
// clear columns apart, columns 0 and W-1 clear above the horizon, a plain shaft at the foot of each tower.
//   far   a dense line of thin towers
//   mid   towers with setbacks, some stepped at the top, some with a mast
//   near  wide flat roofs with their plant room
//   low   the blocks of roofs and the streets far below
// Slots: 1 2 3 the glass, dark to light; 4 the pale cornices; w a window; 5 the sun and the moon. Seeded.
import fs from 'node:fs';
import { writeSheet } from './kit.mjs';
const { SIZES, NAMES, ANCHORS, HORIZON, lcg, int, Layer } = await import(process.cwd() + '/tools/vista_art/kit.mjs');
const { checkVista } = await import(process.cwd() + '/ui/artcheck.js');

const INK = { far: ['1', '2', '1'], mid: ['2', '4', '1'], near: ['3', '4', '2'] }; // body, cornice, shaded side
function tower(L, r, name, x, w, h) { // x even, w even; from the horizon up
  const hz = HORIZON[name], [body, pale, dark] = INK[name], glass = name !== 'far', steps = w >= 12 ? int(r, 0, 2) : 0;
  let l = x, ww = w, y = hz - 1; const top = hz - h, at = Array.from({ length: steps }, (_, k) => hz - Math.round(h * (0.62 + 0.2 * k)));
  for (; y >= top; y--) {
    if (at.includes(y)) { L.fill(l, y, ww, 1, pale); l += 2; ww -= 4; continue; }
    L.fill(l, y, ww, 1, body); if (glass) L.fill(l + ww - 2, y, 2, 1, dark);
  }
  L.fill(l, top, ww, 1, pale);
  if (glass) for (let wy = (hz - 12) & ~1; wy > top + 3; wy -= 4) { // ribbons of glass, some floors dark
    if (at.some(a => Math.abs(a - wy) < 3) || r() < 0.18) continue;
    for (let wx = x + 2; wx < x + w - 4; wx += 2) if (r() < 0.62 && [0, 1].every(d => L.get(wx + d, wy) === body && L.get(wx + d, wy + 1) === body)) L.fill(wx, wy, 2, 2, 'w');
  }
  const mid = l + ww / 2, roof = r();
  if (name === 'near') { L.fill(mid - 4, top - 4, 8, 4, dark); L.fill(mid - 4, top - 5, 8, 1, pale); }
  else if (roof < 0.35 && ww >= 6) { L.fill(mid - 2, top - 3, 4, 3, dark); L.fill(mid - 1, top - 12, 2, 9, dark); }
  else if (roof < 0.7 && ww >= 6) L.fill(l + 2, top - 3, ww - 4, 3, dark);
}
function city(name, seed, [w0, w1], [h0, h1], [g0, g1]) {
  const r = lcg(seed), [W, H] = SIZES[name], hz = HORIZON[name], L = new Layer(W, H);
  L.fill(0, hz, W, H - hz, INK[name][2]);
  for (let x = 4; ;) { const w = 2 * int(r, w0 / 2, w1 / 2), h = int(r, h0, h1); if (x + w > W - 4) break; tower(L, r, name, x, w, h); x += w + 2 * int(r, g0 / 2, g1 / 2); }
  return L.rows();
}
function low() { // the district from above: blocks of roofs between streets both ways; it repeats down the screen, so all of one size
  const r = lcg(0x0ff4), [W, H] = SIZES.low, L = new Layer(W, H), n = 17; L.fill(0, 0, W, H, '1');
  for (let j = 0; j < 3; j++) for (let i = 0; i < n; i++) {
    const x = Math.round(i * W / n) + 2, y = j * 24 + 2, w = Math.round(W / n) - 5, h = 20, roofs = r();
    if (roofs < 0.2) continue; // a square
    const cut = roofs < 0.65 ? int(r, 10, w - 10) : 0; // one building or two
    for (const [a, b] of cut ? [[0, cut], [cut + 2, w - cut - 2]] : [[0, w]]) { const t = int(r, 0, 6), hh = h - t; L.fill(x + a, y + t, b, hh, '2'); L.fill(x + a, y + t, b, 1, '3'); if (b > 10) L.fill(x + a + 3, y + t + 4, 5, 4, '1'); }
  }
  return L.rows();
}
const disc = (n, cut) => Array.from({ length: n }, (_, y) => Array.from({ length: n }, (_, x) => { const d = (a, b) => Math.hypot(x + .5 - a, y + .5 - b); return d(n / 2, n / 2) <= n / 2 && !(cut && d(n * .78, n * .36) < n * .42) ? '5' : '.'; }).join(''));

const layers = { far: city('far', 0x0ff1, [4, 12], [16, 58], [2, 8]), mid: city('mid', 0x0ff2, [12, 24], [30, 84], [4, 16]), near: city('near', 0x0ff3, [20, 38], [22, 52], [12, 40]), low: low() };
const lab = JSON.parse(fs.readFileSync(new URL('../../breakingbad/vista.json', import.meta.url), 'utf8')).meta.anchors; // the sun and the moon stand where the lab's do
const sky = { 'sky sun': disc(22), 'sky moon': disc(18, true) }, frames = { ...layers, ...sky }, anchors = { ...ANCHORS, 'sky sun': lab['sky sun'], 'sky moon': lab['sky moon'], stars: { density: 0.0015 } };
const ink = JSON.parse(fs.readFileSync('ui/art/workplace/theme.json', 'utf8')).ink, bad = checkVista({ frames, anchors }, { day: ink.vistaDay, night: ink.vistaNight });
if (bad.length) throw Error(bad.join('\n'));
writeSheet('workplace/vista', frames, [NAMES, Object.keys(sky)], { app: 'adm-themes generators/workplace/vista_art.mjs', anchors });
