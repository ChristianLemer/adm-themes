// Pelion's vista, the world outside the stoa (tools/vista_art/pelion.mjs, run as `node tools/vista_art.mjs pelion`;
// docs/theme-packs.md "The vista", "The sky"). No city: the theme sets vista3d "terrain", so the layers are land, the
// 3D view raising them as a relief round the hall.
//   far   Ossa and Olympus beyond the gulf: a long blue range, Olympus the tallest with snow on its summit, a beacon
//         fire on one peak (the signal chain of the hill tops)
//   mid   the slopes of Pelion: rounded wooded shoulders, dark cypresses on the crests, a small Doric temple of white
//         marble on a spur, the flame of its altar and a thin thread of smoke
//   near  the ridge close by: rock, olive trees with round crowns, slender cypresses
//   low   the Aegean below, in its own blue slots: a dark sea (6), its ripples in bands (7), small and thin toward the
//         horizon, larger toward the viewer, a few crests catching the light (3) (the sea the 2.5D view fills its
//         corners with)
// The light comes from the west in the afternoon: the west faces are lit. Seeded: every run writes the same bytes.
// Slots: 1 2 3 the land, dark to light; 4 marble and snow; 5 the sky bodies' light, 6 7 the sea (extra slots of the vista
// inks);
// f a fire; s smoke; '.' clear.
import { SIZES, HORIZON, lcg, int, Layer } from './kit.mjs';

const wrapDx = (x, cx, W) => ((((x - cx) % W) + W + W / 2) % W) - W / 2;

// A range of rounded summits: each a bump whose height at dx falls off as a smoothed cone, its edge roughened by a
// bounded walk. Returns the height above the horizon at each column (the maximum over the summits).
function skyline(r, W, n, h, slope, rough) {
  const top = Array(W).fill(0), peaks = [];
  for (let i = 0; i < n; i++) {
    const cx = Math.round(((i + 0.15 + 0.7 * r()) * W) / n), ph = int(r, h[0], h[1]), sl = slope[0] + (slope[1] - slope[0]) * r();
    peaks.push({ cx, ph, sl });
    for (let x = 0; x < W; x++) {
      const d = Math.abs(wrapDx(x, cx, W)), t = ph - sl * d;
      const round = t > ph * 0.8 ? ph - (ph - t) * 0.6 : t; // the summit rounded
      top[x] = Math.max(top[x], Math.round(round));
    }
  }
  let v = 0;
  for (let x = 0; x < W; x++) { if (x % 2 === 0) v = Math.max(-rough, Math.min(rough, v + int(r, -1, 1))); if (top[x] > 2) top[x] += v; }
  return { top, peaks };
}

// Paint a skyline: the column's land from its top down past the horizon to the frame's foot, the west-facing side of
// each slope lit (slot `lit`), the east side in `shade`; snow (slot `snow`) on the top `snowUp` rows of columns taller
// than `snowFrom`.
function land(L, top, hz, { shade, lit, snow, snowFrom = Infinity, snowUp = 0 }) {
  const W = L.W;
  for (let x = 0; x < W; x++) {
    const t = top[x], west = top[(x + 4) % W] - top[(x + W - 4) % W] > 1; // a slope rising eastward faces west, into the afternoon sun
    for (let y = hz - t; y < L.H; y++) {
      const up = hz - y;
      let c = y >= hz ? shade : west ? lit : shade;
      if (t >= snowFrom && up > t - snowUp) c = snow;
      L.set(x, y, c);
    }
  }
}

// A cypress: a narrow dark spindle, `h` tall, standing on the ground at row `base`.
function cypress(L, x, base, h, c) {
  for (let k = 0; k < h; k++) { const w = k < 2 ? 1 : k > h - 3 ? 1 : k > h * 0.6 ? 2 : 3; for (let i = 0; i < w; i++) L.set(x - (w >> 1) + i, base - k, c); }
}
// An olive tree: a short trunk and a round, ragged crown, its lit side to the west.
function olive(L, r, x, base, R, dark, light) {
  L.set(x, base, dark); L.set(x, base - 1, dark); L.set(x + 1, base - 1, dark);
  const cy = base - 2 - R;
  for (let dy = -R; dy <= R; dy++) for (let dx = -R - 1; dx <= R + 1; dx++) {
    if ((dx / (R + 1.3)) ** 2 + (dy / R) ** 2 > 1 || r() < 0.06) continue;
    L.set(x + dx, cy + dy, dx < 0 && dy < 0 ? light : dark);
  }
}
// The small Doric temple on a spur at row `base`, centred on cx: a stepped stylobate, six columns, an architrave and a
// low pediment, all in marble (slot 4) with the gaps between the columns open; the altar fire before it, its smoke.
function temple(L, cx, base) {
  const l = cx - 12;
  L.fill(l - 1, base - 1, 26, 1, '3'); L.fill(l, base - 2, 24, 1, '4'); // the steps
  for (let k = 0; k < 6; k++) L.fill(l + 1 + k * 4, base - 10, 2, 8, '4'); // the columns
  L.fill(l, base - 12, 24, 2, '4'); // the architrave
  for (let k = 0; k < 5; k++) L.fill(l + k * 2, base - 13 - k, 24 - k * 4, 1, k === 0 ? '3' : '4'); // the pediment
  L.fill(cx + 16, base - 2, 2, 2, '3'); L.fill(cx + 16, base - 4, 2, 2, 'f'); // the altar on the ground and its flame
  for (let k = 0; k < 9; k++) L.set(cx + 17 + (k > 5 ? 1 : 0), base - 5 - k, 's'); // a thread of smoke
}

function far() {
  const r = lcg(0x9e11), [W, H] = SIZES.far, hz = HORIZON.far, L = new Layer(W, H);
  const { top, peaks } = skyline(r, W, 7, [22, 46], [0.45, 0.8], 2);
  // Olympus: the tallest, broad shoulders, its summit under snow
  const oc = 140;
  for (let x = 0; x < W; x++) { const d = Math.abs(wrapDx(x, oc, W)); top[x] = Math.max(top[x], Math.round(78 - 0.55 * d - (d > 30 ? (d - 30) * 0.3 : 0))); }
  land(L, top, hz, { shade: '1', lit: '2', snow: '4', snowFrom: 70, snowUp: 9 });
  const p = peaks.find(q => Math.abs(wrapDx(q.cx, oc, W)) > 80);
  if (p) { const x = p.cx, y = hz - top[x]; L.fill(x - 1, y - 2, 2, 2, 'f'); } // a beacon on a far peak
  return L.rows();
}

function mid() {
  const r = lcg(0x9e12), [W, H] = SIZES.mid, hz = HORIZON.mid, L = new Layer(W, H);
  const { top } = skyline(r, W, 6, [20, 52], [0.3, 0.55], 2);
  // the temple's spur: a flat shoulder 30 px wide at 44 px
  const tc = 360;
  for (let x = 0; x < W; x++) { const d = Math.abs(wrapDx(x, tc, W)); top[x] = Math.max(top[x], d < 16 ? 44 : Math.round(44 - (d - 16) * 0.6)); }
  land(L, top, hz, { shade: '1', lit: '2' });
  for (let x = int(r, 6, 12); x < W - 6; x += int(r, 9, 26)) { if (Math.abs(wrapDx(x, tc, W)) < 22) continue; if (top[x] > 14) cypress(L, x, hz - top[x], int(r, 5, 9), '1'); }
  temple(L, tc, hz - 44);
  return L.rows();
}

function near() {
  const r = lcg(0x9e13), [W, H] = SIZES.near, hz = HORIZON.near, L = new Layer(W, H);
  const { top } = skyline(r, W, 5, [14, 34], [0.35, 0.8], 3);
  land(L, top, hz, { shade: '1', lit: '3' });
  for (let x = int(r, 12, 20); x < W - 12; x += int(r, 14, 34)) { // clear of the frame's ends: a crown cut by the seam would float
    const base = hz - top[x];
    if (r() < 0.35) cypress(L, x, base, int(r, 12, 22), '1');
    else olive(L, r, x, base, int(r, 4, 7), '1', '2');
  }
  return L.rows();
}

// low: the sea seen from the slope: a dark blue field (6), bands of ripples (7) small and close near the horizon (row 0) and
// longer and further apart toward the viewer, a few crests catching the light (3). Solid everywhere (the seam).
function low() {
  const r = lcg(0x9e14), [W, H] = SIZES.low, L = new Layer(W, H);
  L.fill(0, 0, W, H, '6');
  for (let y = 1; y < H; y += 1 + Math.floor(y / 10)) {
    const len = 2 + Math.floor(y / 6);
    for (let x = int(r, 0, 12); x < W; x += len + int(r, 4 + y, 16 + 2 * y)) {
      L.fill(x, y, len, 1, '7');
      if (r() < 0.08) L.fill(x + 1, y, Math.max(1, len - 2), 1, '3');
    }
  }
  return L.rows();
}

export default () => ({ far: far(), mid: mid(), near: near(), low: low() });

// The sky: the afternoon sun to the west by day, a waning moon to the east by night, both in the extra slot 5 (the
// moon's maria in 4), and sparse stars. docs/theme-packs.md "The sky".
function disc(R, f) {
  const n = 2 * R + 1, rows = [];
  for (let y = 0; y < n; y++) { let s = ''; for (let x = 0; x < n; x++) { const dx = x - R, dy = y - R; s += Math.hypot(dx, dy) > R + 0.3 ? '.' : f(dx, dy); } rows.push(s); }
  return rows;
}
const sun = () => disc(8, () => '5');
const moon = () => disc(7, (dx, dy) => (Math.hypot(dx - 3, dy) > 7.2 && dx > 0 ? '4' : [[-2, -2, 2], [1, 2, 1.6], [-3, 3, 1.2]].some(([a, b, m]) => Math.hypot(dx - a, dy - b) <= m) ? '4' : '5'));
export const sky = {
  frames: { 'sky sun': sun(), 'sky moon': moon() },
  anchors: {
    'sky sun': { x: 0.2, up: 96, az: 250, el: 24, hours: 'day' },
    'sky moon': { x: 0.78, up: 110, az: 70, el: 30, hours: 'night' },
    stars: { density: 0.0018 },
  },
};
