import type { Sheet } from '../census';
const L = (s: string) => s.trim().split('\n');
export const HOUSE: Sheet = {
  tubes: L(`
Chimney Row | 1.8-3 Terracotta m=eee plume=a plume1.2 @1,3,19 pack2-5 common | One of them is always in when you look, and out when you do not.
Organist | 2.6-4 Tobacco m=38b pipe=b plume=c ring10*.4 @2,8 sings | Voluntary in G.
Umbrella Rack | 1.6-2.6 Navy m=fff barber9*.8 plume=a plume1.3 @18,0 | All open. It must be raining somewhere.
Shaving Brushes | 1.2-2 Tobacco m=fff plume=c plume.9 @0,1,20 pack3-6 | Badger.
Paint Pots | 1.4-2.4 Linen m=e33 n=26c patch4*1 plume=b @18,21 pack2-5 | Somebody has not put the lids back.
Drains of Paris | 2.4-4 Verdigris ring8*.7 silt.4 weed=a @13,12 | A small light in one of them, going away.
Fag Ends | 1-1.6 Milk m=c84 *tips9*1.3 l=f73 plume=c @3,19,20 pack3-7 | Still lit.
Choir Practice | 1.8-2.8 Wine m=fff plume=a *tips9*.6 l=fe9 @8,2,10 pack3-5 | Thursdays.
Candy Counter | 1.2-2 Flamingo m=fff barber10*1 film.5 plume=b @18,4 pack3-6 | Quarter of those. And those.
Boiler Pipes | 2.6-4 Rust plate9*1 pipe=b *veins*.8 @3,13 | Lagged. Bangs when the giant runs a bath.
Pencil Case | 1.2-1.8 Lemon m=e8a pipe=a plume=c plume.8 @9,21 pack2-4 | Sharpened at both ends.
Blow Pipes | 1.4-2.2 Moss pipe1x1.4x1 plume=c plume.8 @17,18 bites pack2-4 | Fft.
Snorkels | 1-1.6 Kingfisher m=f93 band6*.8 @0,17 pack4-8 | There is a whole party down there under the sand.
Ear Trumpets | 1.8-3 Brass glaze*.3 plume=b plume1.4 @8,9 | Eh? What? Speak up.
Glass Reeds | 2-3.2 Seaglass glass2 clear.9 silk20 *tips9*.7 plume=a @22,5,7 pack2-5 | When the current is right you can hear the note, and it goes straight into your fillings.
Black Smokers' Club | 2.4-3.6 Coal m=c22 *tips9*1 plume=c weed=a @3,16 | Members only. One coughs.
Letterboxes | 1.6-2.4 Poppy m=111 fade*.4 plume=b @1,2,12 | Flap. Flap. Something pale takes the letter.
Rifle Range | 1.8-2.6 Anthracite pipe=b *tips9*.9 g.8 @20,12 guard | They all turn.
Birthday | 1.4-2.2 Trifle m=26c barber8*.8 *tips9*1.4 l=fd8 @18,4,23 rare | Nine candles. It has been nine for a very long time.
Last Post | 2.4-3.6 Hymnal m=fd6 pipe=b plume=a plume1.3 glaze*.3 @7,8,10 | Blown at sunset. They wait for somebody to tell them.
Throats | 3-5 Rose wrinkle20*.9 clear.7 plume=c plume.7 *veins*.6 @11,23,16 trap | All open. All swallowing. Nothing coming.
Allotment Society | 1.4-2.2 Leaf m=f93 weed=a plume=a silt.3 @18,17,6 pack2-4 | Every plot the same size and not one of them speaks to the next.`),
  anem: L(`
Lady's Fingers | 1.4-2.4 Rose m=f9a streak20*.6 frill=a @18,0 pack3-6 common | Take off your gloves, dear.
Onion Bed | 1.4-2.2 Olive m=bd8 n=f6b finger=b lamp=a *tips9*1 @17,18 | Something red under it is knocking.
The Trap | 2.4-4 Tobacco m=e44 finger=d finger1.2 *hem*.4 @13,20 trap | You need not have tried the handle.
Pompon | .9-1.5 Lemon finger=c m=fff @0,18 pack5-9 | Rah.
Wig Stand | 1.6-2.4 Lace finger=a finger1.4 wrinkle30*.4 @21,9 | Powdered.
Carpet Beater's Lung | 2-3 Tweed finger=c silt.4 g1.2 @23,9,13 | In. Out. Dust.
Sunflower Seedy | 1.8-2.8 Gorse m=421 finger=b finger1.2 eyes3*.9 @18,17 rare | Turns to face the lamp. All day. All of it, the face too.
Jester's Cap | 1.4-2.2 Poppy m=2a5 n=fd4 patch4*1 finger=b lamp=a @21,18 | Bells on the ends.
Medusa's Mother | 2.6-4 Moss finger=a finger1.7 ring24*.4 *tips9*.6 @13,8,5 bites | Has trouble with her hair too.
Cold Cream | 1.4-2.2 Milk clear.9 finger=c film.4 @22,7 pack2-5 | Leave on overnight.
Butcher's Window | 1.8-2.6 Jam m=fdc marble3*.8 finger=b rough.06 @20 pack2-4 | Tripe, he says. Fresh, he says.
Sleeping Beauty | 1.8-2.8 Trifle frill=a frill1.4 finger=a film.5 *hem*.6 @4,23 rare | Wait a hundred years, or cough.
Baby Grand Piano Accordion | 2-3 Magpie line12*.9 finger=c @2,21 sings | Squeezed.
Hot Potato | 1.2-1.8 Cinder *veins*1 finger=c finger.8 wart20*.7 @3,19 pack2-5 | Pass it on.
Sugar Daddy | 2-3 Peach film.5 clear.8 finger=a g1.3 @18,20 | Buys you things. Then where are your things?
Spaghetti Wednesday | 1.6-2.4 Custard m=c21 finger=a finger1.8 @9,1,12 | With the red sauce. We do not know whose.
Lion's Mouth | 2.4-3.6 Biscuit finger=d m=c23 frill=a frill1.3 @12,1,17 trap | The tamer's hat is still here.
Night Light | 1.4-2 Night finger=b *belly*1.1 lamp=a l=9cf @5,15,13 pack2-4 | So that it is not quite dark, and one can see that there is something on the chair.
Champagne | 1-1.6 Pearl finger=c *tips14*.9 l=fe9 film.7 clear.9 @4,22 pack4-7 | Up one's nose.
Judas | 2-3.2 Iris m=f6d film.8 finger=a *tips9*1 l=f9f @18,14,4 trap bites | Greets you with a kiss. There were supposed to be thirty; we counted thirty.
Handshake | 1.6-2.4 Clay finger=b finger1.3 wrinkle26*.7 @1,9,23 follow | Firm. Goes on slightly too long.
Fly Agaric's Cousin | 1.6-2.6 Poppy m=fff spot10*1 finger=c lamp=a @17,13 | Do not eat it, do not look at it, do not agree to anything.
Ash Tray | 1.6-2.2 Ash finger=c silt.6 *tips9*.5 l=f62 @3,20 pack2-4 | Somebody was here until just now.
The Well-Wisher | 3-5 Damson finger=a finger1.6 *rings6*.8 wrinkle18*.9 @11,16,10 trap rare | All the best, it says, from all sides, closing.`).map(l => l.replace('Baby Grand Piano Accordion', 'Squeezebox')),
  pen: L(`
Quill | 1.8-3 Marmalade m=fff top=a *tips*.8 @0,18 pack3-7 common | Dipped.
Kettledrums | 2-3 Arctic leaf=d glass2 clear.9 film.5 @22,7,2 | Rolled, very softly, as something is brought in.
Potted Palm | 2-3.2 Leaf leaf=a leaf1.3 silt.2 @17,18 | Behind which one listens.
Lamp Standard | 3-4.6 Soot top=a top1.4 *tips*1.4 leaf=c @13,5,12 | Two hundred metres apart and one of them flickers.
Ostrich Feathers | 1.8-2.8 Dove leaf=b leaf1.3 film.3 @21,4 pack4-8 | The big number, act two.
Fishbone | 1.6-2.4 Bone leaf=c ring14*.5 @20,8 pack3-6 | That is why one looks before swallowing.
Harp Strings | 2.6-4 Brass leaf=b silk30 glass1 film.6 @2,8,4 sings | Angels, sitting this one out.
Asparagus Tips | 1-1.6 Marrow leaf=a leaf.7 @18,17 shoal10-14 | With butter.
Coat Stand | 2.4-3.6 Tobacco leaf=c wood4*.7 @9,13,23 pack2-3 | At three in the morning, not a coat stand.
Bulrush Hour | 1.8-2.8 Gravy top=a leaf=a @17,6 pack5-9 | Everybody leaning the same way.
Signal Box | 2.4-3.6 Slate m=c22 top=a *marks6*1.2 l=f43 leaf=d run1,8,1 @5,15,10 | Red over red.
Pampas | 2.4-4 Custard leaf=b leaf1.5 rough.8 @1,12,6 pack3-6 | In a front garden. It means something, we are told.
Fork and Spoon | 1.4-2.2 Pewter glaze*.2 rough.05 leaf=c top=a @18,9 pairs | You have been laid for.
Radio Mast | 4-6 Anthracite ring8*.7 *row12*1 l=f33 leaf=c leaf.8 top=a @12,14,5 sings rare | It is transmitting. It is transmitting this.
Fern Mrs. Oakes | 1.6-2.4 Nettle leaf=b silt.2 @4,17,18 pack3-6 | Waters herself.
Shepherd's Purse | 1.2-1.8 Sage leaf=d @6,1 shoal10-16 | Nine shillings and a whistle.
Glow Stick | 1.4-2 Absinthe *veins*1.4 l=cf6 glass2 clear.9 leaf=a @16,15,21 pack3-6 | Snap to begin. We did not snap it.
Weeping Mr. Willow | 3-4.6 Moss leaf=a leaf1.6 *tips*.5 @17,7 asleep | We never got out of him what it was.
Rib Cage | 2.6-4 Bone leaf=c leaf1.4 wrinkle22*.7 *veins*.6 @8,11,16 | Empty. It is the emptiness that beats.
Finger in the Air | 5-8 Rose leaf=d wrinkle18*.8 *rings7*.7 @11,23 rare trap | Testing which way the wind blows, at two thousand metres, where there is no wind.`),
  sponge: L(`
Glass Tower | 2-3.2 Milk lodger=a film.4 form=a glass1 clear.8 @22,5,7 | Two of them moved in when they were small. Now they do not fit through the windows, and they are happy, on the whole.
Candelabrum | 1.8-3 Marmalade form=c wart30*.5 *tips9*.6 l=fd8 @8,19 | Seven branches and one guest.
Old Glove | 1.4-2.2 Clay form=e wart26*.5 @1,9,13 | Lost by somebody eleven metres tall. We leave it on the wall where he will see it.
Brain in a Basin | 1.4-2.4 Rose form=d maze5*.7 rough.3 @8,16,9 | Thinks of a number. It is our number.
Finger Bowl | 1.4-2.2 Seaglass form=b film.4 clear.7 @18,22,4 pack2-5 | Do not drink it. Somebody always does.
Church Candles | 2-3.4 Candle form=c form1x1.3x1 *tips9*1.1 l=fe9 @8,10,19 | One for each of ours. We have not lit them. They were lit.
Tea Set Broken | 1.2-2 Dairy form=b china5*.9 spine=a @9,18 pack2-4 | The dog. It was the dog. There is no dog.
Marble Lady's Hand | 2.4-3.6 Milk form=e marble3*.4 rough.2 @9,10,21 rare | Venus de Milo's, we think. We have written to the Louvre.
Crumpet | 1-1.6 Honey form=d wart14*1 @3,0,18 pack3-6 common | Holes, for the butter to go through.
Chimney Stack Terrace | 2-3 Brick form=c plate12*.9 *tips9*.5 @1,3,20 pack2-4 | Number eleven has let itself go.
Doll's House | 1.8-2.6 Trifle form=a *windows9*1.2 l=fd8 @4,21,9 rare | All its lights on. Someone goes from room to room, putting them out.
Loofah | 1.4-2.2 Biscuit form=a net8*.8 rough.8 @0,17,7 pack2-4 | For the parts one cannot reach. Somebody has been reaching them.
Goblet | 1.6-2.6 Wine form=b glaze*.3 rough.06 @8,21 | Of the better sort. Of blood, probably.
Begging Hand | 1.8-2.8 Peat form=e wrinkle20*.8 silt.4 @13,12,10 | Put something in it. Put something in it, and see what it buys.
Reef Knot | 1.4-2.2 Coral form=d m=fff spot9*.6 @18,0 pack2-5 | Right over left, left over right.
Petrified Choir | 2.4-3.6 Rubble form=c wart18*.9 spine=a @2,8,5 | On the vowel.
Bird Cage | 1.8-2.6 Brass form=a glaze*.3 lodger=a *belly*.4 @4,13 | Something in there that says your name in your wife's voice.
Honeycomb | 1.4-2.4 Honey form=d net9*1 *marks12*.5 @17,18,21 pack2-4 | Every room let.
Ashes in Urn | 1.6-2.4 Tar form=b silt.5 *veins*.4 @8,7,20 | Uncle. He moves about a bit.
Snow House | 1.6-2.4 Arctic form=a spine=a glass1 clear.8 *belly*.5 @22 pack2-4 | Warm inside, one is told. One is told by something inside.
Lung Capacity | 2.4-3.6 Salmon form=b form1.2 clear.8 *veins*.7 @11,16,23 | It breathed once while we were watching. We are still watching.
Hand of Glory | 3-4.6 Moth form=e *tips9*1.5 l=fd8 wrinkle16*.9 @23,13,11 rare | While the fingers burn, no one in the house will wake.`),
  stool: L(`
Milking Stool | 1-1.6 Biscuit m=dc9 wood3*.8 @1,6,17 pack2-4 common | Three legs, no cow. It has asked us about the cow.
Pudding Stool | 1-1.6 Flamingo m=c24 ring12*.5 seat=c leg=c skirt=a clear.4 @18,4 | Wobbles for the look of it.
Piano Stool | 1.4-2.2 Ebony glaze*.2 rough.05 seat=b @2,21 follow | Goes up when you turn it. Goes up when you do not.
Bar Stool Barry | 1.6-2.4 Pewter leg=b leg1x1x1.5 seat=a seat1.1 @21,3 follow | He has been here since lunch. He will tell you about her.
Dunce's Perch | 1-1.4 Tweed crack=a silt.3 @9,2 shy | Faces the wall by habit.
Trivet | .8-1.2 Anthracite seat=d *belly*1 l=f73 leg.9 @3,19 pack3-6 | It has had a hot pan on it so long that it thinks it is one.
Mushroom Mrs. Dibble | 1.2-2 Poppy m=fff spot8*1 seat=c lamp=a @17,13,18 pack2-5 | Come and sit. The fairies did.
Footstool | .9-1.4 Wine m=fc6 rosette4*.9 skirt=a knit24*.5 @23,9,8 follow | Trots up as soon as you stop, and gets under your feet.
Cake Stand | 1.4-2 Dairy m=36a china5*1 seat=b glaze*.2 rough.05 leg=b @18,4 | Empty, brave.
Tripod Correspondent | 1.6-2.4 Soot seat=d *marks3*1.2 leg=b leg1x1x1.4 @12,15,10 nosy | Gets its picture of you. Would you mind doing it again, but frightened?
Occasional Table | 1.4-2.2 Mulberry wood3*.9 seat=a seat1.2 @9,1 shy | The rest of the time it is a crab.
Sherpa | 1.6-2.4 Tweed knit18*.9 seat=c seat1.3 leg=c @10,12 parade pack3-5 | Carry all of it, up all of it, and then stand to one side for the photograph.
Pouffe | 1.2-1.8 Marmalade m=246 patch6*.9 quilt8*.8 leg=c leg.8 @18,23 | Never moved, until we did.
Plant Stand | 1.4-2.2 Bottle leaf1 skirt=a lamp=a @17,4 pack2-3 | Its plant died, and it has been going about with the pot.
Thin Ice | 1.4-2 Arctic glass2 clear.9 silk10 seat=d film.5 @22,7 pack2-4 | Do not put your weight on it.
Sandwich Board | 1.4-2 Lemon m=111 news3*1 seat=b @1,21,2 follow | THE END IS. He walks in front so that you cannot read the last word.
Guillotine Tea Table | 1.8-2.6 Bone m=a12 seat=a crack=a leg=b *hem*.4 @20,8 hunt | One lump, or.
Ringside Seat | 1.6-2.6 Blood seat=b leg=a skirt=a @18,12 pack3-5 bold | Whenever something is about to eat something, there they are in a row.
Low Stool | .8-1.2 Clay seat=c leg=c leg.7 @0,1 shoal10-14 | Creepie, they call it in the north, and it does.
The Third Leg | 3-4.6 Tar leg=b leg1x1x1.6 crack=a *veins*.7 seat1.2 @11,23,16 hunt rare | You hear two footsteps, and you relax.`).map(l => l.replace(' leaf1 ', ' ')),
  kettle: L(`
Boiling Point | 1.4-2.2 Poppy m=fd9 stud=a clear.4 rough.12 glaze*.3 @3,18,0 common | 100 degrees, or a cross word.
Willow Pattern | 1.4-2 Dairy m=24a china5*1 body=c spout=a glaze*.2 rough.08 @18,9 | Two birds, a bridge, and a murder, if you know how to read it.
Rose Waterer | 1.6-2.4 Leaf m=fdf spot14*.6 body=b spout=b handle=b -lid frill=a @18,17 | Walks the rows at evening.
Whistling Dick | 1.2-1.8 Pewter glaze*.2 rough.05 spout=a @1,20 bold | Do not ask him to.
Coal Miner's Billy | 1-1.6 Rust m=222 patch4*.7 stud=a silt.3 @3,20,13 pack2-4 | Cold tea. Has seen things fall in.
Samovar | 3-4.6 Brass m=c22 lace5*.6 body=b lamp=a glaze*.3 rough.1 *belly*.9 l=fb6 @10,6,21 rare | Seven glasses, and then we talk about the soul.
Chocolate Pot | 1.4-2 Gravy m=fd9 body=b spout=a glaze*.2 rough.06 film.3 @4,21 pairs | Before getting up.
Watering Can Ann | 1.8-2.8 Verdigris spout=b spout1.3 body=a -lid @17,6 parade pack3-5 | Things grow where she has been. She has been on the hull.
Steam Pinnace | 2.4-3.6 Navy m=fff band4*.8 *windows6*1 tail1.4 @14,15 bold | Goes alongside. Pipes you.
Moka | 1-1.5 Anthracite plate6*1.2 body=c handle=a *veins*.6 @3,19 pack2-4 | Bitter, small, awake.
Gravy Boat | 1.4-2.2 Milk m=c84 fade*.5 -lid spout1.2 body=a @18,8,0 | Sails on Sundays.
Inhaler | 1.4-2 Mint spout=a *hem*.5 clear.6 @7,22 follow | Breathe in. Hold it. Go on holding it.
Old Black Kettle | 2-3 Tar wart16*.9 handle=b body=a *belly*.6 l=f62 @3,13,20 guard | Knows what he was called and who by.
Genie's Lamp | 1.6-2.4 Honey glaze*.2 rough.04 spout1.4 lid1 handle=a film.5 *tips*1 l=9df @5,9,13 rare | Three. You have used one asking.
Coffee Morning | .9-1.4 Trifle m=c33 spot9*.8 glaze*.3 @18,0 shoal10-16 | Have you heard about Mrs. Potts?
Bedpan | 1.4-2 Milk body=a body1.2x.7x1.2 -lid glaze*.3 rough.05 @23,7 shy | We are not going to go into it.
Diver's Helmet | 2-3 Copper m=2a8 stud=a eye2 lamp=a plate10*.8 @5,1,8 follow | Somebody's. He is not in it. We looked very carefully.
Loving Cup | 1.4-2 Pewter handle=b spout=a lace5*.6 glaze*.2 @2,8,21 pairs | One handle each.
Fire Bucket | 1.6-2.2 Poppy m=fff news3*.4 -lid spout.6 @19,20,2 pack2-4 | FIRE it says, and puts itself out.
Medicine Kettle | 1.6-2.4 Bottle glass1 clear.8 rough.05 *marks6*.7 l=bf6 @13,16 | Shake well. One of you.
Tap | 1.2-1.8 Pewter glaze*.2 rough.04 body.8 spout=a @7,22,1 sings pack2-3 | Drip.
Puffing Billy | 3-4.4 Moss m=fd6 band4*.6 stud=a stud1.4 *belly*1 l=f93 spout1.3 @12,6,3 bluff | Would have broken the record if there had been a record.
Dead Man's Flask | 1.2-1.8 Pewter plate10*.5 spout=b body=c silt.3 @8,10,20 thief | A nip against the cold. The cold took it.
Poison | 1.4-2 Cobalt glass2 clear.9 rough.04 film.4 *lines6*.6 body=b @13,20 bites | Blue ribbed glass, so that one can tell in the dark.
Christening Mug | .7-1.1 Pearl glaze*.2 rough.04 @18,22 shoal12-24 | It will want that polished.
The Copper | 6-9 Copper plate10*.9 stud=a wart16*.4 frill=a *belly*1.2 l=f82 lid1 body=b @3,11,23 guard rare | Monday. Everything goes in. She stirs it with a pole.`).map(l => l.replace(' lid1 ', ' ').replace(' eye2 ', ' ')),
  brolly: L(`
Garden Party | 2-3.2 Poppy m=fff barber16*1 frill=a crook=a @0,18 pack2-5 common | It will hold off, says everybody, looking up.
Undertaker's Mute | 2.2-3.4 Tar silk=a crook=b rough.7 @8,10,7 follow pack2-4 | Six of them, walking slowly, on nobody's account.
After the Wind | 2-3 Navy silk=b silk1.1 patch5*.4 @12,1,14 | Inside out and still game.
Paper Parasol | 1.6-2.6 Flamingo m=2a6 n=fd4 rosette5*.9 film.3 clear.7 frill=a @4,18,21 | From a drink the size of a gasworks.
City Gent | 2-3 Soot line9*.3 crook=a g.7 @2,21 parade pack4-7 | 8.17.
Beach Umbrella | 3-4.4 Sky m=fff n=fd4 line8*1 @0,18,17 | Something with a book is lying under it. It has lost its place.
Bat's Aunt | 2.4-3.6 Peat silk=b wrinkle20*.8 crook=b @13,8 shy pack2-4 | Folds, and hangs, and is offended.
Lamp and Shade | 2-3 Candle lamp=a *belly*1.2 frill=a frill1.3 l=fc7 @9,23,13 | On at dusk. Off if you look straight at it.
Doorman | 2.6-4 Leaf m=fd6 band3*.7 crook=a frill=a @21,2 follow | Walks you to your car, over your head, whether or not it rains, whether or not you have a car.
Toadstool Rental | 2-3 Poppy m=fff spot8*1 mouth1.2 @17,13 pack2-4 | Weekly rates.
Jellyfish Impersonator | 1.8-2.8 Seaglass glass2 silk20 clear.9 film.6 @14,22,18 bluff | Nobody is fooled except us, every time.
Storm Petticoat | 2.4-3.6 Storm m=fff silk=b *hem*.6 film.4 frill=a frill1.5 @15,5,14 | Lightning, a flash of lace, and she is gone.
Assassin | 1.8-2.6 Anthracite glaze*.3 rough.1 crook=b mouth1.3 @21,16 hunt | It was the tip of it. It took four days.
Chinese Whisper | 1.4-2.2 Marmalade lace5*.8 news3*.4 @4,9 shoal10-14 | Send three and fourpence.
Drip Tray | 1.6-2.4 Verdigris *tips8*.9 l=8fe crook=a @13,5,10 | It rains, a little, but only under it.
Mary's | 2-3 Tweed crook=a crook1.3 knit24*.3 @14,2 rare nosy | The handle talks. She said we were not to let it.
Marquee | 7-11 Milk m=c33 barber12*.6 frill=a mouth1.2 lamp=a *hem*.6 @14,18,15 rare | Speeches.
Ribs | 2.2-3.4 Bone silk=b silk.9 wrinkle22*.7 crook=b *veins*.5 @8,20,16 | Where the cloth has gone you can see how it was done.
Wet Dog | 2-3 Gravy rough.9 silk=b silt.2 @1,12,13 follow | Shakes itself. On you. Every time.
Eclipse | 6-10 Tar *hem*1.8 l=ffd crook=b rough.8 film.3 @11,16,15 rare | It opens above you and the last of the light goes out round the rim.`),
  bellows: L(`
Fireside | 1.8-2.8 Tobacco m=fc6 board=a stud=a wood4*.8 @3,9,13 | In. Out. Something glows somewhere.
Squeeze Box | 1.4-2.2 Poppy m=fff key=a lace5*.6 @21,18 sings nosy | Knows the one you hate.
Iron Bishop | 2.6-4 Anthracite m=fc6 board=b plate12*.7 stud=a @8,2 guard | Takes a deep breath. Does not use it.
Old Smoker | 1.6-2.4 Moth wrinkle18*1.1 *veins*.5 nose=b @20,3 | A wheeze at the bottom of it, like a letter going under a door.
Bagman | 2-3 Tweed gingham5*.6 board=b @1,12 pack2-3 | Commercial traveller. Brushes, mostly.
Concertina Fish | 1-1.6 Lilac m=fd9 key=a film.5 clear.7 @4,18 pack3-6 sings | Hornpipes.
Lung | 2-3.2 Rose clear.8 *veins*.7 wrinkle22*.8 board=a @16,7,11 | It is only one of a pair. It is quite calm.
Doctor's Bag | 1.6-2.4 Ebony glaze*.3 rough.15 stud=a nose=b @9,13 follow | Snaps shut. Say ah.
Hoover | 2.4-3.6 Mint m=c22 *marks2*1 pec1.2 nose=a nose1.4 @23,9 hunt | Gets into the corners.
Billows and | 1.8-2.6 Sky m=fff marble3*.8 board=b @14,17 pack2-4 | It was named by somebody who was interrupted.
Vestry Organ | 3-4.4 Tobacco lamp=a key=a key1.2 *lines7*.7 l=fe8 @8,10 sings rare | Pumped by a boy. We have not found the boy.
Smithy | 2.4-3.6 Coal *belly*1.2 l=f72 nose=b stud=a plate14*.8 @3,19 bold | Blows on you to see if you will light.
Hot Air Mr. Speaker | 1.8-2.8 Wine m=fff board=a nose=b nose1.3 @2,21 bluff | Order. Order.
Sigh | 1.2-2 Dove clear.6 film.4 @22,4,7 shoal10-16 | Ah well, it says. Ah well. Ah well.`),
  book: L(`
Ledger | 1.6-2.4 Bottle m=c22 line14*.5 corner=a @9,2 follow | We are in it.
Family Bible | 2.4-3.6 Tar m=fc6 clasp=a corner=a rosette3*.6 @8,13 guard | Births at the front.
Yellowback | 1.2-1.8 Lemon m=c22 news3*.8 page=b @1,21 shoal10-18 common | Read on trains, left on trains.
Atlas | 3-4.4 Cobalt m=2a5 n=fd9 maze4*.9 page=a tail=a @14,15 rare | Opens at a coast we do not have.
Hymn Book | 1.2-1.8 Hymnal line3*.5 clasp=a @8,2 parade pack5-8 sings | Please turn to three hundred and eleven.
Penny Dreadful | 1.4-2 Blood m=111 eyes3*.7 quill=a @20,16 hunt | To be continued.
Score | 1.8-2.6 Milk m=111 line12*.8 page=b page1.2 @4,21,2 sings | Presto, it says, over a rest.
Pressed Between | 1.4-2.2 Heather lace5*.6 page=a film.4 @18,4 shy | A violet, a lock of hair, a very flat gentleman.
Cookery | 1.6-2.4 Marmalade m=842 patch4*.8 lamp=a @3,18 nosy | First, catch your submarine.
Forbidden | 2-3.2 Coal clasp=a clasp1.4 *veins*1 l=f42 page=b @13,11,16 bites | Somebody has been reading it with a wet finger.
Comic | 1-1.5 Poppy m=fe4 n=26c spot9*1 @0,18 shoal12-24 | Biff.
Sketchbook | 1.6-2.4 Linen m=333 streak7*.4 quill=a page=a @17,18,12 nosy | It has drawn you. It has been kind.
Library Fine | 1.4-2 Slate m=c22 stitch4*.6 corner=a @9,10 follow pack3-5 | You borrowed it in 1974.
Diary | .9-1.4 Rose clasp=a lace6*.5 @23,4 shy pack2-3 | Dear Diary, it writes. Something is reading me.
Phrase Book | 1.2-1.8 Sage m=fff news3*.7 @14,0,12 pairs | My submarine has been struck by an umbrella.
Telephone Directory | 2.4-3.6 Dove news3*1 page=b page1.4 g1.3 @1,20 bluff | Everyone is in it. Tears itself in half to show off.
Visitors' Book | 1.8-2.6 Wine m=fc6 page=a quill=a lamp=a @10,8 follow | You are asked to sign on the way in. There are a great many names and only one column.
Pop-Up | 1.6-2.4 Kingfisher m=fd4 patch4*.9 page=b page1.6 @21,18 bluff | Castle, castle, castle, TEETH.
Lost Chapter | 1.4-2.2 Moth silt.4 wrinkle16*.8 cover.9 page=b @9,13,12 | It explains everything. It is always just going round the corner.
Naval Almanac | 1.6-2.4 Navy m=fff line9*.7 *stars10*.7 clasp=a @15,14 | High water, all this century, to the minute, and every one of them right except tomorrow.
Butterfly Book | 1.8-2.8 Opal m=e4a n=3ad eyes5*1 cover1.3 film.9 tail=b @4,18 rare | It has the butterflies. It has gone over to them.
Volume Eleven | 6-10 Tobacco m=fc6 plate8*.5 corner=a clasp=a lamp=a page=b *rings3*.8 @11,23,10 guard rare | There are ten others. Do not run the water while it is thinking.`),
};
