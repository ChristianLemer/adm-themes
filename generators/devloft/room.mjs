// Dev Loft's room, drawn flat: oak boards (1, joints 2), brick walls (4, 5, mortar 6), oak desks (w, dark Z) without a
// partition, bookshelves, the lead's armchair and trestle desk, the bike, whiteboards, the task boards between the racks, a
// beanbag; and faces.json, the volumes the 2.5D and 3D views cut from the pieces whose shape is not Head Office's.
// Run from the Administratum root: node <this file>.
import fs from 'node:fs';
import { flat, redraw, sheet } from '../workplace/kit.mjs';
const to = { from: 'workplace', to: 'devloft', by: 'devloft', app: 'room.mjs' }, O = n => sheet(n, 'workplace').frames;

const boards = (w, h, joint) => Array.from({ length: h }, (_, y) => Array.from({ length: w }, (_, x) => (y % 8 === 7 || (joint && x === 3) ? '2' : joint === 2 ? '3' : '1')).join(''));
redraw('room-floor', { floor: boards(8, 8), 'floor bolts': boards(8, 8, 1), 'floor vent': boards(8, 8, 2) }, to);
const brick = (a, b, m) => Array.from({ length: 20 }, (_, y) => Array.from({ length: 24 }, (_, x) => { const row = y / 5 | 0, u = (x + (row % 2) * 6) % 24; return y % 5 === 4 || u % 12 === 11 ? m : (row * 2 + (u / 12 | 0)) % 5 === 1 ? b : a; }).join(''));
redraw('room-walls', { wall: brick('4', '8', '6'), 'wall top': brick('4', '8', '6'), 'wall east': brick('5', '4', '9'), 'wall east top': brick('5', '4', '9') }, to);

const plant = (g, x, y) => { g.rect(x + 1, y, 2, 7, 'v').rect(x + 4, y - 1, 2, 8, 'v').rect(x - 1, y + 2, 2, 4, 'v').rect(x + 6, y + 2, 2, 4, 'v').rect(x + 2, y + 2, 3, 5, 'V').box(x, y + 6, 7, 6, 'x'); return g; };
const screen = (g, x, y, w = 16) => g.box(x, y, w, 11, 'C').rect(x + w / 2 - 2, y + 11, 4, 2, 'm').rect(x + w / 2 - 5, y + 12, 10, 1, 'm');
function desk(W) {
  const g = flat(W, 42), big = W === 64;
  screen(g, big ? 16 : 4, 4); if (big) { g.box(35, 1, 10, 15, 'C').rect(37, 4, 6, 1, 'c').rect(37, 7, 4, 1, 'c').rect(37, 10, 5, 1, 'c').rect(39, 16, 3, 2, 'm').box(6, 13, 5, 5, 'J'); plant(g, 51, 6); } else { g.box(23, 13, 5, 5, 'J'); plant(g, 33, 6); }
  g.box(0, 18, W, 4, 'w'); for (const x of [6, W - 11]) g.box(x, 21, 5, 18, 'M').box(x - 4, 38, 13, 4, 'M'); g.rect(11, 23, W - 22, 2, 'M'); return g.rows();
}
function laptopTable() { const g = flat(28, 20); g.box(4, 1, 19, 11, 'C').box(3, 11, 21, 3, 'h').box(1, 13, 26, 3, 'w').rect(4, 16, 2, 4, 'M').rect(22, 16, 2, 4, 'M'); return g.rows(); }
redraw('workstations', { DESK: desk(64), LECTERN: desk(44), CONSOLE: laptopTable() }, to);

const NOTE = 'fxvoJ';
function racks() { // Head Office's racks and dashboards on plywood, notes on two boards where its small counters are
  const g = flat(164, 100); O('cogitator').COGITATOR.forEach((r, y) => [...r].forEach((c, x) => g.set(x, y, c === 'w' ? 'h' : c)));
  for (const x of [30, 104]) { g.box(x, 49, 31, 22, 'p').vline(x + 10, 51, 68, 'm').vline(x + 20, 51, 68, 'm'); for (let i = 0; i < 9; i++) if ((i * 5 + x) % 7) g.rect(x + 3 + (i % 3) * 10, 52 + (i / 3 | 0) * 6, 5, 4, NOTE[(i * 3 + x) % 5]); }
  return g.rows();
}
redraw('cogitator', { COGITATOR: racks() }, to);

function shelf(b) {
  const g = flat(64, 42); g.rect(1, 1, 62, 40, 'S'); let k = b ? 5 : 0;
  for (const [y, h] of [[1, 12], [14, 12], [27, 13]]) for (let x = 3; x < 58;) {
    k++; if ((k * 7 + y) % 11 === 0) { g.rect(x + 1, y + h - 8, 5, 4, 'v').box(x, y + h - 5, 7, 5, 'x'); x += 8; continue; }
    if (y > 20 && k % 5 === 0) { g.box(x, y + 4, 12, h - 4, 'h').hline(x + 4, x + 7, y + 7, 'k'); x += 13; continue; }
    const w = 3 + (k * 5) % 3, t = (k * 3) % 4; g.box(x, y + t, w + 1, h - t, 'xVJupQxJ'[(k * 3) % 8]); x += w;
  }
  for (const y of [0, 13, 26, 39]) g.box(0, y, 64, 3, 'w'); g.box(0, 0, 3, 42, 'M').box(61, 0, 3, 42, 'M'); return g.rows();
}
const wb = (g, x, y, w, h) => { g.box(x, y, w, h, 'p').rect(x + 3, y + 3, 6, 5, 'u').rect(x + 4, y + 4, 4, 3, 'p').rect(x + w - 10, y + 3, 7, 5, 'k').rect(x + w - 9, y + 4, 5, 3, 'p').hline(x + 9, x + w - 11, y + 5, 'k').vline(x + 6, y + 8, y + h - 10, 'k').rect(x + 3, y + h - 9, 7, 6, 'x').rect(x + 4, y + h - 8, 5, 4, 'p').rect(x + w - 9, y + h - 8, 5, 4, 'f'); return g; };
function bike() { // hung by its front wheel, a whiteboard under it
  const g = flat(26, 100), line = (x0, y0, x1, y1, c, t = 2) => { const n = Math.max(Math.abs(x1 - x0), Math.abs(y1 - y0)); for (let i = 0; i <= n; i++) g.rect(Math.round(x0 + (x1 - x0) * i / n), Math.round(y0 + (y1 - y0) * i / n), t, t, c); };
  for (const y of [14, 50]) for (let k = 0; k < 64; k++) { const a = k * Math.PI / 32; g.rect(Math.round(14 + 9 * Math.cos(a)), Math.round(y + 9 * Math.sin(a)), 2, 2, 'k'); }
  line(13, 38, 7, 21, 'J'); line(7, 21, 4, 41, 'J'); line(4, 41, 13, 38, 'J'); line(13, 38, 14, 50, 'J'); line(4, 41, 14, 50, 'J'); line(7, 21, 14, 14, 'J'); g.rect(1, 39, 3, 6, 'i').rect(3, 20, 5, 2, 'k').rect(12, 37, 4, 4, 'k').rect(14, 1, 2, 5, 'k');
  return wb(g, 1, 66, 24, 30).rows();
}
const easel = () => { const g = flat(24, 30); wb(g, 1, 0, 22, 24).rect(4, 24, 2, 6, 'i').rect(18, 24, 2, 6, 'i'); return g.rows(); };
const steel = n => { const g = flat(O('walls')[n][0].length, O('walls')[n].length); g.rect(0, 0, g.w, g.h, 'k').rect(1, 1, g.w - 2, g.h - 2, 'g'); const s = n === 'WINDOW' ? 11 : 14; for (let y = s; y < g.h - 3; y += s) g.hline(0, g.w - 1, y, 'k'); for (const x of [g.w / 3 | 0, g.w * 2 / 3 | 0]) g.vline(x, 0, g.h - 1, 'k'); return g.rows(); };
redraw('walls', { SHELF: shelf(), SHELF_B: shelf(true), HANGING: bike(), BANNER: easel(), WINDOW: steel('WINDOW'), WINDOW_TALL: steel('WINDOW_TALL') }, { ...to, swap: { u: 'x' } });

function chair() { const g = flat(40, 40); g.box(7, 0, 26, 24, 'V').rect(10, 3, 20, 12, 'l').box(5, 22, 30, 9, 'l').box(1, 14, 8, 20, 'V').box(31, 14, 8, 20, 'V').box(5, 30, 30, 5, 'V').rect(5, 35, 3, 5, 'Z').rect(32, 35, 3, 5, 'Z'); return g.rows(); }
function trestles() { const g = flat(88, 26); g.box(0, 0, 88, 5, 'w'); for (const x of [10, 66]) for (let y = 5; y < 26; y++) { const d = y / 5 | 0; g.rect(x + 4 - d, y, 3, 1, 'Z').rect(x + 6 + d, y, 3, 1, 'Z'); if (y === 15) g.rect(x + 2, y, 10, 2, 'Z'); } g.box(36, 1, 16, 5, 'h'); return g.outline().rows(); }
function neon() { const g = flat(40, 36); g.disc(20, 18, 17, 17, 'k').disc(20, 18, 15.5, 15.5, 'i'); for (const [a, s] of [[13, -1], [25, 1]]) g.rect(a, 8, 2, 8, 'f').rect(a + s * 2, 16, 2, 3, 'f').rect(a, 19, 2, 9, 'f').rect(a - s * 2, 7, 3, 2, 'f').rect(a - s * 2, 27, 3, 2, 'f'); g.rect(19, 13, 3, 3, 'c').rect(19, 20, 3, 3, 'c'); return g.rows(); }
function duck() { const g = flat(12, 20); g.disc(6, 7, 3, 3, 'f').rect(1, 9, 10, 6, 'f').rect(5, 6, 1, 1, 'k').rect(8, 7, 3, 2, 'x').box(2, 15, 8, 5, 'Z'); return g.outline().rows(); }
redraw('sanctum', { THRONE: chair(), LORD_DESK: trestles(), COG_MECH: neon(), SEAL: duck() }, to);
function beanbag() { const g = flat(28, 24); g.disc(14, 16, 13, 8, 'J').disc(14, 9, 8, 8.5, 'J'); for (const x of [10, 14, 18]) g.vline(x, 5, 20, 'g'); return g.outline().rows(); }
function pile() { const g = flat(36, 14); g.box(1, 9, 16, 5, 'x').box(19, 9, 16, 5, 'V').box(8, 5, 18, 5, 'p').box(12, 1, 15, 5, 'J'); return g.rows(); }
redraw('clutter', { CRATE: beanbag(), SCROLL_PILE: pile() }, { ...to, swap: { u: 'V' } });

const F = JSON.parse(fs.readFileSync(new URL('../../workplace/faces.json', import.meta.url), 'utf8')), P = F.meta.objects, bill = (name, rect, v) => ({ name, rect, kind: 'bill', v });
const own = {
  CRATE: { details: [bill('beanbag', [0, 0, 28, 24], 10)] },
  DESK: { front: [0, 18, 64, 24], d: P.DESK.d ?? 22, details: [bill('monitor', [16, 4, 16, 14], 6), bill('upright', [35, 1, 10, 17], 6), bill('mug', [6, 13, 6, 5], 14), bill('plant', [50, 5, 9, 13], 8)] },
  LECTERN: { front: [0, 18, 44, 24], d: P.LECTERN.d ?? 22, details: [bill('monitor', [4, 4, 16, 14], 6), bill('mug', [23, 13, 6, 5], 12), bill('plant', [32, 5, 9, 13], 8)] },
};
for (const n of ['DESK', 'LECTERN']) own[n] = { ...P[n], details: own[n].details };
Object.assign(P, own); F.meta.note = 'devloft: written by adm-themes generators/devloft/room.mjs over Head Office\'s.';
fs.writeFileSync('ui/art/devloft/faces.json', JSON.stringify(F, null, 2) + '\n');

// what this theme does not redraw is Head Office's, in its own colours: copied, since a theme with its own people is a whole one
const mine = ['scribe', 'scribe39', 'adept', 'adept39', 'watch', 'watch39', 'magos', 'magos39', 'vista', 'room-floor', 'room-walls', 'workstations', 'cogitator', 'walls', 'sanctum', 'clutter'], from = new URL('../../workplace/', import.meta.url);
for (const n of [...JSON.parse(fs.readFileSync(new URL('theme.json', from), 'utf8')).art.filter(a => !mine.includes(a)), 'faces']) for (const e of n === 'faces' ? ['png'] : ['png', 'json']) fs.copyFileSync(new URL(`${n}.${e}`, from), `ui/art/devloft/${n}.${e}`);
