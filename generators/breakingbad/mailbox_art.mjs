// Breaking Bad's mailbox and archive shelf (tools/mailbox_art/breakingbad.mjs, run as `node tools/mailbox_art.mjs
// breakingbad` in a workshop checkout): the mailbox a stainless-steel drop safe, drawn flat as the world is (one outline
// colour, flat fills): a letter slot near its top, a blue label band, a plain steel face where the app hangs the red
// seal while letters wait (the anchor seal [6, 11]), a yellow and black hazard band, a dark steel base. The shelf is the
// base bookcase, white in this palette like the lab's fittings, drawn again so the sheet is whole.
// Slots: steel h (face) U (base), the slot n, the label u, the hazard r, outline k.
import { shelf } from './kit.mjs';

const row = (pad, body) => ('.'.repeat(pad) + body).padEnd(20, '.');
const FACE = row(3, 'khhhhhhhhhhhhk');
export const safe = () => {
  const rows = [
    ...Array(4).fill('.'.repeat(20)),
    row(3, 'kkkkkkkkkkkkkk'),
    FACE,
    row(3, 'khkkkkkkkkkkhk'),
    row(3, 'khknnnnnnnnkhk'),
    row(3, 'khkkkkkkkkkkhk'),
    FACE,
    row(3, 'khuuuuuuuuuuhk'),
    ...Array(15).fill(FACE),
    row(3, 'krkrkrkrkrkrkk'),
    row(3, 'kkrkrkrkrkrkrk'),
    FACE,
    row(2, 'kUUUUUUUUUUUUUUk'),
    row(2, 'kUUUUUUUUUUUUUUk'),
    row(2, 'kkkkkkkkkkkkkkkk'),
  ];
  if (rows.length !== 32 || rows.some(r => r.length !== 20)) throw new Error(`safe: not 20 x 32 (${rows.length})`);
  return rows;
};

export default () => ({
  MAILBOX: safe(),
  'SHELF_ARCHIVE.0': shelf(0),
  'SHELF_ARCHIVE.1': shelf(6),
  'SHELF_ARCHIVE.2': shelf(20),
  'SHELF_ARCHIVE.3': shelf(48, true),
});
