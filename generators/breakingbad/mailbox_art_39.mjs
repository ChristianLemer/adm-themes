// Breaking Bad's mailbox in the 2.5D view (tools/mailbox_art/breakingbad_39.mjs, run as `node tools/mailbox_art.mjs
// breakingbad_39`): the flat drop safe (breakingbad.mjs) as a steel box seen as the 39° view sees the hall
// (tools/render39.mjs), the flat frame's front on its face (the slot, the label, the hazard band), its side and top
// plain steel, on its dark base. The shelf: the base bookcase's 39° frames (tier2_39.mjs). Frames at the base's sizes,
// the safe's foot at the base mailbox's foot.
import { render, box } from '../render39.mjs';
import { safe } from './breakingbad.mjs';
import base39 from './tier2_39.mjs';

function safe39() {
  const F = safe();
  // the flat frame's front char at u (across the 12 px face) and height z (the body's flat rows 4..28 over z 3..27)
  const front = (u, z) => F[Math.round(28 - (z - 3) / 24 * 24)]?.[Math.round(4 + (u + 6) / 12 * 11)];
  const body = (u, v, z, n) => { if (n[1] > 0) { const c = front(u, z); if (c && c !== '.' && c !== 'k') return c; } return 'h'; };
  const r = render([box(-7, 7, -7, 7, 0, 3, () => 'U'), box(-6, 6, -6, 6, 3, 27, body)]);
  return { rows: r.rows, foot: r.at(0, 7, 0), seal: r.at(-3, 6, 24) };
}
const place = (rows, at, to, w, h) => Array.from({ length: h }, (_, y) => Array.from({ length: w }, (_, x) => rows[y - to[1] + at[1]]?.[x - to[0] + at[0]] ?? '.').join(''));

export default () => {
  const b = base39(), m = safe39(), foot = b.anchors.mailbox;
  const seal = [m.seal[0] - m.foot[0] + foot[0], m.seal[1] - m.foot[1] + foot[1]];
  return { frames: { ...b.frames, MAILBOX: place(m.rows, m.foot, foot, 38, 44) }, anchors: { ...b.anchors, seal } };
};
