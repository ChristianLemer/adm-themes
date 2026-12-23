// Dev Loft's people, drawn flat, in the flat view and in the 2.5D one:
//   scribe   a developer: a T-shirt (R), jeans (j), trainers (x, soles t), a badge on its lanyard (y, the department's). By
//            rank, through the slots: the hoodie r (a novice's is the T-shirt's own colour) and its sleeves T (a novice's
//            bare arms), the headphones g (the hair's colour but for the high rank)
//   adept    the helper: dark skin (!), two buns, a T-shirt (q), an open shirt (x), a laptop (h) and a mug (J)
//   watch    on call at night: a beanie (u), a grey beard (l), a mustard cardigan (J), the lantern on the torch's anchor
//   magos    the lead: long dark hair, glasses, a green jumper (V), a laptop on their knees
// Run from the Administratum root: node <this file>.
import { flat, mirror, redraw } from '../workplace/kit.mjs';
const STEP = [[0, 0], [1, 0], [0, 1]], to = { from: 'workplace', to: 'devloft', by: 'devloft', app: 'people.mjs' };

function head(g, cx, y, hair, skin, back) {
  g.disc(cx, y + 6, 5.6, 6.2, skin);
  if (back) { g.disc(cx, y + 5.4, 6, 5.9, hair); return; }
  g.rect(cx - 5, y, 10, 3, hair).rect(cx - 6, y + 2, 2, 5, hair).rect(cx + 4, y + 2, 2, 5, hair).rect(cx - 3, y + 6, 1, 2, 'k').rect(cx + 2, y + 6, 1, 2, 'k');
}
const shoes = (g, y, l, r, c = 'x', a = 10, b = 17) => g.rect(a, y - l, 5, 1, c).rect(a, y + 1 - l, 5, 1, 't').rect(b, y - r, 5, 1, c).rect(b, y + 1 - r, 5, 1, 't');
const phones = (g, cx, y) => g.rect(cx - 5, y - 1, 10, 1, 'n').rect(cx - 6, y, 1, 4, 'n').rect(cx + 5, y, 1, 4, 'n').rect(cx - 7, y + 4, 2, 5, 'g').rect(cx + 5, y + 4, 2, 5, 'g');
function body(g, back, arms = true) {
  g.rect(9, 15, 14, 11, 'r');
  if (back) g.rect(12, 15, 8, 4, 'r').hline(12, 19, 18, 'k').hline(13, 18, 14, 'y'); // the hood, the ribbon at the neck
  else { g.rect(13, 15, 6, 11, 'R'); for (let i = 0; i < 6; i++) g.set(13 + (i >> 1), 15 + i, 'y').set(18 - (i >> 1), 15 + i, 'y'); g.rect(16, 21, 3, 4, 't').set(17, 22, 'Q'); }
  if (arms) for (const x of [6, 23]) g.rect(x, 16, 3, 4, 'r').rect(x, 20, 3, 5, 'T').rect(x, 25, 3, 2, ':');
}
function scribeFront(f, back) {
  const g = flat(32, 34), [l, r] = STEP[f]; g.rect(11, 25, 4, 7 - l, 'j').rect(17, 25, 4, 7 - r, 'j'); shoes(g, 31, l, r); body(g, back);
  g.vline(9, 17, 24, 'k').vline(22, 17, 24, 'k'); head(g, 16, 2, 'e', ':', back); if (!back) g.rect(12, 10, 8, 4, 'e').rect(14, 11, 4, 1, ':'); phones(g, 16, 2); return g.outline().rows();
}
function side(g, cx, y, hair, skin) { g.disc(cx, y + 6, 5.6, 6.2, skin); g.rect(cx - 5, y, 9, 3, hair).rect(cx - 6, y + 2, 6, 7, hair).rect(cx + 3, y + 6, 1, 2, 'k').set(cx + 6, y + 7, skin); }
function scribeSide(f) {
  const g = flat(32, 34), a = [0, -2, 2][f]; g.rect(13 + a, 25, 4, 6, 'j').rect(16 - a, 25, 4, 6, 'j'); shoes(g, 31, 0, 0, 'x', 12 + a, 16 - a);
  g.rect(11, 15, 10, 11, 'r').rect(19, 16, 2, 10, 'R').rect(20, 15, 1, 6, 'y').rect(19, 21, 3, 3, 't').rect(14, 16, 4, 4, 'r').rect(14, 20, 4, 5, 'T').rect(14, 25, 4, 2, ':').vline(13, 17, 25, 'k').vline(18, 17, 25, 'k');
  side(g, 16, 2, 'e', ':'); g.rect(16, 10, 6, 4, 'e').rect(11, 1, 8, 1, 'n').rect(14, 6, 3, 5, 'g'); return g.outline().rows();
}
function gesture(kind) {
  const g = flat(32, 34); g.rect(11, 25, 4, 7, 'j').rect(17, 25, 4, 7, 'j'); shoes(g, 31, 0, 0); body(g, true, false);
  if (kind === 'stretch') for (const x of [5, 24]) g.rect(x, 5, 3, 7, 'T').rect(x, 11, 3, 6, 'r').rect(x, 2, 3, 3, ':');
  else { g.rect(6, 16, 3, 4, 'r').rect(6, 20, 3, 5, 'T').rect(6, 25, 3, 2, ':').rect(23, 14, 3, 7, 'r'); kind === 'wonder' ? g.rect(24, 6, 3, 9, 'T').rect(22, 4, 4, 3, ':') : g.rect(23, 11, 3, 4, ':'); }
  head(g, 16, 2, 'e', ':', true); phones(g, 16, 2); return g.outline().rows();
}
function adeptFront(f, back) {
  const g = flat(24, 28), [l, r] = STEP[f]; g.rect(8, 20, 3, 6 - l, 'Q').rect(13, 20, 3, 6 - r, 'Q').rect(7, 25 - l, 4, 1, 'v').rect(7, 26 - l, 4, 1, 't').rect(13, 25 - r, 4, 1, 'v').rect(13, 26 - r, 4, 1, 't');
  g.rect(7, 13, 10, 8, 'x'); if (!back) g.rect(10, 13, 4, 8, 'q').rect(11, 13, 2, 4, 'u').rect(11, 17, 2, 2, 't');
  for (const x of [4, 17]) g.rect(x, 14, 3, 3, 'x').rect(x, 17, 3, 5, '!'); g.vline(7, 14, 19, 'k').vline(16, 14, 19, 'k');
  if (!back) g.box(1, 16, 6, 7, 'h').box(17, 18, 5, 4, 'J');
  g.disc(6.5, 3, 3.4, 3.2, 'n').disc(17.5, 3, 3.4, 3.2, 'n').disc(12, 7, 4.8, 5.2, back ? 'n' : '!'); if (!back) g.rect(8, 2, 8, 3, 'n').rect(7, 3, 1, 4, 'n').rect(16, 3, 1, 4, 'n').set(10, 7, 'k').set(13, 7, 'k').hline(11, 12, 10, 'k'); return g.outline().rows();
}
function adeptSide(f) {
  const g = flat(24, 28), a = [0, -1, 2][f]; g.rect(10 + a, 20, 3, 5, 'Q').rect(12 - a, 20, 3, 5, 'Q').rect(9 + a, 25, 5, 1, 'v').rect(9 + a, 26, 5, 1, 't').rect(12 - a, 25, 5, 1, 'v').rect(12 - a, 26, 5, 1, 't');
  g.rect(8, 13, 8, 8, 'x').rect(14, 13, 2, 8, 'q').rect(10, 15, 3, 3, 'x').rect(10, 18, 3, 3, '!').rect(11, 19, 5, 2, '!').vline(9, 15, 20, 'k').box(15, 16, 5, 5, 'J');
  g.disc(7, 3, 3.4, 3.2, 'n').disc(12, 7, 4.8, 5.2, '!').rect(8, 2, 7, 3, 'n').rect(7, 3, 4, 6, 'n').set(14, 7, 'k'); return g.outline().rows();
}
const lantern = g => g.rect(25, 18, 1, 3, 'k').box(23, 20, 6, 9, 'u').rect(24, 22, 4, 5, 'F');
function watchFront(f, back, ring) {
  const g = flat(32, 36), [l, r] = STEP[f]; g.rect(11, 27, 4, 6 - l, 'Q').rect(17, 27, 4, 6 - r, 'Q'); shoes(g, 34, l, r, 'i'); g.rect(9, 15, 14, 14, 'J');
  if (!back) g.rect(14, 15, 4, 8, 'q').vline(16, 23, 28, 'k').set(18, 24, 'i').set(18, 26, 'i');
  if (ring) g.rect(6, 9, 3, 7, 'J').box(5, 4, 4, 6, 'n').vline(6, 1, 3, 'm'); else g.rect(6, 16, 3, 9, 'J').rect(6, 25, 3, 2, ';').box(5, 26, 4, 6, 'u');
  g.rect(23, 16, 3, 3, 'J').rect(24, 17, 3, 2, ';').vline(9, 17, 27, 'k').vline(22, 17, 27, 'k'); lantern(g);
  g.disc(16, 8, 5.6, 6.2, back ? 'l' : ';').rect(10, 1, 12, 5, 'u').hline(10, 21, 5, 'k'); if (!back) g.rect(13, 8, 1, 2, 'k').rect(18, 8, 1, 2, 'k').rect(11, 11, 10, 4, 'l').hline(15, 16, 12, 'k'); return g.outline().rows();
}
function watchSide(f, west) {
  const g = flat(32, 36), a = [0, -2, 2][f]; g.rect(13 + a, 27, 4, 6, 'Q').rect(16 - a, 27, 4, 6, 'Q'); shoes(g, 34, 0, 0, 'i', 12 + a, 16 - a); g.rect(11, 15, 11, 14, 'J').rect(west ? 11 : 20, 15, 2, 8, 'q').rect(15, 16, 4, 8, 'J').vline(14, 17, 25, 'k').rect(19, 20, 6, 2, ';');
  const h = flat(32, 36); h.disc(16, 8, 5.6, 6.2, ';').rect(10, 1, 11, 5, 'u').hline(10, 21, 5, 'k').rect(19, 8, 1, 2, 'k').rect(15, 11, 7, 4, 'l').rect(10, 6, 3, 4, 'l'); (west ? mirror(h.rows()) : h.rows()).forEach((r, y) => [...r].forEach((c, x) => c !== '.' && g.set(x, y, c)));
  lantern(g); return g.outline().rows();
}
function lead() { // seated, the laptop's back to us
  const g = flat(48, 48); g.rect(14, 38, 9, 6, 'j').rect(25, 38, 9, 6, 'j').rect(12, 44, 10, 2, 'w').rect(12, 46, 10, 1, 't').rect(26, 44, 10, 2, 'w').rect(26, 46, 10, 1, 't');
  g.rect(12, 21, 24, 18, 'V').rect(9, 23, 4, 13, 'V').vline(13, 25, 35, 'k').rect(35, 23, 3, 13, 'V').vline(34, 25, 35, 'k').hline(14, 33, 26, 'J').hline(14, 33, 28, 'q');
  g.rect(16, 4, 16, 18, 'n').disc(24, 12, 7.2, 8.8, ':').rect(17, 3, 14, 5, 'n').rect(16, 6, 2, 15, 'n').rect(30, 6, 2, 15, 'n').box(18, 11, 5, 5, 'I').box(25, 11, 5, 5, 'I').hline(22, 25, 13, 'k').set(20, 13, 'k').set(27, 13, 'k').hline(22, 25, 18, 'k').rect(20, 21, 8, 1, 'V');
  g.box(14, 30, 20, 11, 'h').rect(23, 34, 2, 2, 'J').rect(16, 37, 3, 2, 'x').rect(29, 32, 3, 2, 'v').rect(11, 35, 3, 3, ':').rect(34, 35, 3, 3, ':'); return g.outline().rows();
}
function leadArm() { const g = flat(10, 48); g.rect(3, 22, 5, 15, 'V').rect(3, 37, 5, 4, ':').vline(5, 41, 43, 'J'); return g.outline().rows(); }

const S = {}, S9 = {}, A = {}, A9 = {}, W = {}, W9 = {};
for (const i of [0, 1, 2]) {
  S[`down ${i}`] = S9[`S ${i}`] = scribeFront(i); S[`up ${i}`] = S9[`N ${i}`] = scribeFront(i, true); S[`right ${i}`] = S9[`E ${i}`] = scribeSide(i); S9[`W ${i}`] = mirror(scribeSide(i));
  A[`down ${i}`] = A9[`S ${i}`] = adeptFront(i); A[`up ${i}`] = A9[`N ${i}`] = adeptFront(i, true); A[`right ${i}`] = A9[`E ${i}`] = adeptSide(i); A9[`W ${i}`] = mirror(adeptSide(i));
  W[`down ${i}`] = W9[`S ${i}`] = watchFront(i); W[`up ${i}`] = W9[`N ${i}`] = watchFront(i, true); W[`right ${i}`] = W9[`E ${i}`] = watchSide(i); W9[`W ${i}`] = watchSide(i, true);
}
W.ring = W9.ring = watchFront(0, false, true);
for (const k of ['think', 'wonder', 'stretch']) S[`up ${k}`] = S9[`N ${k}`] = gesture(k);
for (const [f, d] of [['scribe', S], ['scribe39', S9], ['adept', A], ['adept39', A9], ['watch', W], ['watch39', W9]]) redraw(f, d, to);
for (const f of ['magos', 'magos39']) redraw(f, { body: lead(), arm: leadArm() }, to);
