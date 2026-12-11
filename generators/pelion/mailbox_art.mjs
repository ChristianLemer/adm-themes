// Pelion's mailbox and archive shelf (tools/mailbox_art/pelion.mjs, run as `node tools/mailbox_art.mjs pelion`): the
// mailbox a herm of Hermes, the messenger: a square marble pillar under the god's bearded head (dark curls, open eyes, a
// grey beard), a marble capital with the letter slot cut under it, where the app hangs the red seal while letters wait
// (the anchor seal [6, 11]), the shaft lit on its left, a painted blue band, a stepped marble plinth. The shelf is the
// base bookcase (olive-wood pigeonholes, papyrus scrolls with red ribbons: already Pelion's in its palette), drawn
// again here so the sheet is whole.
// Slots: marble X (lit) s 4 9 6, the slot n, hair U i w, skin : ;, beard S 7, brows ], eyes X k, paint u, outline k.
import { shelf } from './kit.mjs';

const row = (pad, body) => { const r = '.'.repeat(pad) + body; return r.padEnd(20, '.'); };
const SHAFT = row(4, 'kXsssssss49k');
export const herm = () => {
  const rows = [
    row(7, 'kkkkkk'),
    row(6, 'kUUUUUUk'),
    row(5, 'kUUwUUUUik'),
    row(5, 'kU::::::Uk'),
    row(5, 'k:]]::]]:k'),
    row(5, 'k:kX::kX:k'),
    row(5, 'k:::;;:::k'),
    row(5, 'k7S7;;7S7k'),
    row(5, 'kS77SS77Sk'),
    row(6, 'kS7SS7Sk'),
    row(3, 'kkXXXXXXXXXXkk'),
    row(3, 'kXnnnnnnnnnn9k'),
    ...Array(4).fill(SHAFT),
    row(4, 'kXuuuuuuuu9k'),
    ...Array(11).fill(SHAFT),
    row(3, 'kXXXXXXXXXXX9k'),
    row(2, 'kXs4s4s4s4s4s49k'),
    row(2, 'k66666666666666k'),
    row(2, 'kkkkkkkkkkkkkkkk'),
  ];
  if (rows.length !== 32 || rows.some(r => r.length !== 20)) throw new Error('herm: not 20 x 32');
  return rows;
};

export default () => ({
  MAILBOX: herm(),
  'SHELF_ARCHIVE.0': shelf(0),
  'SHELF_ARCHIVE.1': shelf(6),
  'SHELF_ARCHIVE.2': shelf(20),
  'SHELF_ARCHIVE.3': shelf(48, true),
});
