import type { Sheet } from '../census';
const L = (s: string) => s.trim().split('\n');
/** From the Census of the House, kept by E. Wren. Wet: the Bath, and the pond at the bottom of the garden */
export const WET_SHEET: Sheet = {
  perch: L(`
Tap Washer | .8-1.3 Tar m=c8c8d0 ring5*.7 belly=a tail=a rough.1 @9 shoal12-20 common | It is because of one of these. It is always because of one of these.
Blind Butler | 1.4-2.2 Pearl m=e8c8c0 eye.3 belly=b dorsal=b tail=c clear.4 beard=a @9 pack3-6 | He has not got eyes, and he has never yet spilt anything.
Pond Goldfish, Escaped | 1-1.6 Marmalade m=ffffff patch4*.8 tail=e tail1.3 film.5 dorsal=a @24 pack3-7 common | Won at a fair, three pins, in a bag. She has put on eleven pounds, and is not going back in it.
Soap Dish | 1.2-1.8 Rose m=ffffff marble4*.7 rough.03 belly=a tail=b @9 shy pack2-5 | I had him. I had him again.
Old Silver | 1.2-2 Pewter m=ffffff streak8*.4 film.8 rough.05 dorsal=c tail=a @9 shoal10-18 common | They turn, all of them, and there is the whole canteen, for a moment, laid.
Ferryman's Penny | 1-1.5 Copper m=5aa088 belly=b lamp1 *row6*.8 l=a0ffe0 tail=c @9 follow pack4-8 | Two of them, as a rule. One for each eye.
Tench, Family Doctor | 1.4-2.2 Olive m=f0d060 belly=b beard=a tail=a rough.15 @24 pack1-3 | He rubs along beside whoever is poorly. They feel better, and he looks a little worse, and he swims off to have a lie-down.
Minnow, Major | .7-1.1 Moss m=f0e8c0 line6*.8 tail=b @24 shoal14-24 common | They hold a parade. The one who holds it is the same size as the rest, but has got a voice.
Plug Chain | 1-1.6 Pewter m=2a2a30 net8*.7 dorsal=d horn=a tail=c rough.08 @9 guard pack2-5 | He holds on to the plug. If I knew what he knew, he says, I would hold on to it as well.`).map(l => l.replace(' lamp1 ', ' ')),
  hatchet: L(`
Shaving Mirror | 1-1.6 Pearl film1 rough.02 m=ffffff tooth=a tail=a @9 shoal8-14 | I looked in it. I looked better than that this morning.
Hip Bath | 1.2-1.8 Milk m=3a6ab0 china5*.7 tooth=b tail=c *row8*.7 @9 pack3-6 | One's knees come up on either side of one's ears.
Moonlit Coin | .9-1.4 Pewter film.8 *belly*.7 l=c0d8ff tail=b rough.05 @24,9 shoal10-16 common | There is a handful of them on the bottom of the pond. One made a wish, and they all went the other way.
Black Glass | 1.2-1.8 Night *row10*1 l=80b0ff tooth=a lure=a tail=d @9 hunt pack2-4 | Ten small blue windows, in a row, and nobody in.`),
  box: L(`
Bar of Soap | 1-1.6 Mint m=ffffff stitch3*.4 rough.03 film.4 dorsal=a tail=a @9 pack2-4 common | It used to say something along the side. It is down to the L.
Money Box | 1-1.6 Flamingo m=ffffff tail=b spot5*.5 rough.05 horn=a @9,24 shy pack1-3 | Rattle him, and he tells one that there is nothing in there but buttons.
Biscuit Tin, Submerged | 1.4-2 Custard m=c02830 rosette5*.8 stud=a tail=c rough.1 @9 pack2-4 | The king is on the lid. He has let his beard go.
Sandwich Box | 1.2-1.8 Tobacco m=f0e8d0 patch4*.7 handle=a tail=d @24 follow pack1-3 | Somebody has left it on the bank, and it has come back in, to see if there was any more.`),
  coel: L(`
Uncle Under the Plughole | 2.6-3.8 Slate m=c8d0d0 helm=a tooth=a tail=b crackle6*.6 @9 rare guard | He went down it, when he was three. He got on very well.
Cistern Lodger | 2-3 Bottle m=a0b8a0 tooth=b tail=a dorsal=a silt.2 @9 asleep pack1-2 | Pull the chain, and he comes round. He says good morning, and he goes round again.
Boathouse Keeper | 1.6-2.4 Tobacco m=e8d8b0 wood5*.6 tail=d tooth=a @24 sulk pack1-1 | It is a pin an hour. I was only looking at them. It is a pin an hour to look at them.
Old Red | 2.4-3.4 Brick m=f0d8c0 scale14*1 helm=a tail=f tooth=b @9 still rare | He was in the sandstone. He got up, he says, because of the noise.`),
  flat: L(`
Bath Stopper | 1-1.6 Tar m=8a8a98 ring3*.6 rim=a tail=a rough.1 @9 still pack1-3 | He lies on the hole. It is a very responsible position, and it is always wet.
Lily Pad's Shadow | 1.4-2.2 Moss m=e8f0b0 marble4*.5 leaf=a rim=b tail=b @24 still pack1-2 common | One steps from pad to pad, and one of them has gone down a little, and is looking at the bottom of one's boot.
Newspaper Boat | 1.2-1.8 Ash m=101010 news5*1 crest=a tail=c @24 high pack2-3 | It got nearly the whole way across, and it had the tennis on it.
Flannel | 1.2-1.8 Peach m=ffffff gingham6*.7 fur1 rim=a tail=a @9 pack2-4 common | It has been behind everybody's ears, and has heard it all.`).map(l => l.replace(' fur1 ', ' ')),
  ray: L(`
Bath Sheet | 2.4-3.6 Milk m=6a90c0 stitch3*.6 tail=a frill=a @9 pack1-3 | Large, warm, held out. One steps into it. It does not let one's arms out again.
Trapdoor in the Water | 2.8-4 Anthracite m=5a6a7a wood4*.7 thorn=a tail=b @9 bluff rare | It opened, a very long way down, and there was a light, and somebody looked up through it, and it shut.
Pond Kite | 1.2-1.8 Leaf m=f0e060 dice4*.6 tail=a lamp=a @24 pack1-3 | He got it out of the tree. He will not say what he was doing in the tree.`),
  eel: L(`
Plughole Hair | 2-3.2 Soot tooth=a dorsal=a m=5a4a40 silt.2 @9 pack2-4 | I pulled. It came. It went on coming, and on the other end there was a face, and it was as unhappy about it as I was.
Bath Chain | 2-3 Pewter bead12*1 dorsal=b tooth=b film.6 rough.05 tip=a @9 pack2-4 common | One pulls it, and the sea goes down a little.
Jellied | 1.6-2.4 Smoke clear.8 glass1 film.5 tooth=a dorsal=c @9,24 pack2-5 | It was alive until the vinegar.
Mr. Overshoe's Eel | 3-4.6 Bottle m=f0d880 beard=a horn=a tooth=b dorsal=a marble5*.5 @9 hunt rare | It had his overshoe. I came to see about it, and it had his other one, and it had Mr. Overshoe.
Weed Among | 1.6-2.4 Moss m=c0d080 dorsal=c streak8*.6 pouch=a tooth=a @24 still pack2-5 common | There were fourteen stalks of it, waving, and it was waving the other way.
Live Rail | 2.4-3.6 Navy *lines14*1.2 l=70c0ff tooth=b dorsal=b tip=a @9 bites pack1-3 | It is the one in the middle.`).map(l => l.replace('Smoke', 'Storm')),
  oar: L(`
Spare Ribbon | 4-6 Pearl m=e85070 crest=a tail=c film1 line10*.4 @9 pairs rare | They go by one above the other, very slowly, quite upright, like two people looking for their seats.
High-water Mark | 5-8 Frost m=6090b0 crest=b tail=d *row14*.8 l=b0e0ff @9 rare high giant | He goes round the wall at the level the water used to be. He has not been told. He looks at us, underneath, as if we had taken our hats off in church.
Punt Pole | 2-3 Tobacco m=e8d0a0 wood4*.6 crest=a tail=e @24 pack1-2 | I pushed. It stuck. I stayed on the pole, and the punt went on. I have since found out that it was not stuck.`),
  horse: L(`
Airing Horse | 1.2-2 Linen m=6a8ac0 dorsal=a barber7*.6 crown=a @9 pack2-4 common | Three shirts and a towel, going round the Bath at a trot.
Chess Knight, Wet | 1.2-1.8 Bone dorsal=b crown=a rough.06 m=3a2a20 @9 parade pack2-4 | Two forward, one across. He is in front of one, and then he is in front of one from the side.
Pond Weed Pony | .9-1.4 Pea leaf=a thorn=a dorsal=a m=f0f0a0 @24 pack3-6 common | They tie themselves on by their tails, and lean out, and go nowhere at a gallop.`),
  angler: L(`
Night Light Upstairs | 1.8-2.8 Ink tooth=a crest=a tail=b lure1.3 l=ffd8a0 @9 lure rare | There is a light on the landing. There is not a landing. I had one foot out of the car.
Bathroom Light Pull | 1.4-2.2 Milk m=c0c8d0 tooth=b beard=a tail=c lure1.4 l=f0f8ff @9 lure pack1-1 | One pulls the string. It goes click. It is dark, and one hears it swallow the string.
Will-o'-the | 1-1.6 Moss tooth=a tail=a lure1.2 l=a0ff90 dorsal=a @24 lure pack1-2 | A little green light, over the pond, saying that it knows a short way.`),
  shark: L(`
The Bath Toy | 3-4.6 Lemon m=e87020 saddle*.6 dorsal=a tail=a rough.05 @9 rare bold giant | It was yellow. It had an orange nose. It was very cheerful, and it was twelve metres long, and I got out on the taps.
Sharp Practice | 2.4-3.4 Pewter dorsal=b tail=b film.4 fade*.5 @9 hunt pack1-2 | He offered me a contract. It had teeth in it, and I said so, and he said that everybody notices that.
Saw, Musical | 2.4-3.4 Tobacco saw=a dorsal=a tail=e m=e0c890 wood5*.4 @9 sings pack1-1 rare | He bends it over his knee, and one weeps. He has not got a knee.
Plumber | 2.6-3.8 Copper hammer=a dorsal=c tail=a band*.4 m=4a9a80 @9 nosy pack1-2 | He hit the pipe. He put his ear to it, and he shook his head. He is coming back with the other fellow.`),
  squid: L(`
Ink, Permanent | 1.4-2.4 Navy fin=a clear.5 *marks8*.6 rough.05 m=8090ff @9 pack2-4 | I shook it. It wrote.
Bath Hat | 1.2-1.8 Flamingo hood=a m=ffffff spot8*.8 fin=b @9 pack2-5 common | Rubber, with daisies. It has got somebody by the hair, and it is keeping it lovely and dry.
Party Squeaker | 1-1.6 Lemon m=e04040 barber6*1 fin=a @24,9 bold pack2-4 | It comes out, eleven inches, says PARP, and it goes in.`),
  octo: L(`
Bath Time | 1.8-2.8 Rhubarb skirt=a m=ffe8e8 wrinkle10*.6 ear=a @9 nosy pack1-1 | One hand each for the soap, the flannel, the back brush, the towel and the duck. That is five. The other three had me.
Tap Dancer | 1.4-2.2 Magpie dice5*.8 skirt=b rough.08 @9 bold rare | On the taps. It has got eight of them on the hot, and none of them is keeping still.
Pond Accountant | 1.2-1.8 Tweed skirt=a horn=a tartan5*.6 @24 thief pack1-1 | It has got a bottle, a boot, two bicycles and the vicar's teeth, and it is depreciating them.
Lodger in the Overflow | 2.4-3.6 Slate m=c08070 hook=a skirt=b marble4*.6 g1.1 @9 trap rare | It was a very small hole. It was only one arm. It would not hurt, I thought, to shake it.`),
  cuttle: L(`
Changing Room | 1.4-2.2 Peach film1 moire6*1 fin=a m=40a0a0 @9 pack1-3 | It came out as a rock. It went in, and it came out as a different rock. What did I think?
Bath Bomb | 1-1.6 Lilac *veins*.6 fin=b bead14*.6 m=ffd0f0 papilla=a @9 bold pack2-4 | It fizzed. We could not see each other for three quarters of an hour, and we smelt wonderful.
Pond Zebra | .9-1.4 Magpie barber7*1 fin=a horn=a @24 pack2-4 | It is a stripe, and then it is a lot of little dots, and then it is behind one.`),
  naut: L(`
Tap, Spiral | 1.2-2 Brass shell=a arm=a rough.05 m=c02020 ring8*.5 @9 pack2-4 common | HOT. It was twenty years before anyone went down to see what was turning it.
Barometer Shell | 1.4-2.2 Marrow shell=b m=f0e8d0 streak6*.7 arm=a @9 pack1-3 | It goes up when it is going to be fine. It has gone up, and it has got a view of the whole Bath, and it is not coming down for our sake.
Pond Bugle | 1-1.6 Honey shell=c sail=a m=6a3a10 @24 sings pack1-3 | Lights out, it plays. One of the lights was me.
Ghost Ammonite | 1.8-2.8 Pearl shell=d clear.7 film1 *rings8*.4 arm=a @9 rare | It has been dead for ninety million years. It says that one gets a great deal of reading done.`),
  pod: L(`
Rowing Eight | 1.2-2 Sky m=ffffff barber4*.7 oar=a @9 parade pack3-5 | In. Out. In. The little one at the back has got a megaphone.
Skiff | .9-1.4 Marmalade oar=b wood5*.6 rough.08 @24 pack3-6 common | It goes round the pond by itself. There is a straw hat on the seat, and the hat has got its feet up.`),
  maw: L(`
Bath Out | 4-6 Slate arm=a gill=a m=c8d8e0 clear.3 fade*.5 @9 swallow rare giant | The water went round, slowly, to the left. I had thought that it was the plug. I looked down the plug, and it had a tongue.
Hot and Cold | 3-4.4 Brick m=3a6ab0 saddle*1.2 arm=b flap=a @9 swallow rare | It is red on one side, and on the other side it is blue, and right in the middle it is just about blood heat.`),
  bell: L(`
Shower Cap | 1.2-2 Mint bell=a mouth=a clear.8 film.7 spot9*.7 m=ffffff @9 pack4-9 common | They have come up off the bottom, a whole boarding-house of them, and are waiting for the hot water.
Bath Oil Pearl | .9-1.4 Peach bell=b mouth=b clear.85 film1 *belly*.5 l=ffd8c0 @9 shoal8-14 common | One breaks in one's hand, and there one is, smelling of somebody else's aunt.
Lamp Glass | 1.4-2.4 Honey bell=c mouth=a clear.8 *hem*1 l=ffc870 thread=a @9 pack3-6 | Somebody has been down here, and has lit them, and has trimmed them all to the same height.
Pond Ghost | .8-1.4 Pearl bell=a mouth=b clear.95 glass2 film.6 @24 pack4-8 common | There is nothing there. There are eleven of it.
Weeping Chandelier | 2.4-3.8 Frost bell=b mouth=a thread=a bead=a crown=a *tips12*.8 l=c8e8ff clear.8 film1 @9 rare | It came up under the boat. Every light in it was a drop, and the whole of it chimed when it touched us, and we did not say anything until it had gone by.`),
  cube: L(`
Ice, Two Lumps | .8-1.3 Frost bell=a cord=a clear.95 glass2 film.6 @9 pack4-8 | It is not ice. It tingles.
Empty Tank | 1.4-2.2 Seaglass bell=b cord=b clear.95 glass2 film.4 crown=a @9 follow pack2-4 | It is a tank with nothing in it. It has got beside me, on the slow side, with the lid off.`),
  comb: L(`
Bath Bubble | .8-1.4 Opal bell=a clear.95 glass2 film1 *lines8*.6 @9 shoal8-14 common | Every colour there is runs down it, and it goes and thinks about it, and they run down it again.
Hair Slide | 1-1.6 Pearl bell=b clear.9 film1 *lines8*.8 l=ff90e0 ear=a @9 pack4-8 | It keeps the fringe out of the sea's eyes.
Pond Lantern | .7-1.1 Mint bell=c clear.9 *lines8*1 l=a0ffc0 @24 shoal8-14 common | On the longest night they all go to one end, and nobody has found out who tells them which.`),
  chain: L(`
String of Suds | 3-5 Milk float=a unit=b clear.9 film1 @9 pack1-3 common | It has got a bubble for each of us. I was one from the end. I counted again, later on.
Daisy Chain, Drowned | 1.8-2.8 Lemon float=b unit=a m=ffffff clear.5 *row10*.4 @24 pack1-2 | She made it on the bank, and it slipped off her wrist, and it has gone on being made.
Paging Mr. Wren | 5-8 Bluebell float=a swim=a unit=a clear.8 *lines16*1.1 l=90c0ff @9 rare giant high | Letters of blue light, one after another, all along the ceiling of the water. I spelt it out. It wanted to know whether I was in.`),
  fire: L(`
Bath Beads | 1.2-2 Rose clear.8 film.8 *rings9*.7 l=ffb0d0 frill=a @9 pack2-4 | A very long glove, to hold one's hand in. It is lit up to the elbow.`),
  angel: L(`
Clean Behind the Ears | .8-1.2 Pearl wing=a clear.9 glass1 *belly*.8 l=ffb0a0 @9 shoal8-14 common | They sing. It is only the water. It is only the water getting out of one's ears.
Pond Fairy, Accredited | .6-1 Mint wing=b clear.85 *belly*1 l=b0ffc0 hook=a @24 shoal6-12 | It has got its certificate. The other ones have not.`),
};
