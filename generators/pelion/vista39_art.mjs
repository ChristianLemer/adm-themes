// Pelion's landmarks (tools/vista39_art/pelion.mjs, run as `node tools/vista39_art.mjs pelion`; docs/theme-packs.md
// "Landmarks"): what stands out on the mountain round the stoa in the 3D view. Each is carved from its drawn views as a
// visual hull (a voxel stands where every view drawn has ink on its line), so parts sit where no other part's runs
// cross them.
//   temple   a Doric temple of white marble on a rock spur: a stepped base, a peristyle of columns (the plan T keeps
//            them round the edge and the cella inside), the architrave, a gabled roof (the pediment in S, the roof's
//            length in E), the altar fire before it
//   signal   a signal tower of the hill tops: a rough stone tower narrowing up, a parapet, the beacon fire on top
//   cave     Chiron's crag (the first by name: it stands closest, behind the hall): a great rock with the dark mouth of his cave, a fire glowing inside it
// Chars: the vista slots ('1' dark trim and the cave's mouth, '2' rock and stone, shaded by face in 3D, '3' a lighter
// stone, '4' marble), 'w' a dark window, 'f' a fire (at most 1.5 % of a view's ink); windows whole 2x2 cells on the even
// grid counted from the bottom left. Seeded: the same bytes on every run.

// A view W wide, H tall, drawn bottom up: set(x, z) with z 0 the bottom row.
class View {
  constructor(W, H) { this.W = W; this.H = H; this.px = Array.from({ length: H }, () => Array(W).fill('.')); }
  set(x, z, c) { if (x >= 0 && x < this.W && z >= 0 && z < this.H) this.px[this.H - 1 - z][x] = c; }
  get(x, z) { return x >= 0 && x < this.W && z >= 0 && z < this.H ? this.px[this.H - 1 - z][x] : '.'; }
  fill(x0, x1, z0, z1, c) { for (let z = z0; z <= z1; z++) for (let x = x0; x <= x1; x++) this.set(x, z, c); }
  cell(x, z, c) { const x0 = x & ~1, z0 = z & ~1; for (const [a, b] of [[0, 0], [1, 0], [0, 1], [1, 1]]) this.set(x0 + a, z0 + b, c); }
  rows() { return this.px.map(r => r.join('')); }
}
const rnd = seed => { let k = seed; return () => ((k = (k * 1103515245 + 12345) >>> 0) / 2 ** 32); };

// A crag: rows z0..z1, a span narrowing from w0 to w1 round centre c, its edges jagged, cracks ('1') down its face.
function crag(V, r, c, z0, z1, w0, w1) {
  let jl = 0, jr = 0;
  for (let z = z0; z <= z1; z++) {
    const t = (z - z0) / Math.max(1, z1 - z0), hw = (w0 + (w1 - w0) * t) / 2;
    if (z % 2 === 0) { jl = Math.max(-2, Math.min(2, jl + Math.floor(r() * 3) - 1)); jr = Math.max(-2, Math.min(2, jr + Math.floor(r() * 3) - 1)); }
    V.fill(Math.round(c - hw + jl), Math.round(c + hw - 1 + jr), z, z, '2');
  }
  for (let k = 0; k < 3; k++) { let x = Math.round(c - w1 / 2 + r() * w1); for (let z = z1 - 2; z > z0 + 2 && V.get(x, z) === '2'; z--) { V.set(x, z, '1'); if (r() < 0.3) x += r() < 0.5 ? -1 : 1; } }
}

function temple() {
  const U = 48, D = 32, H = 96, S = new View(U, H), E = new View(D, H), T = new View(U, D), r = rnd(5);
  crag(S, r, U / 2, 0, 52, 48, 40); crag(E, r, D / 2, 0, 52, 32, 30);
  const top = 53;
  for (const [V, w] of [[S, U], [E, D]]) {
    V.fill(2, w - 3, top, top + 1, '3'); V.fill(3, w - 4, top + 2, top + 3, '4'); // the steps
    V.fill(3, w - 4, top + 16, top + 18, '4'); // the architrave
  }
  // the columns: S six across the front, E nine along the side, each 2 px with a 4 px pitch, the gaps open
  for (let k = 0; k < 6; k++) S.fill(5 + k * 7, 6 + k * 7, top + 4, top + 15, '4');
  for (let k = 0; k < 6; k++) E.fill(4 + k * 5, 5 + k * 5, top + 4, top + 15, '4');
  // the roof: S the pediment, E its length
  for (let k = 0; k < 8; k++) S.fill(3 + k * 2, U - 4 - k * 2, top + 19 + k, top + 19 + k, k === 0 ? '1' : '4');
  E.fill(3, D - 4, top + 19, top + 26, '3');
  // the plan: the peristyle's columns round the edge, the cella's walls inside, the steps all round
  T.fill(2, U - 3, 2, D - 3, '2');
  for (let x = 3; x < U - 3; x++) for (let y = 3; y < D - 3; y++) {
    const edge = x < 7 || x > U - 8 || y < 7 || y > D - 8, cella = x > 9 && x < U - 10 && y > 9 && y < D - 10;
    if (!edge && !cella) T.set(x, y, '.');
  }
  S.fill(U - 4, U - 3, top - 4, top - 3, 'f'); // the altar fire on its ledge
  return { 'temple S': S.rows(), 'temple E': E.rows(), 'temple T': T.rows() };
}

function beacon() {
  const U = 22, D = 22, H = 120, S = new View(U, H), E = new View(D, H), r = rnd(9);
  crag(S, r, U / 2, 0, 30, 22, 16); crag(E, r, D / 2, 0, 30, 22, 16);
  for (const V of [S, E]) {
    for (let z = 31; z < 100; z++) { const hw = Math.round(7 - (z - 31) * 0.03); V.fill(11 - hw, 10 + hw, z, z, '2'); }
    for (let z = 40; z < 100; z += 12) V.fill(5, 16, z, z, '1'); // the courses
    V.fill(3, 18, 100, 102, '3'); // the parapet
    for (let x = 3; x <= 18; x += 3) V.fill(x, x + 1, 103, 104, '3'); // its merlons
    V.cell(10, 70, 'w'); V.cell(10, 50, 'w');
  }
  S.fill(9, 12, 105, 106, 'f'); E.fill(9, 12, 105, 106, 'f'); // the beacon fire on top
  return { 'signal S': S.rows(), 'signal E': E.rows() };
}

function cave() {
  const U = 64, D = 40, H = 100, S = new View(U, H), E = new View(D, H), r = rnd(13);
  crag(S, r, U / 2, 0, 96, 64, 22); crag(E, r, D / 2, 0, 96, 40, 18);
  // the mouth of the cave: a dark arch in the front, a fire glowing deep in it
  for (let z = 30; z <= 52; z++) { const hw = Math.round(9 * Math.sqrt(Math.max(0, 1 - ((z - 30) / 23) ** 2))); S.fill(32 - hw, 31 + hw, z, z, '1'); }
  S.fill(30, 33, 30, 31, 'f');
  return { 'cave S': S.rows(), 'cave E': E.rows() };
}

export default () => ({ ...cave(), ...temple(), ...beacon() });
