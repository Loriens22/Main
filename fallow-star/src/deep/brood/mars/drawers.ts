import type { Sheet } from '../census';
const L = (s: string) => s.trim().split('\n');
/** From the Census of the House, kept by E. Wren. Drawers and Fiddles: what has a lid, and what has knees */
export const DRAWERS: Sheet = {
  beetle: L(`
Chest of Drawers | 2.2-3.4 Tobacco wood6*1 grain30*.7 case=a knob=a jaw=a @1,14,16 | Six drawers. I opened the top one. There were six smaller drawers.
Hearse | 3-4.6 Ink m=d8c070 fade*.5 case=b lamp=a horn=a rough.05 @8,1,18 parade pack3-6 | They go by at walking pace. One takes one's hat off. One does not ask who.
Bank Manager | 1.8-2.8 Soot m=eeeeee line18*.8 case=a horn=b horn.7 @15,2,12 bluff | Regrets that he is unable to.
Lady with a Mint | 1.2-1.9 Mint m=ffffff barber9*.9 case=c glaze*.3 rough.05 @4,21,22 pack2-5 | Rustles through the slow movement.
Stag at Bay | 2.6-4.4 Copper m=2a1208 horn=a horn1.7 case=a wrinkle24*.6 @7,1,12 guard | He is over the fireplace in every house I have ever been in. He was not over ours. He was in the hall, coming the other way.
Half a Crown | 1-1.6 Pewter m=f0f0e8 case=c case1.1 bead16*.9 rough.10 film.3 @19,13,23 pack3-7 common | Rolls when it is frightened. I have spent one by mistake.
Polished Elbow | 1.5-2.3 Marrow m=fff0d0 saddle*.6 case=a rough.03 film.5 @1,7,21 | Somebody has leant on it for a hundred years.
The Undertaker's Boy | 1.4-2.1 Coal m=9aa0b0 case=b tuft=a feel=b @8,13,18 follow | He walks behind and measures.
Tea Caddy | 1.6-2.4 Lacquer m=e8c050 china5*.9 case=c knob=a @4,1,2 | Locked. It rattles. It used to be fuller.
Snuffbox | .9-1.5 Verdigris m=e8d8a0 damask8*.9 case=c knob=a glaze*.3 @15,2,14 pack2-5 | Lift the lid, and he sneezes, and you are over there.
Blackout | 2.4-3.6 Anthracite m=1a1a22 case=b rough.9 spine=a @3,13,10 hunt | It puts lamps out. Not by blowing.
Ladder Stitch | 1.1-1.8 Rose m=ffffff stitch10*1 quilt12*1 case=a @16,14 pack2-6 | Quite well made. One can see where they ran out of thread.
Tin Drum | 1.5-2.2 Poppy m=f8e8b0 chevron9*1 case=c rib14*.7 rough.12 @23,7 sings pack2-4 | Marches in, at five. Nobody in this house has slept past five.
Marble Top | 2-3 Bone m=6a5a4a marble3*1 case=c rough.05 leg=a knob=a @9,4,1 | Cold to the touch, and the milk is always on it.
Church Mouse's Landlord | 1.7-2.6 Gravy m=c8a050 wood8*.7 horn=b spine=a @8,15 | Evictions on a Friday.
Radiogram | 2.2-3.2 Marmalade m=2a1a10 grain26*.8 case=c lamp=a *windows6*1.2 @21,7,1 sings | Third Programme. It warms up for a minute first, and glows, and then there is a string quartet in a beetle.
Night Soil | 1.6-2.4 Peat m=5a7a3a wart18*.9 case=a silt.7 @24,17,13 pack2-5 | It is good for the roses, they say. I have not been told what for the roses is.
Money Spider's Overdraft | .8-1.3 Leaf m=f0e060 case=c film.6 rough.06 @2,15 pack3-8 | Lands on one's sleeve, and one is out of pocket.
Gentleman's Relish | 1-1.6 Rust m=f0d8b0 marble6*.7 case=b @4,18 pack2-6 | Spread very thin. It bites.
Goliath's Brother | 5-7.6 Brick m=f0e0c0 tort5*.9 horn=a horn1.5 jaw=b g1.15 @11,17,24 rare guard giant | He walked over the car. I do not think that he knew there was a car.
Lamplighter's Mate | 1.4-2.2 Soot l=ffb050 case=b lamp=a *tips9*1.4 @1,13,24 pack2-4 | Goes ahead, always at the edge of where one can see. I have followed one home. It was my home.
Harlequin | 1.2-1.9 Magpie m=d84040 dice8*1 case=c rough.05 @7,21,23 pack3-6 | Stands on his hands when looked at. All six.
Mourning Brooch | 1.1-1.7 Night m=c8b070 lace9*.7 case=a film.7 rough.04 *marks5*.5 @8,16,6 | There is a lock of hair in the back.
Percussion Cap | .7-1.1 Brass m=602010 ring8*.6 case=c rough.08 @3,23,19 shoal10-16 | Do not tread on.
Upright | 2.4-3.6 Soot m=f8f0e0 line30*1 case=a rough.03 spine=a @21,1 sings | Eighty-eight ribs. The bottom C sticks.
The Lodger's Trunk | 2.6-3.8 Terracotta m=e0c890 crackle6*.6 knob=a case=b wrinkle16*.8 @14,11,1 | Labels all over it: TARN. NOWHERE. THE SEASIDE. He has not paid since March.
Ink Blot | 1-1.7 Navy m=101020 maze6*.6 case=c clear.4 rough.04 @2,15,13 | What do you see? I said a butterfly. It wrote that down.
Gilt Trip | 1.3-2 Honey m=8a5a20 rosette6*.7 case=a rough.06 film.4 @7,8,21 nosy | I only wanted to say. I would not have said anything. It is quite all right.
Iron Curtain Ring | 1-1.5 Anthracite m=b8a080 ring4*1 case=c horn=a horn.6 @16,21 pack3-7 | Slides along the rail in the night, all of them, from one end to the other.
Clothes Brush | 1.6-2.4 Tobacco m=f0e8d8 case=b tuft=a tuft1.6 fur14*.8 @14,16,1 follow | Comes up behind and does one's shoulders.
Kindling | 1.2-1.9 Ember m=1a0a06 drip5*.9 case=b *veins*.9 l=ff7a28 @20,3,10 pack2-6 | Warm. I keep one in the cab in the winter. I do not keep it near the logbook.
Frozen Assets | 1.3-2.1 Frost m=2a5a8a crackle7*.7 case=a film.6 clear.5 rough.05 @22,0 | They thaw every seven years.
Croquet | 1.8-2.7 Leaf m=f8f0e0 band*.9 case=c rough.05 horn=b @24,5 bold | It comes through one's legs with a click.
Death Watch | 1.5-2.3 Ash m=302018 wood7*.8 case=a jaw=b @8,12,15 rare still | Tick. That is all it does. I counted, once. I stopped counting because it had started to slow down.
Doorstop | 2.8-4 Slate m=8a8a90 case=b wart12*1.1 g1.25 @0,1,3 sulk | I put my foot against it. It put its foot against me.
Bishop's Move | 1.6-2.5 Iris m=f6e6a0 dice7*.9 case=c horn=b rough.05 @8,23,21 | Only diagonally.`).map(l => l.replace('Lacquer', 'Poppy')),
  centi: L(`
Stair Carpet | 6-9 Brick m=e8c868 damask7*1 plate=a leg=a quilt14*.8 @1,14,2 | It goes up. One gets on at the bottom. I should get off at the landing.
The 8.15 | 7-11 Moss m=f8e8a0 band*.7 plate=c lamp=a *windows4*1.4 l=ffe0a0 @13,1,10 parade pack2-3 | It is on time. It has never been on time before, and there are people on it, looking out.
Zip | 3-4.6 Pewter m=e8e8f0 band*.9 plate=b leg=c rough.10 @16,19,14 bold | Undoes whatever it runs up.
Long Division | 3.4-5 Milk m=2a2a3a news4*.8 plate=a leg=b @15,2,6 | Carry the one.
Bootlace | 2-3 Tar m=c8a878 barber9*.6 plate=c leg=c @11,19,1 pack2-5 common | Always the left.
Sleeping Draught | 5-8 Bottle m=d0f0c0 fade*.7 plate=a leg=c film.6 clear.4 *belly*.5 @6,18,19 still | It comes under the door. Then one is tired. Then it comes under the rest of the way.
Mother's Pearls | 2.6-4 Pearl m=ffd8e0 ring9*.6 plate=b film1 rough.05 bead10*.9 @7,16,9 | Every one of them is a leg.
Centipede in Boots | 3.6-5.4 Rust m=14100c spot9*.7 plate=a leg=a leg1.4 @1,11,20 sings | One hears the first boot come off. One lies awake waiting for the other forty-one.
Ticker Tape | 2.4-3.8 Linen m=20242c news3*.9 plate=b leg=c film.3 @15,13,2 pack2-4 | Buy. Sell. Sell. Sell. RUN.
Roman Road | 7-10 Bone m=8a7a60 net9*.6 plate=c wart14*.8 silt.4 g1.2 @3,24,13 asleep | Dead straight. I drove along one for two minutes before it got up.
Cartridge Belt | 3-4.4 Brass m=5a2a10 band*1 plate=a rough.08 leg=b spine=a @10,3,20 guard bites | Forty-two rounds.
Eyelash | 1.4-2.2 Soot m=e8a0c0 plate=c leg=c leg1.5 film.3 @6,9,16 pack3-7 | Make a wish. It would rather one did not blow.
Dragon at the Fete | 5-8 Poppy m=ffe060 tiger8*.9 plate=b comb=a comb1.4 lamp=a *row12*1 @23,24,7 bold | Two men in the front, and nobody at all in the back.
Black Pudding | 3.4-5 Wine m=f0e0d0 freckle14*.8 plate=c leg=b glaze*.3 rough.08 g1.3 @4,20,18 | I had two slices before it turned round.
The Quiet Carriage | 8-12 Night m=5a6a8a fade*.4 plate=a leg=c tail=b rough.05 eyelit.4 @13,18,19 hunt rare giant | One hears nothing. That is the point of it. There were eleven of us on the survey.
Rosary | 2.8-4 Plum m=f0d890 bead9*1.1 plate=b tail=b film.4 @8,15 | Goes through one's fingers and starts again.
Draught Excluder | 4-6 Tweed m=c84040 tartan5*1 plate=a quilt10*1 leg=a leg.7 g1.4 @0,1,20 asleep | Lies along the bottom of doors. I am grateful for it, on the whole. I do not know what it is keeping out.
Slot Racer | 2.4-3.6 Lemon m=101010 streak8*1 plate=c leg=c rough.05 @23,13 bold pack2-3 | Comes off at the corner every time.
Fly Rod | 3-5 Olive m=f0d060 line14*.8 plate=c leg=b feel1.8 tail=b @24,9 | Cast, and reel, and cast. It caught my hat.
Spine | 4-6 Bone m=c8b8a0 plate=a leg=b leg1.3 rib10*1.2 spine=a @12,3,18 | It is only the spine. I do not know where he has left the rest.
Tinsel | 2.6-4.2 Frost m=ff80c0 plate=b leg=c leg1.3 film1 rough.05 *row16*1 l=c8e8ff @14,22,7 pack2-3 | Comes down out of the attic once a year, and gets into everything.
Rope Trick | 4-7 Custard m=8a6a40 barber12*.9 plate=c leg=c wrinkle30*.6 @14,10,21 high | It goes up, and a boy goes up it, and that is the end of the act.
Mr. Forty Hats | 4-6 Damson m=f0c040 rosette6*.7 plate=b comb=a leg=a @7,2,1 | He raises every one of them.
Wet Tuesday | 3-5 Storm m=a8c0c8 streak7*.7 plate=a leg=b clear.4 rough.05 @9,13,22 sulk | It got into my boots, and into my collar, and into my way of thinking.
Red Tape | 3-5 Blood m=fff0e0 stitch14*.8 plate=c leg=a @15,1,2 guard | In triplicate. One may not pass until it has been stamped, and it is what does the stamping.
Gutter Press | 3.4-5 Ash m=101010 news5*1 plate=a leg=b silt.3 fang1.3 @13,2,19 bites | IT IS A SHAME, SAYS MAN. I was the man. I said nothing of the kind.
Heating Bill | 4-6 Ember m=ffe0a0 plate=b leg=a *veins*1.2 l=ff8030 @10,20,13 guard | It gets longer every winter.
Skipping Rhyme | 2.4-3.6 Peach m=6a4aa0 gingham7*.9 plate=c leg=c @6,23,24 pack2-5 | Who shall I marry. Who shall I marry. Edmund Wren. I am flattered, but it is a centipede.`),
  cricket: L(`
Second Fiddle | 1.4-2.2 Marmalade m=3a1a08 wood6*.9 case=a feel=a glaze*.3 rough.06 @21,20 sings pack3-6 common | Plays very well, and has been told so, in a certain tone.
Hearth Cricket | 1-1.7 Ginger m=fff0c0 saddle*.6 case=b *belly*.7 l=ffa050 @20,10,4 sings pack4-8 common | It is lucky to have one. We have four hundred.
Leg Before | 1.6-2.4 Milk m=c83030 stitch12*.8 case=c crest=a @24,1,6 pack5-8 | Eleven of them, in white. They were all out by tea.
Old Bones' Fiddle | 2.2-3.4 Bone m=2a2018 line12*.7 case=a feel=b blade=a @8,18 sings rare | One tune. The others stop when he starts, and look at their feet.
Grasshopper Green | .9-1.5 Pea m=f8f080 fade*.6 case=b film.6 @24,5 pack4-9 common | There is no grass in this house. There is a carpet it is very fond of.
The Referee | 1.4-2.1 Magpie m=f0f0f0 band*1 case=a hood=a feel=b @23,24 bluff | He blows for things that have not happened yet.
Metronome | 1.8-2.6 Tobacco m=e8d090 wood5*1 case=c blade=a blade1.5 @21,15 parade pack3-5 | Andante. Andante. ANDANTE.
Sewing Bee | 1.2-1.9 Lilac m=ffffff gingham8*.9 case=a feel=b lamp=a @16,14 pack3-7 | They have a scandal each and one thread between them.
Matchbox | .9-1.4 Custard m=c02020 patch4*.9 case=c *tips6*.9 l=ff9040 @3,4,20 shoal10-18 | Strike anywhere. They do.
Knackers | 2.6-3.8 Terracotta m=f0e0c0 saddle*.8 case=c crest=a g1.2 @11,13,3 bold | Kicks. I have the shape of it on the door.
Second Hand | 1.1-1.7 Pewter m=c02020 case=a feel=a feel1.7 rough.08 @12,8 parade pack6-10 | Sixty to the minute. When one of them trips the whole house is late.
Nettle Rash | 1.2-1.9 Nettle m=e84040 spot11*1 case=b blade=a wart22*.8 @24,17 bites pack2-5 | Vinegar for one, bicarbonate for the other. I can never remember which, so I have both, and I fizz.
Kitchen Percussion | 1.6-2.4 Copper m=2a1a10 ring6*.6 case=b rough.05 glaze*.3 @4,10,21 sings pack2-5 | Spoons, mostly. A colander for the big finish.
Choirboy | .9-1.4 Linen m=c02028 case=a crest=a hood=a feel=a @8 sings shoal12-20 | Angels, until the vicar has gone round the corner.
Cuckoo Spit | 1-1.6 Seaglass m=ffffff case=b clear.7 film.7 bead18*.6 @24,17,9 pack3-6 | It is not from a cuckoo. It is not spit, either. I had it on my sleeve.
Late Edition | 1.3-2 Ash m=181818 news6*1 case=a feel=b @2,15,1 pack3-6 | Jumps to conclusions.
Hopscotch | 1-1.6 Sky m=ffffff dice4*.9 case=c @23,6,1 pack3-6 | One foot. Two feet. One foot. Six feet.
Ember Dance | 1.1-1.8 Coal m=ff6020 case=a *veins*1.4 l=ff6a20 @20,10,3 pack5-9 | They come up out of the grate at night and go round and round, and in the morning there is a ring burnt in the rug.
Snicker-Snack | 2.8-4.2 Slate m=e8f0f0 streak9*.7 case=b blade=a blade2 jaw1.4 @16,13,18 hunt | It has a sabre. It is wearing it at the back, which I thought was an affectation.
Pinstripe | 1.5-2.2 Navy m=e8e8f0 line22*.9 case=a hood=a @15,1,12 pack2-4 nosy | Goes to an office somewhere behind the skirting. I have seen the umbrellas.
Bathroom Tenor | 1.6-2.4 Mint m=f8fff8 case=c crest=a rough.05 clear.4 @9 sings | It is only the tiles that make it sound like that.
Glass Slipper | 1.4-2 Seaglass m=ffffff case=b feel=a clear.95 glass2 film1 *hem*.5 @5,7 pairs | He has got the one and he is looking for the other. He is not looking for the girl.
Frost Fiddler | 1.3-2 Frost m=6a90c0 net9*.6 case=a clear.6 film.7 rough.05 feel=b @22,0 sings pack2-5 | Draws on the inside of windows with his elbow.
Jack in the Pulpit | 1.8-2.8 Leaf m=6a2050 streak6*.9 case=c hood=a hood1.6 lamp=a @17,24 lure | Hellfire on Sunday. During the week he will take pretty well anyone.
Spring Cleaning | 1.4-2.1 Lemon m=ffffff gingham9*1 case=b rough.2 @1,4,14 bold pack2-4 | Comes through once a year like the wrath of God, with a bucket.
Penny Whistle | .8-1.3 Verdigris m=f8e8b0 ring10*.7 case=a rough.10 feel=a @23,24 sings pack4-8 | Three notes, over and over, by somebody who has just been given it.
False Start | 1.2-1.8 Flamingo m=ffffff chevron8*.8 case=c @23,1 pack4-8 bold | On your marks. On your. On. Oh, for goodness' sake.
Clockwork Orange Peel | 1.3-2 Marmalade m=ffe8b0 crackle12*.5 case=c lamp=a wart20*.6 @4,12,23 | I found the key in its back, and I turned it, and I wish I had counted.
Requiem | 2.4-3.6 Ink m=9a90a8 lace7*.6 case=a hood=a feel=b feel1.5 *lines12*.5 @8,18,21 rare sings | There is a second verse. No one has stayed for it.
Damp Squib | 1.1-1.7 Petrol m=e8a040 drip6*.8 case=b silt.2 lamp=a *tips5*.5 @9,17,20 sulk pack2-4 | Phut.`),
  mantis: L(`
Grace Before Meat | 2.4-3.6 Leaf m=f0f8d0 fade*.6 claw=a wing=a @4,24,8 still | For what we are about to receive. I was half way to amen before I looked up.
Sommelier | 2.8-4 Wine m=f8e8d8 saddle*.5 claw=b wing=b spine=a rough.06 @18,4 still | He recommends the car. It is a little young, he says, but it will do.
Madam's Fitter | 2.6-3.8 Rose m=ffffff lace7*.8 claw=a hem=a hem1.5 film.4 @16 still | Arms up. Hold still. Hold very still.
The Coat Stand | 4-6 Tobacco m=e8c890 wood5*1 claw=c wing=b crown=a grain26*.8 @1,14 still rare | I hung my coat on it. I went back for my coat. I bought another coat.
Orchid Under Glass | 2.2-3.2 Flamingo m=ffffff veins1 streak6*.6 claw=a wing=a hem=a film.6 clear.5 @5,9 lure | It is the only flower in the Glasshouse. I ought to have asked myself why.
Judge in Chambers | 3-4.4 Blood m=ffffff fade*.5 crown=a hem=a claw=b fur20*.6 @15,7 guard | I am to be taken from this place.
Garden Shears | 2.6-4 Pewter m=c84030 claw=c claw1.5 wing=b rough.08 @24 hunt | It does the edges at night. In the morning everything is very neat, and shorter.
Winding Sheet | 3.2-4.8 Linen m=c8c0b8 wing=a wing1.4 hem=a claw=a silk20 film.4 @8,6,22 still | Pale as a pillowcase, and stands at the end of the bed, and folds you.
Umbrella Man | 2.8-4 Soot m=8a90a0 wing=b hem=a crown=a rough.4 claw=a @0,13,1 | Offers one half of it. He takes the other half of one.
Deckchair Attendant | 2.4-3.4 Custard m=2a6ab0 barber9*1 claw=b wing=a @24,5 bluff | Folds, unfolds, folds. Nobody has ever got one right the first time, and he watches.
Praying Mantelpiece | 3.4-5 Slate m=f0e0d0 marble4*1 claw=a wing=b lamp=a plate10*.8 @20,7 still | It has got a clock on it, and two dogs.
The Conductor | 2.6-3.8 Ink m=ffffff wing=a hem=a claw=c crown=a rough.05 @21 sings bold rare | He taps twice. One finds that one has sat up straight.
Cocktail Stick | 1.6-2.4 Lemon m=e03030 claw=a wing=a film.7 clear.5 @7,18 pack2-4 | One olive each.
Tall Order | 4-6 Peach m=6a2a10 tort6*.8 claw=b claw1.2 wing=a hem=a @2,17,13 | She stoops for the doors.
Black Ice | 2.6-3.8 Night m=a8d0f0 claw=c wing=b clear.6 film.8 rough.03 @22,0 hunt | One does not see it. That is what it is called.
Butcher's Apron | 3-4.4 Milk m=c02020 barber7*1 claw=c claw1.3 hem=a @4 hunt | What would you like, sir? Ribs?
Lightning Conductor | 3-4.2 Copper m=2a1a10 crown=a spine=a claw=b lamp=a *tips14*1.3 l=a0d0ff rough.08 @14,10 guard | It has been struck twice. It says that the second time was its own fault.
The Gypsum Bride | 2.8-4 Pearl m=ffffff lace9*.9 claw=a wing=a wing1.3 hem=a crown=a film.6 @6,5,8 rare | Something old. Somebody borrowed. Someone blue.
Chalk and Talk | 2.2-3.2 Olive m=ffffff news5*.8 claw=b spine=a wing=b @15,6 | You at the back. What have you got in your mouth? Is it Perkins?
Ember Shears | 2.6-3.6 Coal l=ff7030 claw=c wing=b *lines10*1.2 rough.4 @10,20 hunt | One sees two red lines, crossing. Then one is over by the wall, and there is a good deal less of one's canvas.
Wishbone | 1.8-2.6 Bone m=e8c8a0 claw=a claw1.4 wing=b @4,18 pack2-3 | Pull one end. Go on.
Peeping Tom | 2-3 Tweed m=f0e0a0 eyes5*1 claw=a wing=a eye1.6 @2,16,13 nosy | He was only looking for his cat. He has not got a cat. He had a cat.
Venetian | 2.2-3.2 Bottle m=f0d870 line16*.9 claw=a wing=b film.5 @2,1,5 still | Opens a crack. Closes. Opens a crack.
Moss Agatha | 2.6-3.6 Moss m=c8e0a0 crumple12*.8 wing=a hem=a spine=a claw=b silt.3 @17,24 asleep | There has been a murder, and everyone is invited to the library.
Scissor Sister | 2.2-3.2 Teal m=ff90c0 chevron8*.9 claw=c wing=a rough.06 film.4 @16,23 pairs | The two of them do one's hair.
Turnkey | 3-4.2 Rust m=e8d8b0 claw=c spine=a wing=b grain30*.8 rough.3 @11,18,3 guard | Visiting is on Thursdays. It is not Thursday. I asked when it would be.`).map(l => l.replace(' veins1 ', ' *veins*.6 ')),
  stick: L(`
Walking Stick | 2.2-3.4 Tobacco m=e8d0a0 wood5*1 tail=a @1,0,24 | I had one for my knee. It went ahead of me, and I have not caught it up.
Broom Handle | 2.8-4 Custard m=8a6a40 wood3*.6 peg=a @11,1,4 | There is a bucket, somewhere, that misses it.
Kindling Bundle | 1.4-2.2 Peat m=c8a870 crackle9*.8 leaf=a @20,3 pack3-7 | They hold very still when one lays a fire. One should always count the kindling.
Pipe Cleaner | 1.2-1.9 Milk m=6a4a30 fur22*1.2 barber14*.5 @15,23 pack2-5 | Bends into a rabbit, on request.
Splinter Group | 1-1.6 Linen m=6a4020 wood8*.9 @19,8,14 pack4-8 bites | They used to be a table. There was a disagreement.
Barometer | 2.4-3.4 Marrow m=f8f0d8 wood5*.9 lamp=a *marks4*.9 rough.08 @1,15,0 | Tap it. STORMY. It always says STORMY. It is always right in the end.
Conductor's Baton | 1.2-1.8 Milk m=2a1a10 fade*.5 rough.06 tail=a @21 pack2-4 bold | There are four of them, and they do not agree about the tempo.
The Bannister | 5-8 Marmalade m=3a1a08 wood4*1 peg=a rough.04 g1.2 @1,14,12 asleep rare giant | I came all the way down on it, with my feet up. When I got to the bottom it turned to see who it was.
Knitting Needle | 1.8-2.6 Pewter m=ff80b0 stitch12*.4 rough.06 tail=a @16,20 pairs | Click. They are at the heel already.
Hat Stand | 3.4-5 Soot m=c8a060 wood5*.6 peg=a peg1.4 wing=a @1,7 | Take your hat off, it says, and stay. I did both. I came away with neither.
Dowsing Rod | 2-3 Peat m=60a0c0 wood6*.8 feel1.6 lamp=a l=60c0ff @9,13,24 | It has found water. It has found the lake, twice, by falling in.
Liquorice Stick | 1.4-2.2 Tar m=ff80a0 barber10*.5 rough.05 glaze*.3 @23,4 pack3-6 | All-sorts.
Twiglet | .9-1.4 Terracotta m=2a1408 wart26*1 leaf=a @24,17 shoal10-16 common | With cheese.
Curtain Rod | 4-6 Brass m=fff0c0 ring8*.4 rough.05 peg=a @21,16,2 roof | Somebody has drawn the curtains, and I was on the wrong side of it.
Runner Bean | 2-3 Pea m=e84030 leaf=a wing=a film.3 @24 pack2-5 | Nine foot by August, and then it runs.
Mast | 5-7.6 Bone m=c8a878 wood4*.7 wing=a wing1.6 lamp=a @9,14 rare | There was a ship under it. I should like to know how they got her up the stairs.
Chopstick | 1.2-1.8 Poppy m=101010 china4*.6 glaze*.3 rough.04 @4,7 pairs | Two of them. They pick up one's things, very precisely, and drop them.
Snooker Cue | 3-4.4 Marrow m=f8f8f0 wood5*.8 tail=a rough.04 @7,18 | Aims with one eye. I was in the corner pocket before I had finished my sentence.
Lightning | 2.4-3.6 Night l=c8d8ff m=e8f0ff tail=a leaf=a *veins*1.6 clear.3 @14,3,13 bold rare | One sees it once, all in white, with every leg out. Then one counts.
Yardstick | 2.4-2.6 Lemon m=201a10 line28*.9 wood3*.3 @16,6,15 | It is thirty-five inches long. I have not the heart.
Drawn Blind | 2.2-3.2 Linen m=a89a80 line12*.6 wing=a film.4 @2,6 roof | Pull the cord, and it goes all the way up with a bang, and is not seen again that day.
Fuse | 1.6-2.4 Ash m=ff8030 barber12*.5 tail=a tail1.8 *tips4*2 l=ffa040 @10,3 bold pack1-2 | The lit end is the back end. It is always just leaving.
Stick of Rock | 1.4-2.1 Flamingo m=ffffff barber6*1 glaze*.3 rough.05 @23,22 pack2-4 | It has got a name all the way through it. It is the name of whoever broke it.
Pointer | 2-2.8 Tweed m=f8f0e0 saddle*.8 feel1.4 @15,24 follow | Stands with one leg up, and its nose at something. I have learnt to look the other way as well.
Pergola | 4-6 Leaf m=f0a0c0 leaf=a leaf1.6 wood5*.5 g1.1 moss @24,5 asleep | Roses on it, in June. I had lunch under it. We went about a quarter of a mile.`).map(l => l.replace(' moss ', ' silt.3 ')),
};
