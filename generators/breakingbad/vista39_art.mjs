// Breaking Bad's landmarks (tools/vista39_art/breakingbad.mjs, run as `node tools/vista39_art.mjs breakingbad`;
// docs/theme-packs.md "Landmarks"): what stands out in the desert round the superlab in the 3D view, each carved from its
// views as a visual hull.
//   laundry   the industrial laundry over the lab (the first by name: it stands closest, behind the hall): a long low
//             shed with a saw-tooth roof, a tall chimney, its lit sign
//   mesa      a great flat-topped mesa, sheer sides banded, a scree foot
//   tower     a water tower on four legs, its round tank and a pointed cap
// Chars: the vista slots ('1' dark trim and shadow, '2' walls and rock, shaded by face in 3D, '3' a lighter band, '4'
// pale rims), 'w' a dark window, 'f' a lit sign (at most 1.5 % of a view's ink); windows 2x2 cells on the even grid
// counted from the bottom left.

class View {
  constructor(W, H) { this.W = W; this.H = H; this.px = Array.from({ length: H }, () => Array(W).fill('.')); }
  set(x, z, c) { if (x >= 0 && x < this.W && z >= 0 && z < this.H) this.px[this.H - 1 - z][x] = c; }
  fill(x0, x1, z0, z1, c) { for (let z = z0; z <= z1; z++) for (let x = x0; x <= x1; x++) this.set(x, z, c); }
  cell(x, z, c) { const x0 = x & ~1, z0 = z & ~1; for (const [a, b] of [[0, 0], [1, 0], [0, 1], [1, 1]]) this.set(x0 + a, z0 + b, c); }
  rows() { return this.px.map(r => r.join('')); }
}

function laundry() {
  const U = 72, D = 40, H = 80, S = new View(U, H), E = new View(D, H);
  S.fill(0, U - 1, 0, 3, '1'); E.fill(0, D - 1, 0, 3, '1'); // the slab
  S.fill(2, U - 3, 4, 27, '2'); E.fill(2, D - 3, 4, 27, '2');
  for (let x = 2; x < U - 3; x += 12) for (let k = 0; k < 8; k++) S.fill(x, x + 11 - Math.round(k * 1.4), 28 + k, 28 + k, '3'); // the saw-tooth roof
  E.fill(2, D - 3, 28, 35, '3');
  for (let x = 6; x < U - 8; x += 8) S.cell(x, 14, 'w');
  for (let x = 6; x < D - 8; x += 8) E.cell(x, 14, 'w');
  S.fill(24, 39, 20, 23, '1'); S.fill(26, 37, 21, 22, 'f'); // the sign over the door, lit
  S.fill(58, 61, 36, 76, '2'); E.fill(18, 21, 36, 76, '2'); // the chimney
  S.fill(57, 62, 77, 78, '1'); E.fill(17, 22, 77, 78, '1');
  return { 'laundry S': S.rows(), 'laundry E': E.rows() };
}

function mesa() {
  const U = 96, D = 60, H = 70, S = new View(U, H), E = new View(D, H);
  for (const [V, w] of [[S, U], [E, D]]) {
    for (let z = 0; z < 60; z++) { const s = z < 12 ? Math.round((12 - z) * 0.2) : z < 18 ? 0 : 6 + Math.round(Math.max(0, z - 54)); V.fill(s, w - 1 - s, z, z, '2'); }
    for (let z = 24; z < 58; z += 9) V.fill(6, w - 7, z, z, '1'); // the bands in its face
    V.fill(6, w - 7, 59, 59, '4'); // the pale rim
  }
  return { 'mesa S': S.rows(), 'mesa E': E.rows() };
}

function tower() {
  const U = 26, D = 26, H = 96, S = new View(U, H), E = new View(D, H);
  for (const V of [S, E]) {
    for (let z = 0; z < 60; z++) { const s = Math.round(z * 0.06); V.set(3 + s, z, '1'); V.set(22 - s, z, '1'); V.set(4 + s, z, '1'); V.set(21 - s, z, '1'); }
    for (let z = 12; z < 60; z += 16) V.fill(4, 21, z, z, '1'); // the cross braces
    V.fill(2, 23, 60, 61, '1'); // the gallery
    V.fill(3, 22, 62, 80, '2'); V.fill(3, 22, 70, 71, '3'); // the tank, its band
    for (let k = 0; k < 10; k++) V.fill(3 + k, 22 - k, 81 + k, 81 + k, '2'); // the cap
  }
  return { 'tower S': S.rows(), 'tower E': E.rows() };
}

export default () => ({ ...laundry(), ...mesa(), ...tower() });
