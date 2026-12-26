import * as THREE from 'three';
import { W } from './medium';
import type { Post } from '../core/post';
/** The light of a region, painted on purpose: what the dark is made of overhead, straight ahead and underfoot; what daylight still gets here; how the picture is developed */
export interface Mood { /** the dark at the horizon, overhead, underfoot */ h: V; u: V; n: V; /** daylight, scatter, clearness: times the place's own */ e?: V; s?: V; k?: V; /** how fast daylight dies on the way down, times the place's own (small red = golden water) */ d?: V; sat?: number; con?: number; exp?: number; auto?: number; bloom?: number; vig?: number; tint?: V; lift?: V; /** how thick beams look */ haze?: number; /** specks */ snow?: V; }
type V = [number, number, number];
const T: Mood[] = [
  /* Duckwalk: the first morning of term. Jade, and a pale window overhead */ { h: [.0004, .0012, .0011], u: [.0008, .0018, .0016], n: [.0002, .0005, .0004], e: [1.25, 1.02, .80], s: [1.0, .62, .40], k: [1.0, .84, .92], sat: 1.06, con: 1.26, exp: .92, auto: .34, bloom: .14, haze: 1.0 },
  /* Stonerows: bottle glass, and the light comes down in bars */ { h: [.0002, .0016, .0013], u: [.0004, .0026, .0022], n: [.0001, .0004, .0003], e: [.95, 1.0, .66], s: [.8, .72, .36], k: [1.0, .80, .96], sat: 1.06, con: 1.30, exp: .90, auto: .32, bloom: .14, haze: 1.0 },
  /* The Stalls: indigo, with the light behind the pipes */ { h: [.0046, .0040, .0150], u: [.0030, .0044, .0185], n: [.0010, .0007, .0032], e: [.78, .56, 1.0], s: [2.0, .66, 1.12], k: [.9, .9, .82], sat: .96, con: 1.24, exp: .84, auto: .32, bloom: .14 },
  /* Kettle Row: somebody has left the range on */ { h: [.0100, .0022, .0018], u: [.0012, .0006, .0022], n: [.0230, .0066, .0012], k: [.50, .66, .84], sat: 1.08, con: 1.24, auto: .40, bloom: .2, tint: [1.03, .99, .95], haze: .9 },
  /* The Hayloft: honey, from above */ { h: [.0050, .0026, .0012], u: [.0110, .0060, .0016], n: [.0005, .0004, .0009], k: [.46, .56, .82], sat: 1.05, con: 1.26, auto: .34, bloom: .2, tint: [1.02, 1.0, .95], haze: .8 },
  /* The Long Drop: a blue coin of day at the top */ { h: [.0009, .0030, .0085], u: [.0050, .0210, .0420], n: [.0001, .0003, .0010], k: [.8, .76, .70], sat: 1.05, con: 1.24, auto: .40, bloom: .16 },
  /* The Threshing Floor: moonlight, and there is no moon */ { h: [.0020, .0026, .0034], u: [.0010, .0014, .0024], n: [.0004, .0005, .0007], k: [.52, .48, .46], sat: .78, con: 1.24, auto: .44, bloom: .16, tint: [.98, 1.0, 1.02] },
  /* Cold Pantry: lit from under the shelf */ { h: [.0008, .0052, .0062], u: [.0004, .0010, .0024], n: [.0010, .0120, .0120], k: [.62, .48, .50], sat: 1.06, con: 1.28, auto: .30, bloom: .2 },
  /* Grandfather's Rib: his heart is still in it */ { h: [.0052, .0012, .0013], u: [.0010, .0006, .0014], n: [.0030, .0007, .0005], k: [.46, .56, .60], sat: 1.0, con: 1.24, auto: .42, bloom: .18 },
  /* Lost Property: a lamp somebody turned low */ { h: [.0050, .0032, .0022], u: [.0016, .0012, .0016], n: [.0030, .0018, .0008], k: [.52, .58, .74], sat: .96, con: 1.18, auto: .46, bloom: .16, tint: [1.02, 1.0, .96] },
  /* The Stair: a door open at the top of it */ { h: [.0026, .0030, .0050], u: [.0165, .0178, .0215], n: [.0003, .0003, .0006], k: [.62, .56, .54], sat: .8, con: 1.28, auto: .36, bloom: .18 },
  /* The Well */ { h: [.0007, .0010, .0030], u: [.0004, .0008, .0022], n: [.0000, .0000, .0001], k: [.6, .5, .46], sat: .9, con: 1.3, auto: .30, bloom: .22 },
  /* open slope */ { h: [.0012, .0052, .0072], u: [.0014, .0074, .0125], n: [.0003, .0011, .0016], k: [.86, .80, .78], sat: 1.0, con: 1.18, auto: .48, bloom: .14 },
  /* The Undercroft: something here has been going off for a long time */ { h: [.0024, .0046, .0010], u: [.0004, .0008, .0006], n: [.0050, .0076, .0008], k: [.56, .50, .78], sat: 1.0, con: 1.28, auto: .32, bloom: .18 },
  /* open water, by day, at dusk and without light: never a region of its own */ { h: [.0012, .0052, .0072], u: [.0014, .0074, .0125], n: [.0003, .0011, .0016] }, { h: [.0008, .0030, .0052], u: [.0010, .0040, .0080], n: [.0002, .0006, .0010] }, { h: [.0004, .0009, .0020], u: [.0004, .0010, .0024], n: [.0001, .0002, .0004] },
  /* The Long Grass: late June, lying on your back in it */ { h: [.0012, .0030, .0006], u: [.0050, .0085, .0016], n: [.0004, .0008, .0002], e: [2.0, 1.55, .8], s: [3.4, .92, .20], k: [.42, .72, 1.05], d: [.215, .90, 1.3], sat: .98, con: 1.24, exp: .94, auto: .36, bloom: .16, tint: [1.03, 1.0, .93], haze: 1.25 },
  /* The Allotments: Sunday morning */ { h: [.0006, .0030, .0034], u: [.0010, .0040, .0046], n: [.0004, .0011, .0010], e: [1.55, 1.12, .98], s: [.62, .62, .46], k: [.60, .66, .70], sat: 1.14, con: 1.18, exp: .94, auto: .30, bloom: .14, haze: .8 },
  /* The Candle Works: every wick lit */ { h: [.0110, .0046, .0014], u: [.0010, .0005, .0006], n: [.0330, .0142, .0034], k: [.34, .62, .86], sat: 1.06, con: 1.32, auto: .38, bloom: .24, tint: [1.03, .99, .93], haze: .9 },
  /* The Tannery */ { h: [.0170, .0018, .0018], u: [.0014, .0002, .0006], n: [.0110, .0014, .0010], k: [.34, .74, .80], sat: 1.04, con: 1.34, auto: .38, bloom: .18, tint: [1.03, .98, .97] },
  /* The Dovecote: dusk, and they are coming in */ { h: [.0074, .0050, .0165], u: [.0230, .0150, .0420], n: [.0008, .0006, .0020], k: [.54, .58, .50], sat: 1.0, con: 1.26, auto: .38, bloom: .20 },
  /* The Ice House: it keeps its own light */ { h: [.0105, .0215, .0280], u: [.0028, .0070, .0115], n: [.0190, .0350, .0420], k: [.62, .52, .48], sat: .90, con: 1.22, auto: .40, bloom: .18, tint: [.98, 1.0, 1.03] },
  /* Under the Bed: no */ { h: [.0007, .0006, .0008], u: [.0001, .0001, .0001], n: [.0010, .0008, .0007], k: [.62, .60, .60], sat: .74, con: 1.30, auto: .34, bloom: .2 },
  /* The Fairground: closing time */ { h: [.0098, .0034, .0088], u: [.0014, .0012, .0058], n: [.0150, .0066, .0050], k: [.35, .62, .64], sat: 1.10, con: 1.30, auto: .40, bloom: .24, haze: .9 },
];
const M: Mood[] = [
  /* The Doorstep: the day behind you, and a hall lamp ahead */ { h: [.0120, .0104, .0094], u: [.0100, .0088, .0084], n: [.0100, .0074, .0052], sat: 1.02, con: 1.14, auto: .5, bloom: .13 },
  /* The Long Corridor: gaslight, turned down for the night */ { h: [.0122, .0082, .0050], u: [.0050, .0036, .0034], n: [.0136, .0088, .0046], sat: 1.04, con: 1.18, auto: .46, bloom: .15, tint: [1.02, 1.0, .96] },
  /* The Wallpaper Room: arsenic green, and it was fashionable */ { h: [.0100, .0136, .0086], u: [.0046, .0072, .0052], n: [.0112, .0118, .0070], sat: 1.08, con: 1.16, auto: .5, bloom: .13 },
  /* The Coal Hole: blue black, and glitter in it */ { h: [.0040, .0046, .0066], u: [.0016, .0020, .0034], n: [.0048, .0048, .0060], sat: .92, con: 1.26, auto: .40, bloom: .18 },
  /* The Pantry: salt, and a pink of ham */ { h: [.0210, .0168, .0152], u: [.0120, .0104, .0110], n: [.0230, .0176, .0138], sat: 1.04, con: 1.10, auto: .56, bloom: .12 },
  /* The Glasshouse: four in the afternoon, in green glass */ { h: [.0220, .0262, .0140], u: [.0330, .0350, .0220], n: [.0110, .0142, .0076], sat: 1.08, con: 1.10, auto: .58, bloom: .16, tint: [1.0, 1.01, .96] },
  /* The Nursery: a night light */ { h: [.0092, .0128, .0250], u: [.0120, .0150, .0300], n: [.0130, .0110, .0140], sat: 1.04, con: 1.12, auto: .5, bloom: .18 },
  /* The Ballroom: the candles have been out for some time */ { h: [.0190, .0132, .0100], u: [.0090, .0064, .0070], n: [.0236, .0164, .0106], sat: 1.04, con: 1.14, auto: .5, bloom: .17 },
  /* The Cathedral: rust, and the red of a lamp that is never let go out */ { h: [.0230, .0070, .0044], u: [.0088, .0028, .0030], n: [.0270, .0092, .0048], sat: 1.06, con: 1.22, auto: .44, bloom: .17 },
  /* The Bathroom: cold tap */ { h: [.0074, .0166, .0212], u: [.0050, .0120, .0170], n: [.0100, .0206, .0246], sat: 1.02, con: 1.14, auto: .5, bloom: .16 },
  /* The Boiler Room: well, it is a boiler room */ { h: [.0340, .0112, .0032], u: [.0110, .0036, .0024], n: [.0460, .0160, .0036], sat: 1.08, con: 1.20, auto: .46, bloom: .20, tint: [1.03, .99, .94] },
  /* Under the Stairs: shoe polish, and quiet */ { h: [.0074, .0062, .0056], u: [.0026, .0022, .0024], n: [.0092, .0076, .0058], sat: .90, con: 1.20, auto: .44, bloom: .14 },
  /* Grandfather: brass by lamplight */ { h: [.0142, .0102, .0058], u: [.0190, .0140, .0080], n: [.0070, .0052, .0040], sat: 1.04, con: 1.18, auto: .46, bloom: .17 },
  /* the ways between: no */ { h: [.0040, .0034, .0032], u: [.0020, .0018, .0018], n: [.0050, .0042, .0036], sat: .94, con: 1.22, auto: .44, bloom: .14 },
  /* The Attic: dust, and a skylight somebody papered over */ { h: [.0220, .0156, .0104], u: [.0330, .0242, .0170], n: [.0110, .0080, .0062], sat: 1.0, con: 1.14, auto: .5, bloom: .16 },
  /* The Library: leather, and one green lamp */ { h: [.0084, .0052, .0028], u: [.0026, .0018, .0020], n: [.0096, .0060, .0030], k: [.46, .50, .58], sat: 1.04, con: 1.22, auto: .42, bloom: .18, tint: [1.02, 1.0, .95] },
  /* The Sewing Room: north light, through net */ { h: [.0128, .0104, .0128], u: [.0084, .0076, .0110], n: [.0136, .0100, .0098], k: [.60, .62, .66], sat: 1.06, con: 1.16, auto: .46, bloom: .15 },
  /* The Mushroom Cellar: a warmth with something wrong in it */ { h: [.0062, .0074, .0050], u: [.0026, .0040, .0044], n: [.0110, .0082, .0036], k: [.62, .60, .66], sat: 1.06, con: 1.20, auto: .42, bloom: .20 },
  /* The Wine Cellar: a candle, and the dark behind the cask */ { h: [.0076, .0036, .0022], u: [.0022, .0012, .0014], n: [.0088, .0042, .0022], k: [.60, .66, .74], sat: 1.04, con: 1.26, auto: .38, bloom: .20, tint: [1.02, .99, .95] },
  /* Under the Floorboards: what is left over from a party */ { h: [.0056, .0038, .0024], u: [.0102, .0070, .0036], n: [.0036, .0026, .0022], k: [.80, .82, .86], sat: 1.0, con: 1.26, auto: .36, bloom: .20, tint: [1.02, 1.0, .95] },
  /* The Hearth: firelight */ { h: [.0150, .0066, .0030], u: [.0056, .0026, .0024], n: [.0200, .0088, .0034], k: [.62, .70, .80], sat: 1.08, con: 1.22, auto: .42, bloom: .22, tint: [1.03, .99, .94] },
  /* The Music Room: the lights are going down */ { h: [.0112, .0060, .0052], u: [.0050, .0030, .0040], n: [.0132, .0066, .0046], k: [.52, .58, .66], sat: 1.06, con: 1.24, auto: .40, bloom: .20 },
  /* The Icebox: it is not the cold, it is the hum */ { h: [.0190, .0290, .0350], u: [.0150, .0250, .0330], n: [.0200, .0280, .0320], k: [.60, .56, .54], sat: .92, con: 1.12, auto: .56, bloom: .16, tint: [.98, 1.0, 1.03] },
  /* The Toy Cupboard: a door left open a little */ { h: [.0118, .0092, .0104], u: [.0050, .0046, .0072], n: [.0140, .0104, .0082], k: [.60, .62, .66], sat: 1.08, con: 1.18, auto: .46, bloom: .16 },
  /* The Back Garden: a quarter past nine, in June, and nobody has called you in */ { h: [.0090, .0140, .0224], u: [.0056, .0104, .0236], n: [.0056, .0086, .0072], k: [.36, .34, .34], sat: 1.04, con: 1.20, auto: .44, bloom: .20, tint: [.99, 1.0, 1.02] },
];
const L: Mood[] = [
  /* The Taproot: a lamp left on in the hall, and the green of what looks in */ { h: [0.0340, 0.0294, 0.0189], u: [0.0184, 0.0202, 0.0152], n: [0.0437, 0.0336, 0.0198], k: [0.42, 0.403, 0.42], sat: 1.06, con: 1.12, auto: 0.5, exp: 1.5, bloom: 0.15 },
  /* The Rootway: the light of a wood an hour before rain */ { h: [0.0161, 0.0294, 0.0271], u: [0.0253, 0.0437, 0.0391], n: [0.0253, 0.0239, 0.0166], k: [0.44, 0.422, 0.44], sat: 1.06, con: 1.14, auto: 0.46, exp: 1.35, bloom: 0.16 },
  /* The Lamp Orchard: dusk in a warm country */ { h: [0.0300, 0.0190, 0.0420], u: [0.0420, 0.0270, 0.0760], n: [0.0400, 0.0210, 0.0200], k: [0.28, 0.269, 0.28], sat: 1.1, con: 1.12, auto: 0.48, exp: 1.12, bloom: 0.2, tint: [1.02, .99, 1.01] },
  /* The Quilt: somebody else's Sunday morning */ { h: [0.0375, 0.0575, 0.0540], u: [0.0525, 0.0725, 0.0775], n: [0.0275, 0.0415, 0.0300], k: [0.21, 0.202, 0.21], sat: 1.06, con: 1.08, auto: 0.54, exp: 1.5, bloom: 0.15 },
  /* Lily Water: no moon, and moonlight all the same */ { h: [0.0158, 0.0394, 0.0566], u: [0.0216, 0.0528, 0.0792], n: [0.0096, 0.0288, 0.0360], k: [0.29, 0.278, 0.29], sat: 1.08, con: 1.14, auto: 0.46, exp: 1.3, bloom: 0.2, tint: [1.0, 1.0, 1.02] },
  /* The Bathhouse: inside a shell */ { h: [0.0666, 0.0414, 0.0396], u: [0.0756, 0.0522, 0.0540], n: [0.0648, 0.0360, 0.0306], k: [0.42, 0.403, 0.42], sat: 1.04, con: 1.04, auto: 0.58, exp: 1.2, bloom: 0.18, tint: [1.02, 1.0, .99] },
  /* The Gills: candle and lilac */ { h: [0.0480, 0.0360, 0.0528], u: [0.0696, 0.0480, 0.0552], n: [0.0312, 0.0264, 0.0408], k: [.38, .38, .38], sat: 1.04, con: 1.1, auto: 0.5, exp: 1.3, bloom: 0.17 },
  /* The Choir: green glass, very old */ { h: [0.0240, 0.0360, 0.0290], u: [0.0560, 0.0700, 0.0480], n: [0.0240, 0.0250, 0.0230], k: [.30, .28, .30], sat: 1.06, con: 1.18, auto: 0.44, exp: 1.25, bloom: 0.17 },
  /* The Herbarium: brown paper */ { h: [0.0361, 0.0258, 0.0144], u: [0.0228, 0.0163, 0.0106], n: [0.0437, 0.0315, 0.0175], k: [.40, .40, .44], sat: 1.0, con: 1.12, auto: 0.5, exp: 1.35, bloom: 0.13, tint: [1.02, 1.0, .96] },
  /* The Vein: honey held up to a window */ { h: [0.0551, 0.0266, 0.0065], u: [0.0285, 0.0152, 0.0076], n: [0.0798, 0.0361, 0.0061], k: [.52, .54, .62], sat: 1.1, con: 1.18, auto: 0.46, exp: 1.2, bloom: 0.22, tint: [1.03, 1.0, .95] },
  /* The Seed Vault: frost on a night in March */ { h: [0.0171, 0.0220, 0.0296], u: [0.0114, 0.0160, 0.0247], n: [0.0247, 0.0277, 0.0315], k: [.40, .38, .38], sat: 0.96, con: 1.18, auto: 0.44, exp: 1.25, bloom: 0.15 },
  /* The Blind Meadow: what white does when nobody has ever looked at it */ { h: [0.0260, 0.0320, 0.0380], u: [0.0100, 0.0132, 0.0200], n: [0.0400, 0.0460, 0.0500], k: [.36, .34, .34], sat: 0.88, con: 1.16, auto: 0.46, exp: 1.2, bloom: 0.15 },
  /* The Bottles: a glass of something held against the light */ { h: [0.0209, 0.0380, 0.0106], u: [0.0144, 0.0247, 0.0095], n: [0.0380, 0.0285, 0.0114], k: [.60, .56, .66], sat: 1.12, con: 1.2, auto: 0.44, exp: 1.2, bloom: 0.19, tint: [1.0, 1.01, .95] },
  /* The Bramble: a bruise */ { h: [0.0282, 0.0153, 0.0201], u: [0.0299, 0.0180, 0.0299], n: [0.0272, 0.0163, 0.0136], k: [0.52, 0.55, 0.55], sat: 0.96, con: 1.24, auto: 0.46, exp: 1.4, bloom: 0.14 },
  /* The Loom: moonlight through a wedding dress */ { h: [0.0300, 0.0275, 0.0400], u: [0.0375, 0.0350, 0.0550], n: [0.0225, 0.0200, 0.0275], k: [0.27, 0.27, 0.26], sat: 0.94, con: 1.18, auto: 0.46, exp: 1.3, bloom: 0.17 },
  /* The Cuttings: a greenhouse where the blinds are down */ { h: [0.0310, 0.0433, 0.0238], u: [0.0433, 0.0593, 0.0342], n: [0.0228, 0.0264, 0.0150], k: [0.4, 0.36, 0.42], sat: 1.0, con: 1.18, auto: 0.48, exp: 1.35, bloom: 0.15, tint: [1.0, 1.02, .96] },
  /* The Sundew Flats: the inside of an eyelid */ { h: [0.0551, 0.0163, 0.0209], u: [0.0437, 0.0133, 0.0247], n: [0.0646, 0.0209, 0.0171], k: [.36, .39, .38], sat: 1.1, con: 1.18, auto: 0.44, bloom: 0.21, tint: [1.03, .98, .99] },
  /* The Theatre: house lights down */ { h: [0.0347, 0.0106, 0.0114], u: [0.0143, 0.0061, 0.0114], n: [0.0388, 0.0143, 0.0102], k: [0.3, 0.34, 0.34], sat: 1.06, con: 1.24, auto: 0.44, exp: 1.25, bloom: 0.2 },
  /* The Compost: what a haystack is like in the middle */ { h: [0.0380, 0.0158, 0.0059], u: [0.0116, 0.0066, 0.0059], n: [0.0660, 0.0215, 0.0050], k: [0.55, 0.6, 0.66], sat: 1.04, con: 1.24, auto: 0.44, exp: 1.25, bloom: 0.19, tint: [1.02, .99, .95] },
  /* The Heart: gold, a long way in */ { h: [0.0440, 0.0330, 0.0154], u: [0.0286, 0.0286, 0.0220], n: [0.0638, 0.0418, 0.0154], k: [.34, .34, .38], sat: 1.08, con: 1.16, auto: 0.46, exp: 1.2, bloom: 0.21, tint: [1.01, 1.0, .98] },
  /* a root, from inside */ { h: [0.0106, 0.0129, 0.0106], u: [0.0076, 0.0103, 0.0091], n: [0.0137, 0.0133, 0.0095], k: [.74, .72, .76], sat: 1.0, con: 1.18, auto: 0.44, exp: 1.3, bloom: 0.14 },
];
export const MOODS: Record<string, Mood[]> = { tarn: T, mars: M, lyravia: L };
const v = () => new THREE.Vector3(1, 1, 1);
/** goes from one region's light to the next at the speed eyes do */
export class Moods {
  private e = v(); private s = v(); private k = v(); private dd = v(); private tint = v(); private lift = new THREE.Vector3(); private n = [1, 1.1, 1, .5, .12, .42, 1]; private first = true; private t = new THREE.Vector3();
  /** how far the lights have been turned down for something that is to be seen by candles; below nought: how far up, on a good day */ dusk = 0; private dk = 0;
  constructor(public list: Mood[]) { }
  at(z: number) { return this.list[Math.max(0, z)] as Mood | undefined; }
  tick(z: number, dt: number) { const m = this.at(z); if (!m) return; const a = this.first ? 1 : 1 - Math.exp(-dt * .65), t = this.t; this.first = false; const g = (o: THREE.Vector3, x: V | undefined, d: V) => { const q = x || d; o.lerp(t.set(q[0], q[1], q[2]), a); }; const one: V = [1, 1, 1], D = 1 - .86 * this.dusk, lo = (x: V | undefined): V => { const q = x || one; return Math.abs(D - 1) < .001 ? q : [q[0] * D, q[1] * D, q[2] * D]; }; this.dk += (this.dusk - this.dk) * a; g(W.uGlow.value, lo(m.h), one); g(W.uGlowU.value, lo(m.u), one); g(W.uGlowN.value, lo(m.n), one); g(this.e, m.e, one); g(this.s, m.s, one); g(this.k, m.k, one); g(this.dd, m.d, one); g(this.tint, m.tint, one); g(this.lift, m.lift, [0, 0, 0]); const N = [m.sat ?? 1.04, m.con ?? 1.12, m.exp ?? 1, m.auto ?? .5, m.bloom ?? .12, m.vig ?? .46, m.haze ?? 1]; N.forEach((x, i) => this.n[i] += (x - this.n[i]) * a); }
  /** after the view has set its own numbers */
  paint(look: Post['look'], day: number[]) { const n = this.n; Object.assign(look, { sat: n[0], contrast: n[1], exposure: n[2], auto: n[3] * (1 - .55 * Math.max(0, this.dk)), bloom: n[4] + .05 * Math.max(0, this.dk), vignette: n[5] }); look.tint.setRGB(this.tint.x, this.tint.y, this.tint.z); look.lift.setRGB(this.lift.x, this.lift.y, this.lift.z); W.uE0.value.multiply(this.e); void day; }
  get clear() { return this.k; } get fall() { return this.dd; } get scatter() { return this.s; } get haze() { return this.n[6]; }
}
