// Breaking Bad's vista, the desert round the superlab (tools/vista_art/breakingbad.mjs, run as `node tools/vista_art.mjs
// breakingbad` in a workshop checkout where the world's theme.json sits under ui/art/breakingbad/; docs/theme-packs.md
// "The vista", "The sky"). Drawn flat, as the world is: flat fills, no shading inside a shape. No city: vista3d
// "terrain", the layers raised as a relief in 3D.
//   far   the Sandia range across the horizon, a long jagged wall
//   mid   mesas and buttes, flat topped, sheer sided, their pale rims
//   near  the desert close by: low rocks, yuccas and a prickly pear
// Nothing thin stands in the layers (no pylon, no pole): in 3D the relief raises every column to its silhouette's top,
// so a pylon would stand as a needle of rock. The laundry's chimney is a landmark instead (vista39_art.mjs).
//   low   the desert floor: sand with pebbles and dry scrub, small toward the horizon, larger toward the viewer
// Seeded: every run writes the same bytes.
// Slots: 1 2 3 the land, dark to light; 4 the pale rock of the mesas' rims; 5 the sky bodies' light (an extra slot of
// the vista inks); '.' clear.
import { SIZES, HORIZON, lcg, int, Layer } from './kit.mjs';

const wrapDx = (x, cx, W) => ((((x - cx) % W) + W + W / 2) % W) - W / 2;

// fill each column from its top (h px above the horizon) down to the frame's foot
function columns(L, hz, top, c) { for (let x = 0; x < L.W; x++) for (let y = hz - top[x]; y < L.H; y++) L.set(x, y, typeof c === 'function' ? c(x, y, top[x]) : c); }

function far() {
  const r = lcg(0xbb01), [W, H] = SIZES.far, hz = HORIZON.far, L = new Layer(W, H), top = Array(W).fill(4);
  // the range: overlapping triangular peaks with a jagged crest
  for (let i = 0; i < 11; i++) {
    const cx = Math.round(((i + 0.2 + 0.6 * r()) * W) / 11), h = int(r, 14, 38), sl = 0.5 + 0.7 * r();
    for (let x = 0; x < W; x++) top[x] = Math.max(top[x], Math.round(h - Math.abs(wrapDx(x, cx, W)) * sl));
  }
  let v = 0; for (let x = 0; x < W; x++) { if (x % 2 === 0) v = Math.max(-2, Math.min(2, v + int(r, -1, 1))); top[x] = Math.max(2, top[x] + v); }
  columns(L, hz, top, '1');
  return L.rows();
}

// a mesa: a flat top `h` px above the horizon, `w` wide, sheer sides with a scree foot; its rim one row of slot 4
function mesa(top, rim, cx, w, h, W) {
  for (let x = 0; x < W; x++) {
    const d = Math.abs(wrapDx(x, cx, W)), t = d <= w / 2 ? h : d <= w / 2 + 3 ? h - (d - w / 2) * 4 : d <= w / 2 + 10 ? Math.round((h * 0.3) * (1 - (d - w / 2 - 3) / 7)) : 0;
    if (t > top[x]) { top[x] = t; rim[x] = d <= w / 2; }
  }
}
function mid() {
  const r = lcg(0xbb02), [W, H] = SIZES.mid, hz = HORIZON.mid, L = new Layer(W, H), top = Array(W).fill(2), rim = Array(W).fill(false);
  for (const [cx, w, h] of [[60, 70, 34], [190, 34, 22], [300, 90, 40], [430, 26, 30], [500, 40, 16]]) mesa(top, rim, cx, w, h, W);
  columns(L, hz, top, (x, y, t) => (rim[x] && y === hz - t ? '4' : rim[x] && y > hz - t + 3 && y < hz && (hz - y) % 7 === 0 ? '1' : '2')); // the rim, the strata in the cliffs
  return L.rows();
}

// a yucca: a short trunk and a burst of spikes
function yucca(L, x, base, h) {
  for (let k = 0; k < h; k++) L.set(x, base - k, '1');
  for (const [dx, dy] of [[-3, -2], [-2, -3], [-1, -4], [0, -4], [1, -4], [2, -3], [3, -2], [-2, -1], [2, -1]]) for (let k = 0; k <= Math.max(Math.abs(dx), Math.abs(dy)); k++) L.set(x + Math.round(dx * k / 4), base - h + Math.round(dy * k / 4), '2');
}
function near() {
  const r = lcg(0xbb03), [W, H] = SIZES.near, hz = HORIZON.near, L = new Layer(W, H), top = Array(W).fill(3);
  // low rocks and rises
  for (let i = 0; i < 14; i++) { const cx = int(r, 0, W - 1), w = int(r, 8, 30), h = int(r, 4, 14); for (let x = 0; x < W; x++) { const d = Math.abs(wrapDx(x, cx, W)); if (d < w) top[x] = Math.max(top[x], Math.round(h * Math.sqrt(1 - (d / w) ** 2))); } }
  columns(L, hz, top, (x, y, t) => (y === hz - t ? '3' : '1'));
  for (let x = int(r, 14, 24); x < W - 14; x += int(r, 22, 48)) { if (r() < 0.75) yucca(L, x, hz - top[x], int(r, 4, 9)); else { const b = hz - top[x]; L.fill(x - 2, b - 5, 5, 5, '2'); L.fill(x - 4, b - 8, 3, 4, '2'); } }
  return L.rows();
}

function low() {
  const r = lcg(0xbb04), [W, H] = SIZES.low, L = new Layer(W, H);
  L.fill(0, 0, W, H, '2');
  for (let y = 0; y < H; y++) for (let x = int(r, 0, 20); x < W; x += int(r, 10 + y, 30 + 3 * y)) {
    const s = 1 + Math.floor(y / 14);
    L.fill(x, y, s, Math.max(1, s - 1), r() < 0.3 ? '1' : '3');
  }
  return L.rows();
}

export default () => ({ far: far(), mid: mid(), near: near(), low: low() });

// The sky: the desert sun high to the south by day, a full moon by night, both in slot 5; a dense field of stars (the
// desert's clear sky).
function disc(R, f) {
  const n = 2 * R + 1, rows = [];
  for (let y = 0; y < n; y++) { let s = ''; for (let x = 0; x < n; x++) { const dx = x - R, dy = y - R; s += Math.hypot(dx, dy) > R + 0.3 ? '.' : f(dx, dy); } rows.push(s); }
  return rows;
}
export const sky = {
  frames: { 'sky sun': disc(9, () => '5'), 'sky moon': disc(7, (dx, dy) => ([[-2, -2, 2], [2, 1, 1.5], [-2, 3, 1.2]].some(([a, b, m]) => Math.hypot(dx - a, dy - b) <= m) ? '4' : '5')) },
  anchors: {
    'sky sun': { x: 0.62, up: 104, az: 180, el: 38, hours: 'day' },
    'sky moon': { x: 0.3, up: 112, az: 120, el: 26, hours: 'night' },
    stars: { density: 0.003 },
  },
};
