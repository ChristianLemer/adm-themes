// Head Office's furniture, drawn flat: white desks with their felt partition (E), screens, phones and binders; the server
// racks; the manager's walnut desk (i, dark Z); filing cabinets; lamps; the coffee machine; archive boxes (K); and
// faces.json, how the 2.5D and 3D views cut these drawings into volumes. What stays the lab's own drawing: the walls, floor,
// doors, pipes, gate, lift, letter box, team screens. Run from the Administratum root: node <this file>.
import fs from 'node:fs';
import { flat, redraw, sheet } from './kit.mjs';
const app = 'furniture.mjs';

const binder = (g, x, y, h, c) => g.box(x, y, 5, h, c).rect(x + 1, y + 2, 3, 3, 'p');
const mug = (g, x, y, c = 'p') => g.box(x, y, 5, 5, c).set(x + 5, y + 2, 'k');
function monitor(g, x, y) { g.box(x, y, 16, 11, 'C').rect(x + 6, y + 11, 4, 2, 'm').rect(x + 3, y + 12, 10, 1, 'm'); }
function desk() { // 64 x 42: the partition behind, the top at 18, drawers on the right
  const g = flat(64, 42);
  g.box(0, 2, 64, 17, 'E').rect(1, 3, 62, 2, 'h'); monitor(g, 16, 4); g.rect(5, 7, 4, 4, 'f').rect(10, 8, 4, 4, 'p'); mug(g, 6, 13);
  g.box(35, 13, 11, 5, 'C').rect(41, 14, 4, 2, 'c'); binder(g, 50, 6, 12, 'u'); binder(g, 54, 6, 12, 'J');
  g.box(0, 18, 64, 4, 'w'); g.box(2, 21, 4, 21, 'h').box(44, 21, 18, 20, 'h').hline(45, 60, 27, 'k').hline(45, 60, 34, 'k');
  for (const y of [23, 30, 37]) g.hline(50, 55, y, 'M'); g.rect(6, 22, 38, 6, 'h').hline(6, 43, 28, 'k'); return g.rows();
}
function lectern() {
  const g = flat(44, 42);
  g.box(0, 2, 44, 17, 'E').rect(1, 3, 42, 2, 'h'); monitor(g, 4, 4); mug(g, 23, 13); binder(g, 34, 6, 12, 'u'); g.rect(26, 7, 4, 4, 'f');
  g.box(0, 18, 44, 4, 'w'); g.box(2, 21, 4, 21, 'h').box(28, 21, 14, 20, 'h').hline(29, 40, 27, 'k').hline(29, 40, 34, 'k');
  for (const y of [23, 30, 37]) g.hline(33, 36, y, 'M'); g.rect(6, 22, 22, 6, 'h').hline(6, 27, 28, 'k'); return g.rows();
}
function console_() { // an open laptop on a small table; the screen's anchor 6 3 15 7
  const g = flat(28, 20); g.box(4, 1, 19, 11, 'C').box(3, 11, 21, 3, 'h').box(1, 13, 26, 3, 'w').box(3, 15, 3, 5, 'h').box(22, 15, 3, 5, 'h'); return g.rows();
}
redraw('workstations', { DESK: desk(), LECTERN: lectern(), CONSOLE: console_() }, { app });

function cogitator() { // 164 x 100: a rack each side, the dashboards between, where the lab has its tanks and screens
  const g = flat(164, 100);
  for (const x of [4, 130]) {
    g.box(x, 6, 28, 82, 'M').rect(x + 2, 8, 24, 78, 'C');
    for (let k = 0; k < 11; k++) { const y = 9 + k * 7; if (k === 3 || k === 6) continue; g.rect(x + 3, y, 22, 5, 'V').rect(x + 4, y + 2, 2, 1, k % 3 ? 'v' : 'c').rect(x + 7, y + 2, 2, 1, 'v').rect(x + 13, y + 1, 11, 1, 'M').rect(x + 13, y + 3, 11, 1, 'M'); }
    for (const y of [32, 54]) g.disc(x + 14, y, 5, 5, 'M').disc(x + 14, y, 3.5, 3.5, 'C');
  }
  g.box(28, 20, 108, 68, 'w').box(31, 24, 28, 23, 'C').box(63, 24, 38, 39, 'C').box(105, 24, 28, 23, 'C').box(63, 64, 38, 5, 'M');
  for (const x of [34, 66, 98]) { g.box(x, 72, 30, 15, 'h').hline(x + 12, x + 17, 75, 'M'); }
  for (const x of [41, 116]) g.box(x, 0, 7, 21, 'm');
  g.box(28, 50, 34, 10, 'h').box(102, 50, 34, 10, 'h').box(0, 88, 164, 12, 'M'); return g.rows();
}
redraw('cogitator', { COGITATOR: cogitator() }, { app });

const clock = () => { const g = flat(40, 36); g.disc(20, 18, 17, 17, 'k').disc(20, 18, 15.5, 15.5, 'p'); for (let k = 0; k < 12; k++) { const a = k * Math.PI / 6; g.rect(Math.round(19.5 + 13 * Math.sin(a)), Math.round(17.5 - 13 * Math.cos(a)), k % 3 ? 1 : 2, k % 3 ? 1 : 2, 'k'); } g.rect(19, 7, 2, 12, 'k').rect(20, 17, 8, 2, 'k').rect(19, 17, 3, 3, 'u'); return g.rows(); };
function sanctum() {
  const t = flat(40, 40); t.box(9, 0, 22, 12, 'C').box(8, 11, 24, 12, 'C').box(4, 22, 32, 7, 'C').box(3, 17, 5, 8, 'M').box(32, 17, 5, 8, 'M').rect(18, 29, 4, 6, 'm').box(8, 34, 24, 4, 'm').rect(8, 38, 3, 2, 'k').rect(29, 38, 3, 2, 'k');
  const d = flat(88, 26); d.box(0, 0, 88, 5, 'i').box(2, 4, 84, 20, 'i').box(6, 8, 18, 13, 'Z').box(64, 8, 18, 13, 'Z').box(28, 8, 32, 13, 'Z').box(36, 1, 16, 5, 'g').rect(4, 24, 6, 2, 'k').rect(78, 24, 6, 2, 'k');
  const s = flat(12, 20); s.rect(5, 0, 2, 6, 'k').box(1, 6, 10, 12, 'p').rect(3, 9, 6, 1, 'u').rect(3, 11, 6, 1, 'm').box(3, 13, 6, 4, 'u');
  return { THRONE: t.rows(), LORD_DESK: d.rows(), COG_MECH: clock(), SEAL: s.rows() };
}
redraw('sanctum', sanctum(), { app });

function cabinets(b) { // 64 x 42: binders on top of three rows of drawers; b: two rows of binders over cupboards
  const g = flat(64, 42), row = (y, off) => { for (let k = 0; k < 12; k++) if ((k + off) % 7 !== 5) g.box(2 + k * 5, y, 6, 14, 'uJmxuJpumJux'[(k + off) % 12]).rect(4 + k * 5, y + 3, 2, 4, 'p'); };
  g.box(0, 0, 64, 42, 'h'); g.rect(1, 1, 62, 14, 'S'); row(2, b ? 3 : 0); g.box(0, 15, 64, 3, 'w');
  if (b) { g.rect(1, 18, 62, 13, 'S'); row(17, 6); g.box(0, 30, 64, 3, 'w'); }
  const y0 = b ? 32 : 17, n = b ? 1 : 3; for (let x = 0; x < 4; x++) for (let k = 0; k < n; k++) g.box(x * 16 - (x ? 1 : 0), y0 + k * 8, 17, 9, 'h').hline(x * 16 + 5, x * 16 + 10, y0 + 3 + k * 8, 'M');
  g.hline(0, 63, 41, 'k').vline(63, 0, 41, 'k'); return g.rows();
}
const charts = () => { const g = flat(26, 100); for (const [y, h] of [[2, 30], [35, 30], [68, 30]]) g.box(2, y, 22, h, 'm').box(3, y + 1, 20, h - 2, 'p').rect(6, y + 4, 9, 2, 'u'); [5, 8, 7, 12, 15].forEach((h, i) => g.rect(6 + i * 3, 28 - h, 2, h, i === 4 ? 'u' : 'J')); for (let i = 0; i < 14; i++) g.rect(6 + i, 58 - Math.round(i * .8 + 2 * Math.sin(i)), 1, 2, 'J'); g.disc(13, 85, 7, 7, 'J').rect(13, 78, 7, 7, 'u'); return g.rows(); };
const trellis = () => { const g = flat(26, 100); for (const x of [6, 13, 20]) g.vline(x, 2, 90, 'm'); for (let y = 8; y < 88; y += 16) g.hline(4, 22, y, 'm'); for (let k = 0; k < 46; k++) { const x = 4 + (k * 7) % 17, y = 4 + Math.round(k * 1.84); g.rect(x, y, 4, 3, 'v').hline(x + 1, x + 2, y + 1, k % 3 ? 'v' : 'J'); } g.box(3, 88, 20, 12, 'u'); return g.rows(); };
const glass = n => sheet('walls').frames[n].map(r => r.replaceAll('x', 'g')); // the lab's window, its panes in the plain glass slot: in 3D their frame takes the slot's own colour
const board = () => { const g = flat(24, 30); g.box(1, 0, 22, 25, 'h').rect(3, 3, 18, 20, 'p').rect(5, 5, 9, 2, 'u'); [4, 7, 6, 11].forEach((h, i) => g.rect(5 + i * 4, 21 - h, 3, h, i === 3 ? 'u' : 'J')); g.rect(4, 25, 2, 5, 'k').rect(18, 25, 2, 5, 'k'); return g.rows(); };
redraw('walls', { SHELF: cabinets(), SHELF_B: cabinets(true), HANGING: charts(), HANGING_B: trellis(), BANNER: board(), GAUGE: (() => { const g = flat(12, 12); g.disc(6, 6, 6, 6, 'k').disc(6, 6, 5, 5, 'p').vline(6, 2, 6, 'k').hline(6, 9, 6, 'k'); return g.rows(); })(), WINDOW: glass('WINDOW'), WINDOW_TALL: glass('WINDOW_TALL') }, { app });

// lamps: the shade is drawn lit in the fire frames, unlit under them
const shade = (g, x, y, w, h, c) => { for (let j = 0; j < h; j++) { const k = Math.round((h - 1 - j) * .3); g.hline(x + k, x + w - 1 - k, y + j, c); } return g; };
const floorLamp = flat(20, 26); floorLamp.rect(9, 7, 2, 16, 'm'); shade(floorLamp, 5, 0, 10, 7, 'p'); floorLamp.rect(5, 23, 10, 2, 'm');
const tableLamp = flat(24, 18); shade(tableLamp, 10, 1, 11, 6, 'p'); tableLamp.rect(15, 7, 2, 3, 'g').rect(2, 2, 2, 6, 'v').rect(5, 1, 2, 7, 'v').rect(0, 4, 2, 3, 'v').rect(7, 4, 2, 3, 'v').rect(2, 8, 6, 8, 'u').rect(9, 10, 14, 2, 'w').rect(10, 12, 2, 5, 'm').rect(20, 12, 2, 5, 'm');
const lit = (w, h, x, y, sw, sh, c) => { const g = flat(w, h); shade(g, x, y, sw, sh, 'f'); g.rect(x + 3, y + 2, sw - 6, sh - 3, c); return g.rows(); };
redraw('fire', { BRAZIER: floorLamp.outline().rows(), CANDLES: tableLamp.outline().rows(), BRAZIER_FIRE_1: lit(10, 9, 1, 2, 10, 7, 'F'), BRAZIER_FIRE_2: lit(10, 9, 1, 2, 10, 7, 'F'), CANDLES_FIRE_1: lit(24, 8, 10, 2, 11, 6, 'F'), CANDLES_FIRE_2: lit(24, 8, 10, 2, 11, 6, 'F') }, { app });

const tag = (h, f) => { const g = flat(8, 15); g.rect(3, 0, 2, 5, 'k'); f(g); return g.rows(); };
redraw('commits', {
  COMMIT_SEAL: tag(15, g => g.box(0, 5, 8, 10, 'u').rect(2, 9, 1, 2, 'p').rect(3, 10, 1, 2, 'p').rect(4, 9, 1, 2, 'p').rect(5, 8, 1, 2, 'p')), // delivered: a tick
  COMMIT_STAMP: (() => { const g = flat(8, 12); g.box(2, 0, 4, 6, 'i').box(0, 5, 8, 4, 'm').box(0, 8, 8, 4, 'u'); return g.rows(); })(),
}, { app });

function coffee() {
  const g = flat(32, 36); g.box(3, 0, 18, 18, 'C').box(6, 2, 10, 5, 'c').box(8, 8, 7, 4, 'h').rect(4, 15, 16, 2, 'm').box(9, 12, 5, 4, 'p').box(23, 9, 6, 9, 'p').hline(24, 27, 12, 'k').hline(24, 27, 15, 'k');
  g.box(0, 17, 32, 4, 'w').box(1, 20, 15, 15, 'h').box(15, 20, 16, 15, 'h').vline(13, 25, 29, 'M').vline(18, 25, 29, 'M').hline(1, 30, 35, 'k'); return g.rows();
}
redraw('refectorium', { RECAFF: coffee() }, { app, swap: { r: 'w', x: 'E' } });

function reams() { const g = flat(36, 14); for (const [x, y, w] of [[1, 9, 16], [2, 5, 15], [19, 9, 16], [18, 5, 16], [20, 1, 15]]) g.box(x, y, w, 5, 'p').hline(x + 1, x + w - 2, y + 3, 'P').rect(x + 6, y + 1, 4, 3, y === 5 ? 'u' : 'J'); return g.rows(); } // paper by the ream
function printer() { const g = flat(28, 24); g.box(2, 0, 24, 6, 'h').box(17, 3, 9, 4, 'C').rect(18, 4, 7, 2, 'c').box(2, 5, 24, 18, 'w').box(5, 8, 14, 4, 'C').rect(7, 10, 10, 3, 'p').box(4, 13, 20, 5, 'h').box(4, 17, 20, 5, 'h').hline(12, 15, 15, 'M').hline(12, 15, 19, 'M').rect(4, 23, 3, 1, 'k').rect(21, 23, 3, 1, 'k'); return g.rows(); }
function boxes() { const g = flat(16, 24); for (const y of [0, 8, 16]) g.box(1, y, 14, 8, 'K').box(0, y, 16, 3, 'K').rect(5, y + 4, 6, 2, 'p'); return g.rows(); }
redraw('clutter', { CRATE: printer(), PAPER_STACK: boxes(), SCROLL_PILE: reams() }, { app, swap: { v: 'J' } });

// the board of the month: the lab's clipboard in navy, its four signs drawn again (a tick, a clock, a bolt, a chart)
const H = sheet('honours').frames.HONOURS.map(r => [...r].map(c => ({ e: 'u', '[': 'u' })[c] ?? c)), signs = [
  g => { for (let i = 0; i < 3; i++) g.rect(3 + i, 6 + i, 1, 2, 'p'); for (let i = 0; i < 4; i++) g.rect(6 + i, 7 - i, 1, 2, 'p'); },
  g => g.rect(5, 3, 1, 4, 'p').rect(5, 6, 4, 1, 'p'),
  g => g.rect(6, 2, 2, 2, 'p').rect(5, 4, 2, 2, 'p').rect(4, 5, 5, 1, 'p').rect(6, 6, 2, 2, 'p').rect(5, 8, 1, 1, 'p'),
  g => g.rect(3, 6, 1, 3, 'p').rect(5, 4, 1, 5, 'p').rect(7, 3, 1, 6, 'p')];
signs.forEach((f, i) => { // the icon's 12 x 12 place is found as the lab's: left of each row's dark cell
  const y0 = 22 + i * 17, x0 = 8; for (let y = y0 - 3; y < y0 + 15; y++) for (let x = 7; x < 21; x++) if (H[y]?.[x] && !['m', '.'].includes(H[y][x]) && x < 20) H[y][x] = 'w';
  const g = flat(12, 12); g.disc(6, 6, 6, 6, 'k').disc(6, 6, 5, 5, ['u', 'J', 'i', 'v'][i]); f(g); g.rows().forEach((r, y) => [...r].forEach((c, x) => c !== '.' && (H[y0 + y][x0 + x] = c)));
});
redraw('honours', { HONOURS: H.map(r => r.join('')) }, { app });

// ---- the volumes
const lab = new URL('../../breakingbad/faces.json', import.meta.url), F = JSON.parse(fs.readFileSync(lab, 'utf8')), O = F.meta.objects, bx = (name, rect, v, d) => ({ name, rect, kind: 'box', v, d }), bill = (name, rect, v) => ({ name, rect, kind: 'bill', v });
O.DESK = { ...O.DESK, details: [bx('partition', [0, 2, 64, 16], 0, 2), bill('monitor', [16, 4, 16, 14], 8), bill('mug', [6, 13, 6, 5], 14), bill('phone', [35, 13, 11, 5], 12), bx('binders', [50, 6, 9, 12], 3, 6)] };
O.LECTERN = { ...O.LECTERN, details: [bx('partition', [0, 2, 44, 16], 0, 2), bill('monitor', [4, 4, 16, 14], 6), bill('mug', [23, 13, 6, 5], 12), bx('binder', [34, 6, 5, 12], 3, 6)] };
O.CONSOLE = { front: [1, 13, 26, 7], d: 10, details: [bill('laptop', [3, 1, 21, 13], 4)] };
O.SHELF = { front: [0, 0, 64, 42], d: 10 }; O.SHELF_B = { front: [0, 0, 64, 42], d: 10 };
O.COGITATOR = { ...O.COGITATOR, details: [bx('cable L', [41, 0, 7, 20], 8, 6), bx('cable R', [116, 0, 7, 20], 8, 6), bx('wall', [28, 20, 108, 68], 6, 18), bx('rack L', [4, 6, 28, 82], 4, 22), bx('rack R', [130, 6, 28, 82], 4, 22)] };
O.CRATE = { details: [bx('printer', [2, 0, 24, 24], 2, 18)] };
O.RECAFF = { front: [0, 17, 32, 19], d: 14, details: [bx('machine', [3, 0, 18, 18], 1, 9), bill('cups', [23, 9, 6, 9], 7)] };
O.COG_MECH = { details: [{ name: 'clock', rect: [2, 0, 36, 36], kind: 'disc', v: 0, t: 2, round: true }] };
O.CANDLES = { details: [bill('all', [0, 0, 24, 18], 6)] }; O.BRAZIER = { details: [bill('lamp', [4, 0, 12, 26], 8)] };
F.meta.note = 'workplace: written by adm-themes generators/workplace/furniture.mjs over the superlab\'s, whose drawn tops it keeps.';
fs.writeFileSync('ui/art/workplace/faces.json', JSON.stringify(F, null, 2) + '\n'); fs.copyFileSync(new URL('../../breakingbad/faces.png', import.meta.url), 'ui/art/workplace/faces.png');
