// Pelion's mailbox in the 2.5D view (tools/mailbox_art/pelion_39.mjs, run as `node tools/mailbox_art.mjs pelion_39`):
// the herm of the flat frame (pelion.mjs) as solids, seen as the 39° view sees the hall (tools/render39.mjs): a stepped
// marble plinth, the square shaft with the flat frame's front on its face (the blue band, the slot under the capital),
// its side in the marble's shade, the capital a slab, Hermes' head a block with the flat face on its front and his curls
// on top. The shelf: the base bookcase's 39° frames (tier2_39.mjs), whole. Frames at the base's sizes (38 x 44, 40 x 78),
// the herm's foot at the base mailbox's foot.
import { render, box, shade } from '../render39.mjs';
import { herm } from './pelion.mjs';
import base39 from './tier2_39.mjs';

const MARBLE = 'X49';
function herm39() {
  const F = herm();
  // the flat frame's char on the front face, at u (across a face w wide) and height z, the flat rows r0..r1 over z0..z1
  const front = (u, z, x0, w, r0, r1, z0, z1) => F[Math.round(r1 - (z - z0) / (z1 - z0) * (r1 - r0))]?.[Math.round(x0 + (u + w / 2) / w * 11)];
  const tex = (part) => (u, v, z, n) => {
    if (n[1] > 0) { const c = part(u, z); if (c && c !== '.' && c !== 'k') return c; }
    if (part === headFace) return n[2] > 0 ? 'U' : shade('UUi', n); // his curls round the back and the side
    return n[2] > 0 ? 'X' : shade(MARBLE, n);
  };
  const shaftFace = (u, z) => front(u, z, 4, 7, 11, 27, 3, 21);
  const headFace = (u, z) => front(u, z, 4, 7, 1, 9, 22, 30);
  const solids = [
    box(-6, 6, -6, 6, 0, 3, (u, v, z, n) => shade(MARBLE, n)),
    box(-3.5, 3.5, -3.5, 3.5, 3, 21, tex(shaftFace)),
    box(-4.5, 4.5, -4.5, 4.5, 21, 22, (u, v, z, n) => shade(MARBLE, n)),
    box(-3.5, 3.5, -3.5, 3.5, 22, 30, tex(headFace)),
  ];
  const r = render(solids);
  return { rows: r.rows, foot: r.at(0, 6, 0), seal: r.at(-3, 3.5, 20) };
}
// rows set on a w x h canvas with the point `at` moved to `to`
const place = (rows, at, to, w, h) => Array.from({ length: h }, (_, y) => Array.from({ length: w }, (_, x) => rows[y - to[1] + at[1]]?.[x - to[0] + at[0]] ?? '.').join(''));

export default () => {
  const b = base39(), m = herm39(), foot = b.anchors.mailbox;
  const seal = [m.seal[0] - m.foot[0] + foot[0], m.seal[1] - m.foot[1] + foot[1]];
  return { frames: { ...b.frames, MAILBOX: place(m.rows, m.foot, foot, 38, 44) }, anchors: { ...b.anchors, seal } };
};
