import * as THREE from 'three';
import { audio } from '../core/audio';
import { W } from '../warp/state';
import { SEC } from './nav';
import type { Harbour } from './harbour';
/** Plates to read in the streets of Aurelia. [name, sector, along the street, across, height, what is asked, what it says] */
const PLATES: [string, number, number, number, number, string, string[]][] = [
  ['keel', 1, -6.4, -151.4, .98, 'Read the plate', ['THE KEEL. This is what is left of PATIENCE, the first hull that came to this star. Seventy-eight metres, one hundred and sixty-two people, eleven years of building.', 'Her plates went into the first deck of the city: you are standing on some of them. The bronze that still hangs on her ribs was the inside of her galley.', 'Everybody who is born here is carried once along the planks, from the stern to the bow.']],
  ['helix', 150, 0, -26.6, 1.5, 'Read about the hall', ['HELIX CENTRAL. One hundred and fifty-six metres from wall to wall. Before there was a city here, this was the workshop in which its first beams were bent, and it had a round roof so that the crane could reach every corner.', 'The roof you see is the third. Forty-two blades, each hung from the hub and none of them touching the next, so that the whole wheel can breathe when the shutters open in the morning and the air grows warm.', 'Stand in the middle and look up through the hub. Two hundred and twenty metres above you the Bough ends. The people who live there look down through the same hole and see you.']],
  ['gardens', 151, -23.4, -84.2, .7, 'Read the stone', ['THE FOUR GARDENS. Seven steps each. The water that runs down beside the stairs has been through the filters of the station: a quarter of an hour ago somebody washed a train with it.', 'The bridge takes you back to the platforms without a single stair. The builders made it for a gardener with a bad knee, whose name was Ansa Birk. She used it for thirty-one years.']],
];
export class Sights {
  private seen(id: string) { const L = ((W.science as any)['aur.read'] ||= []) as string[]; if (!L.includes(id)) L.push(id); }
  constructor(h: Harbour) {
    for (const [id, s, x, n, z, label, text] of PLATES) { const at = new THREE.Vector3(); let k = 0, set = false; h.g.things.add({ id: 'aur.see.' + id, space: h.city, r: 2.6, cone: .78, at: (o: THREE.Vector3) => { if (!set && h.crowd.ready) { h.crowd.pos((s + .5) * SEC + x, n, z, at); set = true; } return set ? o.copy(at) : o.set(1e9, 0, 0); }, label: () => h.g.ui.talking ? null : label, act: () => { audio.one('tick', .1); k = 0; this.seen(id); const u = h.g.ui, page = () => u.dialog(id === 'keel' ? 'Bronze plate' : 'Plate', `${k + 1} of ${text.length}`, text[k], [...(k + 1 < text.length ? [{ t: 'Read on', f: () => { k++; page(); } }] : []), { t: 'Enough', f: () => u.endDialog() }]); page(); } } as any); }
  }
}
