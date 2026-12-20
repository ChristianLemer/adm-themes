// Breaking Bad's landmarks (tools/vista39_art/breakingbad.mjs, run as `node tools/vista39_art.mjs breakingbad`;
// docs/theme-packs.md "Landmarks"): what stands out in the desert round the superlab in the 3D view, each carved from its
// views as a visual hull.
//   camper    the cook's RV (the first by name: it stands closest, behind the hall, where it shows), at a camper's size,
//             parked on a low butte so it stands clear of the fog: the boxy cream body, its stripes, the cab-over bunk and
//             windscreen, the side windows and the door, the wheels, the roof's air unit, the rear ladder
//   laundry   the industrial laundry over the lab: the main hall
//             in ribbed steel siding under a saw-tooth roof, a clerestory of windows, its lit sign over the door, two
//             round stacks banded, the loading dock's annex with its roll-up doors
//   mesa      a great mesa on an irregular footprint (its plan T): sheer banded cliffs, a pale cap rock, a scree foot
//   pollos    Los Pollos Hermanos: a low stuccoed restaurant with a band of windows under its sloping roof, the tall pole
//             with its lit sign high over the road
// Chars: the vista slots ('1' dark trim and shadow, '2' walls and rock, shaded by face in 3D, '3' a lighter band, '4'
// pale rims), 'w' a dark window, 'f' a lit sign (at most 1.5 % of a view's ink); windows 2x2 cells on the even grid
// counted from the bottom left (in the drawing: windows become trim once the views are set to their world size by
// shrink, below).

class View {
  constructor(W, H) { this.W = W; this.H = H; this.px = Array.from({ length: H }, () => Array(W).fill('.')); }
  set(x, z, c) { if (x >= 0 && x < this.W && z >= 0 && z < this.H) this.px[this.H - 1 - z][x] = c; }
  fill(x0, x1, z0, z1, c) { for (let z = z0; z <= z1; z++) for (let x = x0; x <= x1; x++) this.set(x, z, c); }
  get(x, z) { return x >= 0 && x < this.W && z >= 0 && z < this.H ? this.px[this.H - 1 - z][x] : '.'; }
  paint(x0, x1, z0, z1, c) { for (let z = z0; z <= z1; z++) for (let x = x0; x <= x1; x++) if (this.get(x, z) !== '.') this.set(x, z, c); }
  cell(x, z, c) { const x0 = x & ~1, z0 = z & ~1; for (const [a, b] of [[0, 0], [1, 0], [0, 1], [1, 1]]) this.set(x0 + a, z0 + b, c); }
  rows() { return this.px.map(r => r.join('')); }
}

function laundry() {
  const U = 92, D = 52, H = 76, S = new View(U, H), E = new View(D, H);
  for (const [V, w] of [[S, U], [E, D]]) V.fill(0, w - 1, 0, 2, '1'); // the slab
  // the main hall: ribbed siding, the clerestory, the saw-tooth roof (S) / its length (E)
  S.fill(2, 62, 3, 34, '2'); for (let x = 4; x < 62; x += 4) S.paint(x, x, 3, 34, '1');
  E.fill(2, D - 3, 3, 34, '2'); for (let x = 4; x < D - 3; x += 4) E.paint(x, x, 3, 34, '1');
  for (let x = 6; x < 58; x += 6) S.cell(x, 28, 'w'); for (let x = 6; x < D - 6; x += 6) E.cell(x, 28, 'w');
  for (let x = 2; x < 62; x += 12) for (let k = 0; k < 8; k++) S.fill(x, Math.min(62, x + 11 - Math.round(k * 1.4)), 35 + k, 35 + k, '3');
  E.fill(2, D - 3, 35, 42, '3');
  // the sign over the door, lit, in its dark frame; the door
  S.fill(20, 41, 19, 24, '1'); S.fill(22, 39, 21, 22, 'f'); S.fill(27, 34, 3, 14, '1');
  // the two stacks, banded
  // (both at one depth: in E they are one column, so the hull makes two stacks, not four)
  for (const x of [12, 24]) { S.fill(x, x + 3, 43, 72, '3'); for (let z = 50; z < 72; z += 8) S.fill(x, x + 3, z, z, '1'); }
  E.fill(20, 23, 43, 72, '3'); for (let z = 50; z < 72; z += 8) E.fill(20, 23, z, z, '1');
  // the loading dock's annex, lower, its roll-up doors
  S.fill(63, 89, 3, 20, '2'); S.fill(62, 90, 21, 22, '3'); for (let x = 66; x < 88; x += 8) { S.fill(x, x + 5, 3, 14, '1'); S.paint(x, x + 5, 6, 6, '2'); S.paint(x, x + 5, 10, 10, '2'); }
  return { 'laundry S': S.rows(), 'laundry E': E.rows() };
}

function mesa() {
  const U = 96, D = 72, H = 82, S = new View(U, H), E = new View(D, H), T = new View(U, D);
  for (const [V, w] of [[S, U], [E, D]]) {
    for (let z = 0; z < 76; z++) { const s = z < 14 ? Math.round((14 - z) * 0.45) : z < 70 ? 6 : 6 + (z - 70); V.fill(s, w - 1 - s, z, z, '2'); }
    for (let z = 22; z < 70; z += 7) V.paint(0, w - 1, z, z, '1'); // the strata
    V.paint(0, w - 1, 70, 75, '3'); V.paint(0, w - 1, 75, 75, '4'); // the pale cap rock and its rim
  }
  // the plan: an irregular footprint, a lobe and a notch, so the mesa is no box
  for (let y = 0; y < D; y++) for (let x = 0; x < U; x++) {
    const a = Math.atan2(y - D / 2, x - U / 2), rr = 1 + 0.12 * Math.sin(3 * a + 1) + 0.07 * Math.sin(5 * a);
    if (((x - U / 2 + 0.5) / (U / 2)) ** 2 + ((y - D / 2 + 0.5) / (D / 2)) ** 2 <= rr * rr * 0.92) T.set(x, y, '2');
  }
  return { 'mesa S': S.rows(), 'mesa E': E.rows(), 'mesa T': T.rows() };
}

function pollos() {
  const U = 64, D = 40, H = 74, S = new View(U, H), E = new View(D, H);
  for (const [V, w] of [[S, U], [E, D]]) {
    V.fill(0, w - 1, 0, 1, '1'); V.fill(2, w - 3, 2, 20, '3'); // the slab, the stucco walls
    for (let x = 6; x < w - 8; x += 6) V.cell(x, 10, 'w'); // the band of windows
    for (let k = 0; k < 8; k++) V.fill(1 + k, w - 2 - k, 21 + k, 21 + k, k === 0 ? '1' : '2'); // the sloping roof
  }
  S.fill(26, 33, 2, 13, '1'); // the door
  // the tall pole and its sign, high over the road: S the sign's face, E its edge
  S.fill(52, 53, 2, 56, '1'); S.fill(42, 62, 56, 70, '3'); S.fill(43, 61, 57, 69, '1'); S.fill(44, 60, 58, 68, '4'); S.fill(49, 55, 62, 63, 'f'); // the sign: a pale panel, its name lit across it
  E.fill(30, 31, 2, 56, '1'); E.fill(29, 32, 56, 70, '3');
  return { 'pollos S': S.rows(), 'pollos E': E.rows() };
}

function camper() {
  const U = 76, D = 24, B = 26, H = 40 + B, S = new View(U, H), E = new View(D, H), W = new View(D, H);
  // the butte it is parked on: a low flat-topped rock, its cliffs banded, so the camper stands clear of the fog
  for (const [V, w] of [[S, U], [E, D], [W, D]]) { for (let z = 0; z < B; z++) { const sd = z < 6 ? Math.round((6 - z) * 0.6) : 0; V.fill(sd, w - 1 - sd, z, z, '2'); } for (let z = 8; z < B; z += 6) V.fill(0, w - 1, z, z, '1'); V.fill(0, w - 1, B - 1, B - 1, '4'); }
  const up = (V) => { const set = V.set.bind(V), fill = V.fill.bind(V), paint = V.paint.bind(V), cell = V.cell.bind(V); return { set: (x, z, c) => set(x, z + B, c), fill: (a, b2, z0, z1, c) => fill(a, b2, z0 + B, z1 + B, c), paint: (a, b2, z0, z1, c) => paint(a, b2, z0 + B, z1 + B, c), cell: (x, z, c) => cell(x, z + B, c) }; };
  const sS = up(S), sE = up(E), sW = up(W);
  // S: the profile, the cab at the left. The body, its stripes, the cab-over bunk, the windscreen, the windows, the door
  sS.fill(10, 73, 7, 32, '4'); sS.fill(0, 12, 7, 22, '4'); sS.fill(2, 16, 23, 32, '4');
  sS.paint(0, 73, 15, 16, '2'); sS.paint(0, 73, 18, 18, '1'); sS.paint(0, 73, 9, 9, '2');
  sS.fill(1, 6, 13, 20, '1'); // the windscreen, the side glass
  for (const x of [22, 34, 52, 62]) { sS.cell(x, 24, 'w'); sS.cell(x + 2, 24, 'w'); }
  sS.fill(42, 47, 8, 26, '1'); sS.paint(43, 46, 20, 24, '2'); // the door, its window
  sS.fill(38, 48, 33, 36, '3'); // the roof's air unit
  for (const x of [10, 56]) { for (let z = 0; z <= 8; z++) { const hw = Math.round(4.5 * Math.sqrt(Math.max(0, 1 - ((z - 4) / 4.5) ** 2))); sS.fill(x + 4 - hw, x + 4 + hw, z, z, '1'); } sS.fill(x + 3, x + 5, 3, 5, '3'); } // the wheels, their hubs
  // E: the rear, its window and ladder; W: the front, the windscreen, the bunk over it
  for (const V of [sE, sW]) { V.fill(1, D - 2, 7, 32, '4'); V.paint(1, D - 2, 15, 16, '2'); V.fill(1, 4, 0, 8, '1'); V.fill(D - 5, D - 2, 0, 8, '1'); V.fill(8, 15, 33, 36, '3'); }
  sE.cell(8, 22, 'w'); sE.cell(10, 22, 'w'); sE.cell(12, 22, 'w'); sE.fill(18, 18, 8, 32, '1'); sE.fill(19, 19, 8, 32, '1');
  sW.fill(3, D - 4, 12, 20, '1'); sW.fill(4, D - 5, 7, 9, '3'); // the windscreen, the bumper
  return { 'camper S': S.rows(), 'camper E': E.rows(), 'camper W': W.rows() };
}

// Each landmark's views made smaller by a factor (nearest sample, the same on every view of a landmark, so the views
// keep sharing their sizes): the drawing is made at a comfortable size, then set to the scale it stands at in the
// world. A window cell does not survive the sampling whole, so windows become dark trim ('1'); a fire keeps its place.
const shrink = (frames, by) => Object.fromEntries(Object.entries(frames).map(([n, rows]) => {
  const k = by[n.split(' ')[0]] ?? 1, h = rows.length, w = rows[0].length, H = Math.max(1, Math.round(h * k)), W = Math.max(1, Math.round(w * k));
  return [n, Array.from({ length: H }, (_, y) => Array.from({ length: W }, (_, x) => { const c = rows[Math.min(h - 1, Math.floor((y + 0.5) / k))][Math.min(w - 1, Math.floor((x + 0.5) / k))]; return c === 'w' ? '1' : c; }).join(''))];
}));

export default () => shrink({ ...camper(), ...laundry(), ...mesa(), ...pollos() }, { camper: 0.45, laundry: 0.5, mesa: 0.5, pollos: 0.45 });
