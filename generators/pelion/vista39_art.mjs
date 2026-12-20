// Pelion's landmarks (tools/vista39_art/pelion.mjs, run as `node tools/vista39_art.mjs pelion`; docs/theme-packs.md
// "Landmarks"): what stands out on the mountain round the stoa in the 3D view, each carved from its drawn views as a
// visual hull (a voxel stands where every view drawn has ink on its line), so parts sit where no other part's runs cross
// them. A plan T cuts every height alike, so the colonnades are opened by the side views, not by the plan.
//   cave     the summit of Pelion (the first by name: it stands closest, behind the hall): a jagged twin-peaked crag on a
//            rounded footprint, ledges across its faces, the arched mouth of Chiron's cave with his fire inside, a path
//            of steps climbing to it in zigzags
//   chiron   the centaur's statue in white marble on a stepped pedestal, drawn from its four sides: S and N the two
//            profiles (the horse body, four legs, the tail; the man rising from the horse's chest, his arm holding a bow
//            up before him, his head under a wreath), W its front (the chest, the arms spread to the bow), E its rear
//            (the croup, the tail down its middle, the man's back)
//   signal   a round signal tower (its plan a circle): a tapering stone drum on a stepped foot, a door, slit windows,
//            a corbelled gallery, merlons, the beacon fire in its iron basket on top
//   temple   a Doric temple of white marble on a fortified rock: the rampart's courses and crenels, the stylobate's three
//            steps, fluted columns (eight on the front, six down the side) with their capitals, the architrave, a frieze
//            of triglyphs, the cornice, the pediment with its acroteria, the tiled roof, the altar fire before it
// Chars: the vista slots ('1' dark trim, joints and shadow, '2' rock and stone, shaded by face in 3D, '3' a lighter
// stone, '4' marble), 'w' a dark window, 'f' a fire (at most 1.5 % of a view's ink); windows whole 2x2 cells on the even
// grid counted from the bottom left. Seeded: the same bytes on every run.

// A view W wide, H tall, drawn bottom up: set(x, z) with z 0 the bottom row.
class View {
  constructor(W, H) { this.W = W; this.H = H; this.px = Array.from({ length: H }, () => Array(W).fill('.')); }
  set(x, z, c) { if (x >= 0 && x < this.W && z >= 0 && z < this.H) this.px[this.H - 1 - z][x] = c; }
  get(x, z) { return x >= 0 && x < this.W && z >= 0 && z < this.H ? this.px[this.H - 1 - z][x] : '.'; }
  fill(x0, x1, z0, z1, c) { for (let z = z0; z <= z1; z++) for (let x = x0; x <= x1; x++) this.set(x, z, c); }
  // only over ink already there (a detail on a face)
  paint(x0, x1, z0, z1, c) { for (let z = z0; z <= z1; z++) for (let x = x0; x <= x1; x++) if (this.get(x, z) !== '.') this.set(x, z, c); }
  cell(x, z, c) { const x0 = x & ~1, z0 = z & ~1; for (const [a, b] of [[0, 0], [1, 0], [0, 1], [1, 1]]) this.set(x0 + a, z0 + b, c); }
  rows() { return this.px.map(r => r.join('')); }
}
const rnd = seed => { let k = seed; return () => ((k = (k * 1103515245 + 12345) >>> 0) / 2 ** 32); };
const walk = (r, n, lim) => { const out = []; let v = 0; for (let i = 0; i < n; i++) { if (i % 2 === 0) v = Math.max(-lim, Math.min(lim, v + Math.floor(r() * 3) - 1)); out.push(v); } return out; };

// A crag of rows z0..z1 whose half-width at each row is hw(t) (t 0 at the foot, 1 at the top) round centre c, its edges
// jagged; ledges ('3') every few rows, cracks ('1') down its face.
function crag(V, r, c, z0, z1, hw, ledges = 9) {
  const jl = walk(r, z1 - z0 + 1, 2), jr = walk(r, z1 - z0 + 1, 2);
  for (let z = z0; z <= z1; z++) { const t = (z - z0) / Math.max(1, z1 - z0), h = hw(t); if (h > 0.5) V.fill(Math.round(c - h + jl[z - z0]), Math.round(c + h - 1 + jr[z - z0]), z, z, '2'); }
  for (let z = z0 + 6; z < z1 - 2; z += ledges + Math.floor(r() * 4)) for (let x = 0; x < V.W; x++) if (V.get(x, z) === '2' && V.get(x, z + 1) === '2') V.set(x, z, r() < 0.85 ? '3' : '2');
  for (let k = 0; k < 4; k++) { let x = Math.round(c - 8 + r() * 16); for (let z = z1 - 3; z > z0 + 2 && V.get(x, z) !== '.'; z--) { if (V.get(x, z) === '2') V.set(x, z, '1'); if (r() < 0.3) x += r() < 0.5 ? -1 : 1; } }
}

function cave() {
  const U = 92, D = 64, H = 150, S = new View(U, H), E = new View(D, H), T = new View(U, D), r = rnd(31);
  const peak = w0 => t => w0 * Math.pow(1 - t, 0.8);
  crag(S, r, 38, 0, 146, peak(40)); // the main summit
  crag(S, r, 66, 0, 118, peak(26)); // the lower shoulder
  crag(E, r, D / 2, 0, 146, peak(32));
  for (let y = 0; y < D; y++) for (let x = 0; x < U; x++) if (((x - U / 2 + 0.5) / (U / 2)) ** 2 + ((y - D / 2 + 0.5) / (D / 2)) ** 2 <= 1.02) T.set(x, y, '2'); // a rounded footprint
  // the cave's mouth: an arch, dark, a fire glowing deep in it
  for (let z = 44; z <= 70; z++) { const hw = Math.round(10 * Math.sqrt(Math.max(0, 1 - ((z - 44) / 27) ** 2))); S.fill(40 - hw, 39 + hw, z, z, '1'); }
  S.fill(37, 42, 44, 45, 'f');
  // the path of steps climbing to it in zigzags, and the threshold before the mouth
  for (let z = 4, x = 74, dir = -1; z < 43; z++) { S.paint(x, x + 2, z, z, '3'); x += dir; if (x < 46 || x > 80) dir = -dir; }
  S.paint(44, 52, 43, 43, '3');
  return { 'cave S': S.rows(), 'cave E': E.rows(), 'cave T': T.rows() };
}

function chiron() {
  const U = 80, D = 28, H = 150, S = new View(U, H), E = new View(D, H), W = new View(D, H);
  // the pedestal: a stepped plinth, the die with its inscription band, a cornice
  for (const [V, w] of [[S, U], [E, D], [W, D]]) {
    V.fill(0, w - 1, 0, 3, '2'); V.fill(2, w - 3, 4, 7, '3'); V.fill(4, w - 5, 8, 31, '2');
    V.fill(4, w - 5, 18, 20, '1'); V.fill(3, w - 4, 32, 34, '3'); V.fill(2, w - 3, 35, 36, '2');
  }
  const b = 37; // the statue stands on b
  // S, the profile facing left. The near foreleg raised and bent at the knee, the far one planted; the hind legs, one a
  // little back; the hooves
  S.fill(22, 25, b, b + 21, '4'); S.fill(21, 26, b, b + 1, '3');
  S.fill(16, 19, b + 12, b + 21, '4'); for (let k = 0; k < 5; k++) S.fill(15 - k, 18 - k, b + 11 - k, b + 12 - k, '4'); S.fill(10, 13, b + 6, b + 7, '3');
  S.fill(50, 53, b, b + 21, '4'); S.fill(49, 54, b, b + 1, '3');
  for (let z = b; z <= b + 21; z++) { const x = 58 - Math.round((z - b) * 0.12); S.fill(x, x + 3, z, z, '4'); } S.fill(57, 62, b, b + 1, '3');
  // the body: the chest rounded at the front, the belly curving up to the flanks, the croup round at the back
  for (let x = 14; x <= 63; x++) {
    const t = (x - 14) / 49, bot = b + 24 - Math.round(4 * Math.sin(Math.PI * t)) + (t < 0.1 ? Math.round((0.1 - t) * 40) : 0) + (t > 0.92 ? Math.round((t - 0.92) * 60) : 0);
    const top = b + 36 + Math.round(2 * Math.sin(Math.PI * t)) - (t > 0.86 ? Math.round((t - 0.86) * 35) : 0);
    S.fill(x, x, bot, top, '4');
  }
  for (let x = 16; x <= 60; x++) { const t = (x - 14) / 49; S.paint(x, x, b + 24 - Math.round(4 * Math.sin(Math.PI * t)) + 1, b + 24 - Math.round(4 * Math.sin(Math.PI * t)) + 1, '3'); } // the belly's shade
  // the tail, falling from the croup in a curve
  for (let k = 0; k <= 24; k++) { const x = 63 + Math.round(7 * Math.sin((k / 24) * Math.PI * 0.6)), z = b + 34 - k; S.fill(x, x + 2, z, z, '3'); }
  // the man rising from the chest: the waist, the torso widening to the shoulders, the neck, the head, the beard, the wreath
  for (let z = b + 36; z <= b + 60; z++) { const t = (z - b - 36) / 24, l = 17 - Math.round(3 * t), rr = 22 + Math.round(3 * t); S.fill(l, rr, z, z, '4'); }
  S.paint(13, 26, b + 44, b + 45, '3'); // the himation's band across him
  S.fill(18, 21, b + 61, b + 62, '4'); S.fill(17, 22, b + 63, b + 70, '4'); S.fill(15, 18, b + 61, b + 66, '3'); S.fill(16, 23, b + 69, b + 70, '3');
  // his left arm forward, holding the great bow upright; the bow's arc, its string; his right elbow drawn back
  S.fill(4, 13, b + 54, b + 56, '4');
  for (let z = b + 30; z <= b + 82; z++) { const t = (z - (b + 56)) / 26, x = 4 - Math.round(4 * Math.sqrt(Math.max(0, 1 - t * t))); S.fill(x, x + 1, z, z, '3'); }
  for (let z = b + 31; z <= b + 81; z++) S.set(5, z, '1');
  S.fill(25, 31, b + 56, b + 58, '4'); S.fill(29, 31, b + 52, b + 58, '4');
  // N: the other profile, S seen from behind
  const N = new View(U, H); N.px = S.px.map(r => [...r].reverse());
  // W, the front (the left side, -x): the forelegs (the raised one shorter), the chest, the torso widening to the
  // shoulders, the head, the bow's hand and the bow edge-on before him, the drawn elbow; E, the rear: the hind legs, the
  // croup, the tail down its middle, the man's back, his elbow and the bow behind; both narrow, centred on 14
  for (const V of [E, W]) {
    V.fill(6, 21, b + 22, b + 36, '4'); V.fill(7, 20, b + 20, b + 21, '4');
    for (let z = b + 36; z <= b + 60; z++) { const t = (z - b - 36) / 24; V.fill(11 - Math.round(3 * t), 16 + Math.round(3 * t), z, z, '4'); }
    V.fill(12, 15, b + 61, b + 62, '4'); V.fill(11, 16, b + 63, b + 70, '4'); V.fill(10, 17, b + 69, b + 70, '3');
    V.fill(4, 8, b + 54, b + 56, '4'); V.fill(4, 5, b + 30, b + 82, '3'); V.fill(19, 23, b + 52, b + 58, '4');
  }
  W.fill(8, 11, b + 12, b + 21, '4'); W.fill(16, 19, b, b + 21, '4'); W.fill(15, 20, b, b + 1, '3'); W.fill(8, 11, b + 6, b + 11, '4');
  W.paint(7, 20, b + 44, b + 45, '3'); W.fill(12, 15, b + 61, b + 66, '3'); // the band, the beard
  E.fill(8, 11, b, b + 21, '4'); E.fill(16, 19, b, b + 21, '4'); E.fill(7, 12, b, b + 1, '3'); E.fill(15, 20, b, b + 1, '3');
  E.fill(12, 15, b + 10, b + 34, '3'); // the tail down the croup
  return { 'chiron S': S.rows(), 'chiron E': E.rows(), 'chiron N': N.rows(), 'chiron W': W.rows() };
}

function signal() {
  const U = 30, D = 30, H = 124, S = new View(U, H), E = new View(D, H), T = new View(U, D);
  for (const V of [S, E]) {
    V.fill(0, U - 1, 0, 2, '2'); V.fill(2, U - 3, 3, 6, '3'); // the stepped foot
    for (let z = 7; z < 100; z++) { const hw = Math.round(12 - (z - 7) * 0.035); V.fill(15 - hw, 14 + hw, z, z, '2'); }
    for (let z = 16; z < 100; z += 10) V.paint(0, U - 1, z, z, '1'); // the courses
    V.fill(5, 24, 100, 103, '3'); // the corbelled gallery
    V.fill(5, 24, 104, 108, '2'); for (let x = 6; x <= 22; x += 4) V.fill(x, x + 1, 109, 111, '2'); // the parapet, its merlons
    V.fill(12, 17, 109, 112, '1'); // the iron basket
    for (const z of [40, 60, 80]) V.cell(14, z, 'w');
  }
  S.fill(12, 17, 7, 15, '1'); S.fill(13, 16, 16, 16, '1'); // the door, arched
  S.fill(13, 16, 113, 114, 'f'); E.fill(13, 16, 113, 114, 'f'); // the beacon fire
  for (let y = 0; y < D; y++) for (let x = 0; x < U; x++) if (Math.hypot(x - U / 2 + 0.5, y - D / 2 + 0.5) <= U / 2) T.set(x, y, '2'); // the plan: round
  return { 'signal S': S.rows(), 'signal E': E.rows(), 'signal T': T.rows() };
}

function temple() {
  const U = 88, D = 50, H = 100, S = new View(U, H), E = new View(D, H), r = rnd(5);
  // the rock and its rampart, the stylobate's three steps
  crag(S, r, U / 2, 0, 38, t => 44 - 2 * t, 12); crag(E, r, D / 2, 0, 38, t => 25 - t, 12);
  for (const [V, w] of [[S, U], [E, D]]) {
    V.fill(1, w - 2, 39, 46, '3'); V.paint(1, w - 2, 42, 42, '1');
    for (let x = 1; x < w - 2; x += 4) V.fill(x, x + 1, 47, 48, '3');
    V.fill(5, w - 6, 47, 48, '4'); V.fill(6, w - 7, 49, 50, '4'); V.fill(7, w - 8, 51, 52, '4'); V.paint(5, w - 6, 48, 48, '3'); V.paint(6, w - 7, 50, 50, '3');
  }
  const z0 = 53, colTop = z0 + 22;
  // the columns, fluted (light, shade, light), their capitals one wider
  const columns = (V, w, n) => { const pitch = (w - 18) / (n - 1); for (let k = 0; k < n; k++) { const x = Math.round(8 + k * pitch); V.fill(x, x, z0, colTop - 2, '4'); V.fill(x + 1, x + 1, z0, colTop - 2, '3'); V.fill(x + 2, x + 2, z0, colTop - 2, '4'); V.fill(x - 1, x + 3, colTop - 1, colTop, '4'); } };
  columns(S, U, 8); columns(E, D, 6);
  for (const [V, w] of [[S, U], [E, D]]) {
    V.fill(7, w - 8, colTop + 1, colTop + 3, '4'); // the architrave
    V.fill(7, w - 8, colTop + 4, colTop + 7, '4'); for (let x = 8; x < w - 8; x += 5) { V.fill(x, x, colTop + 4, colTop + 7, '1'); V.fill(x + 2, x + 2, colTop + 4, colTop + 7, '1'); } // the frieze, its triglyphs
    V.fill(6, w - 7, colTop + 8, colTop + 9, '3'); // the cornice
  }
  // S: the pediment, its tympanum shaded, the raking cornice in marble, the acroteria; E: the tiled roof's length
  const pz = colTop + 10;
  for (let k = 0; k < 14; k++) { const l = 6 + k * 3, rr = U - 7 - k * 3; if (l > rr) break; S.fill(l, rr, pz + k, pz + k, '4'); if (rr - l > 4) S.fill(l + 2, rr - 2, pz + k, pz + k, '3'); }
  S.fill(U / 2 - 2, U / 2 + 1, pz + 14, pz + 16, '4'); S.fill(5, 7, pz, pz + 2, '4'); S.fill(U - 8, U - 6, pz, pz + 2, '4');
  E.fill(6, D - 7, pz, pz + 13, '2'); for (let z = pz + 1; z < pz + 14; z += 3) E.paint(6, D - 7, z, z, '1');
  S.fill(U - 12, U - 9, 47, 48, '3'); S.fill(U - 12, U - 9, 49, 50, 'f'); // the altar before it and its fire
  return { 'temple S': S.rows(), 'temple E': E.rows() };
}

export default () => ({ ...cave(), ...chiron(), ...signal(), ...temple() });
