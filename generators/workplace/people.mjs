// Head Office's people, drawn flat, in the flat view and in the 2.5D one (S the front, N the back, E and W the sides):
//   scribe   a colleague in shirt (r) and tie (y, the department's); the waistcoat is slot z: the shirt's own colour but for
//            the high rank, whose is navy; the badge (t) shows from the standard rank; dark trousers j
//   adept    an assistant: auburn hair to the jaw (H), a pale shirt (q), a department-blue scarf (u), a folder (K)
//   watch    the receptionist on the night round: a navy blazer (u), a red tie (x), dark skin (;), the torch on its anchor
//   magos    the manager: the floor's one suit (V), a white shirt (I), a red tie (x), grey hair (l), glasses
//   skull    a small delivery drone where other worlds have their servo-skull
// Run from the Administratum root: node <this file>.
import { flat, mirror, redraw } from './kit.mjs';
const STEP = [[0, 0], [1, 0], [0, 1]], app = 'people.mjs';

function head(g, cx, y, hair, skin, back, long) { // 12 wide, its top at y
  g.disc(cx, y + 6, 5.6, 6.2, skin);
  if (back) { g.disc(cx, y + 5.4, 6, 5.9, hair); if (long) g.rect(cx - 6, y + 5, 12, 7, hair); return; }
  g.rect(cx - 5, y, 10, 3, hair).rect(cx - 6, y + 2, 2, 4, hair).rect(cx + 4, y + 2, 2, 4, hair).hline(cx - 2, cx + 4, y + 3, hair);
  if (long) g.rect(cx - 6, y + 4, 2, 8, hair).rect(cx + 4, y + 4, 2, 8, hair);
  g.rect(cx - 3, y + 6, 1, 2, 'k').rect(cx + 2, y + 6, 1, 2, 'k').hline(cx - 1, cx, y + 10, 'k');
}
function profile(g, cx, y, hair, skin, long) { // looking right
  g.disc(cx, y + 6, 5.6, 6.2, skin); g.rect(cx - 5, y, 9, 3, hair).rect(cx - 6, y + 2, 6, long ? 10 : 6, hair); g.rect(cx + 3, y + 6, 1, 2, 'k'); g.set(cx + 6, y + 7, skin);
}
// ---- the colleague, 32 x 34
function scribeFront(f, back) {
  const g = flat(32, 34), [l, r] = STEP[f];
  g.rect(11, 25, 4, 7 - l, 'j').rect(17, 25, 4, 7 - r, 'j').rect(10, 31 - l, 5, 2, 'n').rect(17, 31 - r, 5, 2, 'n');
  g.rect(9, 15, 14, 11, 'r').rect(10, 16, 12, 10, 'z').hline(10, 21, 26, 'n');
  g.rect(6, 16, 3, 9, 'r').rect(6, 25, 3, 2, ':').rect(23, 16, 3, 9, 'r').rect(23, 25, 3, 2, ':').vline(9, 16, 24, 'k').vline(22, 16, 24, 'k');
  if (back) g.hline(12, 19, 15, 'y').hline(11, 20, 16, 'y');
  else { g.rect(14, 15, 4, 3, 'r').rect(15, 15, 2, 8, 'y').set(14, 15, 'y').set(17, 15, 'y'); g.rect(18, 20, 3, 4, 't'); }
  head(g, 16, 2, 'e', ':', back);
  return g.outline().rows();
}
function scribeSide(f) {
  const g = flat(32, 34), a = [0, -2, 2][f];
  g.rect(13 + a, 25, 4, 6, 'j').rect(16 - a, 25, 4, 6, 'j').rect(12 + a, 31, 6, 2, 'n').rect(16 - a, 31, 6, 2, 'n');
  g.rect(11, 15, 10, 11, 'z').hline(11, 20, 26, 'n').rect(20, 15, 2, 7, 'y').rect(14, 16, 4, 9, 'r').rect(14, 25, 4, 2, ':').vline(13, 17, 25, 'k').vline(18, 17, 25, 'k');
  profile(g, 16, 2, 'e', ':'); return g.outline().rows();
}
function gesture(kind) { // seated, from behind: a hand to the chin, a scratch of the head, a stretch
  const g = flat(32, 34);
  g.rect(11, 25, 4, 7, 'j').rect(17, 25, 4, 7, 'j').rect(10, 31, 5, 2, 'n').rect(17, 31, 5, 2, 'n').rect(9, 15, 14, 11, 'r').rect(10, 16, 12, 10, 'z').hline(10, 21, 26, 'n').hline(12, 19, 15, 'y').hline(11, 20, 16, 'y');
  if (kind === 'stretch') g.rect(5, 5, 3, 12, 'r').rect(5, 2, 3, 3, ':').rect(24, 5, 3, 12, 'r').rect(24, 2, 3, 3, ':').rect(7, 15, 3, 3, 'r').rect(22, 15, 3, 3, 'r');
  else { g.rect(6, 16, 3, 9, 'r').rect(6, 25, 3, 2, ':').rect(23, 14, 3, 7, 'r'); kind === 'wonder' ? g.rect(24, 6, 3, 9, 'r').rect(22, 4, 4, 3, ':') : g.rect(23, 11, 3, 4, ':'); }
  head(g, 16, 2, 'e', ':', true); return g.outline().rows();
}
// ---- the assistant, 24 x 28
function adeptFront(f, back) {
  const g = flat(24, 28), [l, r] = STEP[f];
  g.rect(8, 20, 3, 6 - l, 'Q').rect(13, 20, 3, 6 - r, 'Q').rect(7, 25 - l, 4, 2, 'n').rect(13, 25 - r, 4, 2, 'n');
  g.rect(7, 13, 10, 8, 'q').rect(4, 14, 3, 6, 'q').rect(4, 20, 3, 2, ':').rect(17, 14, 3, 6, 'q').rect(17, 20, 3, 2, ':').vline(7, 14, 19, 'k').vline(16, 14, 19, 'k');
  if (back) g.hline(8, 15, 13, 'J'); else g.rect(9, 13, 6, 2, 'J').rect(12, 15, 2, 3, 'J').rect(15, 16, 5, 7, 'K').hline(16, 18, 18, 'I');
  g.disc(12, 7, 4.8, 5.2, back ? 'H' : ':');
  if (back) g.rect(7, 6, 10, 7, 'H');
  else g.rect(8, 2, 8, 3, 'H').rect(7, 3, 2, 9, 'H').rect(15, 3, 2, 9, 'H').set(10, 7, 'k').set(13, 7, 'k').hline(11, 12, 10, 'k');
  return g.outline().rows();
}
function adeptSide(f) {
  const g = flat(24, 28), a = [0, -1, 2][f];
  g.rect(10 + a, 20, 3, 5, 'Q').rect(12 - a, 20, 3, 5, 'Q').rect(9 + a, 25, 5, 2, 'n').rect(12 - a, 25, 5, 2, 'n');
  g.rect(8, 13, 8, 8, 'q').rect(9, 13, 7, 2, 'J').rect(13, 16, 6, 6, 'K').rect(10, 15, 3, 5, 'q').rect(11, 20, 4, 2, ':').vline(9, 15, 20, 'k');
  g.disc(12, 7, 4.8, 5.2, ':').rect(8, 2, 7, 3, 'H').rect(7, 3, 5, 10, 'H').set(14, 7, 'k'); return g.outline().rows();
}
// ---- the receptionist, 32 x 36, the torch always on the light anchor (27, 24)
function watchFront(f, back, ring) {
  const g = flat(32, 36), [l, r] = STEP[f];
  g.rect(11, 27, 4, 6 - l, 'Q').rect(17, 27, 4, 6 - r, 'Q').rect(10, 33 - l, 5, 3, 'n').rect(17, 33 - r, 5, 3, 'n').rect(9, 15, 14, 13, 'u');
  if (!back) g.rect(14, 15, 4, 5, 'I').rect(15, 15, 2, 7, 'x').vline(16, 22, 27, 'k').rect(19, 18, 2, 1, 'g');
  if (ring) g.rect(6, 9, 3, 7, 'u').box(5, 4, 4, 6, 'n').vline(6, 1, 3, 'm'); else g.rect(6, 16, 3, 9, 'u').rect(6, 25, 3, 2, ';');
  g.rect(23, 16, 3, 9, 'u').rect(23, 25, 3, 2, ';').vline(9, 17, 26, 'k').vline(22, 17, 26, 'k').box(23, 23, 6, 3, 'm').set(27, 24, 'F');
  head(g, 16, 2, 'n', ';', back); return g.outline().rows();
}
function watchSide(f, west) {
  const g = flat(32, 36), a = [0, -2, 2][f];
  g.rect(13 + a, 27, 4, 6, 'Q').rect(16 - a, 27, 4, 6, 'Q').rect(12 + a, 33, 6, 3, 'n').rect(16 - a, 33, 6, 3, 'n').rect(11, 15, 11, 13, 'u');
  if (west) g.rect(10, 15, 2, 6, 'I').rect(19, 16, 4, 9, 'u').rect(19, 25, 4, 2, ';'); else g.rect(21, 15, 1, 6, 'I').rect(15, 16, 4, 9, 'u').rect(15, 25, 4, 2, ';').vline(14, 17, 25, 'k');
  if (west) { const h = flat(32, 36); profile(h, 15, 2, 'n', ';'); mirror(h.rows()).forEach((r, y) => [...r].forEach((c, x) => c !== '.' && g.set(x, y, c))); } else profile(g, 16, 2, 'n', ';');
  g.box(18, 23, 10, 3, 'm').set(27, 24, 'F'); return g.outline().rows();
}
// ---- the manager, seated, 48 x 48; his arm 10 x 48 signs, its hand at the bottom
function manager() {
  const g = flat(48, 48);
  g.rect(14, 38, 9, 6, 'V').rect(25, 38, 9, 6, 'V').rect(12, 44, 10, 3, 'n').rect(26, 44, 10, 3, 'n'); // knees, shoes
  g.rect(12, 21, 24, 18, 'V').rect(9, 23, 4, 14, 'V').rect(10, 37, 5, 3, ':').vline(13, 25, 37, 'k');
  for (let i = 0; i < 9; i++) g.hline(20 + Math.floor(i / 3), 27 - Math.floor(i / 3), 21 + i, 'I'); // the shirt between the lapels
  g.rect(23, 21, 2, 11, 'x').rect(22, 21, 4, 2, 'x'); for (let i = 0; i < 9; i++) g.set(19 + Math.floor(i / 3), 21 + i, 'k').set(28 - Math.floor(i / 3), 21 + i, 'k'); g.vline(24, 32, 38, 'k'); g.rect(30, 26, 3, 2, 'I');
  g.disc(24, 12, 7.6, 8.8, ':').rect(17, 3, 14, 5, 'l').rect(16, 6, 3, 7, 'l').rect(29, 6, 3, 7, 'l').hline(19, 26, 8, 'l');
  g.box(18, 11, 5, 5, 'I').box(25, 11, 5, 5, 'I').hline(22, 25, 13, 'k').set(20, 13, 'k').set(27, 13, 'k').hline(22, 25, 18, 'k'); // glasses, a level mouth
  return g.outline().rows();
}
function managerArm() { const g = flat(10, 48); g.rect(3, 22, 5, 15, 'V').rect(3, 37, 5, 1, 'I').rect(3, 38, 5, 3, ':').vline(5, 41, 43, 'u'); return g.outline().rows(); }

const S = {}, S9 = {}, A = {}, A9 = {}, W = {}, W9 = {};
for (const i of [0, 1, 2]) {
  S[`down ${i}`] = S9[`S ${i}`] = scribeFront(i); S[`up ${i}`] = S9[`N ${i}`] = scribeFront(i, true); S[`right ${i}`] = S9[`E ${i}`] = scribeSide(i); S9[`W ${i}`] = mirror(scribeSide(i));
  A[`down ${i}`] = A9[`S ${i}`] = adeptFront(i); A[`up ${i}`] = A9[`N ${i}`] = adeptFront(i, true); A[`right ${i}`] = A9[`E ${i}`] = adeptSide(i); A9[`W ${i}`] = mirror(adeptSide(i));
  W[`down ${i}`] = W9[`S ${i}`] = watchFront(i); W[`up ${i}`] = W9[`N ${i}`] = watchFront(i, true); W[`right ${i}`] = W9[`E ${i}`] = watchSide(i); W9[`W ${i}`] = watchSide(i, true);
}
W.ring = W9.ring = watchFront(0, false, true);
for (const k of ['think', 'wonder', 'stretch']) S[`up ${k}`] = S9[`N ${k}`] = gesture(k);
redraw('scribe', S, { app, anchors: { 'glyph up': [12, 18], 'glyph down': [10, 19] } });
redraw('scribe39', S9, { app, anchors: { 'glyph N': [12, 18], 'glyph S': [10, 19] } });
redraw('adept', A, { app }); redraw('adept39', A9, { app });
redraw('watch', W, { app }); redraw('watch39', W9, { app });
const M = { body: manager(), arm: managerArm() }, eyes = { eyeL: [20, 13], eyeR: [27, 13], chest: [15, 32] };
redraw('magos', M, { app, anchors: eyes }); redraw('magos39', M, { app, anchors: eyes });
const drone = [
  '....................',
  '....................',
  '.kkkkkkk....kkkkkkk.',
  '.kmmmmmk....kmmmmmk.',
  '.kkkkkkk....kkkkkkk.',
  '....kk........kk....',
  '....kmkkkkkkkkmk....',
  '....kmhhhhhhhhmk....',
  '....kkhhhhhhhhkk....',
  '.....khhkcckhhk.....',
  '.....khhkcckhhk.....',
  '.....khhhkkhhhk.....',
  '.....kuuuuuuuuk.....',
  '......kkkkkkkk......',
  '......km....mk......',
  '......km....mk......',
  '.....kkkk..kkkk.....',
  '....................',
  '....................',
  '....................',
];
redraw('skull', { SKULL: drone }, { app }); redraw('skull39', { skull: drone }, { app });
