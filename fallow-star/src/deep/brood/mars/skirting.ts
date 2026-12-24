import type { Sheet } from '../census';
const L = (s: string) => s.trim().split('\n');
/** From the Census of the House, kept by E. Wren. Skirting, Minerals and Damp */
export const SKIRTING: Sheet = {
  lizard: L(`
Wallpaper Lizard | 1.6-2.6 Moss m=e8d8a0 damask7*1.1 frill=a rough.8 @2,1,6 pack1-3 common | I had been looking at it for ten minutes. The pattern did not match at the join, and the join blinked.
Curtain Hook | 1.2-1.8 Brass m=2a1a08 horn=a rough.08 @21,16,2 pack2-5 | Hangs on by whichever end one is not expecting.
Boiler Suit | 2-3 Navy m=f0a030 patch5*.7 crest=a lamp=a rough.6 @10,3 nosy pack1-2 | He sucks his teeth. He says, who put this in for you?
Chameleon Clause | 1.8-2.6 Mint m=f070b0 fade*.8 film1 crest=b @15,2 thief shy | It means whatever is behind it.
Garden Path | 2-3 Terracotta m=e8d0b0 tort6*.9 beard=a silt.3 @24 follow | It leads one up it.
Flagstone | 2.4-3.6 Slate m=a8a89a crackle5*.8 flag=a wart18*.7 @8,18,1 asleep pack1-2 | One steps on it, and it is a flagstone. One steps on it a second time, and it is three along.
Salamander | 1.8-2.8 Coal m=ff6020 drip5*1 *veins*1.4 l=ff7020 clear.3 rough.1 @20,10 bold rare | Lives in the fire. He asked me to come in and shut the door, there was a draught.
Gas Bracket | 1.6-2.4 Copper lamp=a *tips6*1.6 l=80c0ff rough.1 crest=a @1,13 pack1-3 | One turns him up, and he hisses, and one can see to read.
Fire Irons | 2-2.8 Anthracite m=c8a050 band*.5 horn=a horn1.4 rough.2 @20 pack2-3 bites | Poker, tongs, and one that nobody has ever known what it is.
Sash Cord | 1.4-2.2 Linen m=8a6a40 barber14*.7 @2,14 pack2-4 | When he lets go the whole window comes down.
Mrs. Beeton's Newt | 1.4-2 Pea m=f0f0b0 spot9*.8 clear.5 rough.06 crest=b crest1.3 @9,4,24 pack2-4 | First, catch it. Then it says to take a dozen eggs, and one is in up to the elbow before one notices.
Prodigal | 1.8-2.6 Rust m=f0e0c0 patch6*.9 frill=a rough.8 @0,13,1 follow | He has come home. There has been some feeling about the calf.
Ironing Board | 2.2-3.2 Milk m=c08050 stitch8*.6 flag=a flag1.4 @16,14 bluff | It is only trying to stand up. Everyone gets hurt.
Night Light Gecko | 1.2-1.8 Pearl lamp=a clear.7 film.6 *belly*1 l=a0d0ff eye1.4 @6,22 pack2-5 common | On the ceiling, over the cot. It has stuck there by its hands. It says that it has got you. It has got nobody, it is on the ceiling.
Tyrant in Slippers | 3.6-5.4 Bottle m=f0c040 tiger7*.8 frill=a frill1.3 horn=a flag=a g1.2 @7,12,24 hunt rare | At the office he is nobody.
Dragon in the Grate | 3.4-5 Brick m=1a0a06 crest=b crest1.4 horn=a *veins*.9 l=ff6a20 beard=a rough.3 @20,10,3 guard rare | A small one. He has got a small hoard: four pins, a spoon, and half a hundredweight of nutty slack.
Zebra Crossing | 1.8-2.6 Magpie band*1.3 rough.4 @1,23,13 pack2-3 bold | One waits for it to cross. It is waiting to be crossed. We had the engine off in the end.
Trellis | 1.6-2.4 Leaf m=f8f8f0 net6*1 flag=a frill=a @24,5 pack1-3 | Things climb it. It has got a clematis as far as the shoulder.
Bootjack | 1.6-2.4 Tar m=e0b060 horn=a wood6*.6 @11,1 bites pack1-3 | Has the boot off one. It is meant to. One is meant to be holding on to something.
Peeling Paint | 1.8-2.6 Mint m=c8b090 crumple8*1 patch5*.9 rough.7 @5,13,14 sulk pack1-3 | There is another one underneath, and another one underneath that. The first of them was pink.
Icicle Newt | 1.4-2 Frost m=ffffff clear.85 glass1 film.7 crest=a crest1.5 @22,9 pack2-4 | It comes off in one's hand. The tail stays. The tail says that it will be along later.
Grandmother's Footsteps | 1.8-2.6 Lilac m=5a3a5a freckle14*.7 @1,6,14 still pack3-5 | Turn round, and they are all standing on one leg, looking at the ceiling. They were nearer.
Pocket Monster | .8-1.2 Marmalade m=402a80 dice6*.9 horn=a crest=a @23,6 pack3-6 bold | I have got that one. I will give you two of those for him.
Tadpole Bachelor | 1.2-1.8 Olive m=e8f0a0 beard=a clear.5 @24,17,9 sings pack2-4 | He has a bed-sitting room and a gas ring, and he does himself very well.
Tuesday's Tie | 1.6-2.2 Wine m=f0d060 barber6*1 silk20 frill=a @14,16,15 pack2-5 | With gravy.
Old Master | 2.2-3.2 Umber m=f0c860 crackle10*.8 marble4*.5 rough.06 beard=a crest=a @7,12,15 rare | After Rembrandt. It has been after him for some time, and he has moved house twice.
Bannister Slider | 1.4-2 Sky m=c02020 streak7*.8 rough.1 @1,14,23 bold pack3-6 | Whee, it says. Then there is the knob at the bottom.`).map(l => l.replace('Umber', 'Tobacco')).map(l => l.replace('Pocket Monster', 'Swapsies')),
  snake: L(`
Garden Hose | 4-7 Leaf m=f0f080 streak6*.8 rough.1 tail=a @24,5 pack1-2 common | There is a kink in it. I found the kink, and I straightened it out, and I got the whole of Tuesday's rain.
Scarf | 3-5 Poppy m=f0e060 band*1.2 knit22*1 fringe1 tail=c @16,14,6 follow | Somebody was knitting it, and nobody liked to say stop. It has got both ends round my neck.
Stocking | 2.6-4 Marrow m=1a1010 net12*.7 film.6 clear.5 @7,21,14 pairs | One of them has a ladder. Something is coming up it.
Bell Pull | 3-4.6 Blood m=f0c860 barber7*.9 tail=c tail1.4 @1,8,2 still roof | One pulls it, and a long way down somebody says that they are coming, and it is not somebody.
Draught Under the Door | 3-5 Pearl clear.95 glass2 film.4 @0,13,1 shy | Cold about the ankles.
Adder of Columns | 2.4-3.6 Ash m=c02020 news5*1 hood=b @15,2 nosy pack1-3 | Twelve, and carry one. He carried one of us as far as the door.
Python, Self-service | 7-11 Honey m=5a2a10 rosette5*1 g1.4 @4,17,24 swallow rare giant | There is a bulge in him with a tail light.
Pyjama Cord | 2-3 Bluebell m=ffffff barber10*1 @6,14 pack2-5 | It has gone back up inside. One will need a safety pin.
Boa, Second-hand | 3-4.6 Flamingo m=ffffff plume20*1.4 frill=a rough.95 @7,21,16 pairs bold | It has been on the stage. It throws itself round people.
Copper Pipe | 3-5 Copper m=4a9a80 drip5*.6 rough.08 band*.4 @9,10,4 sings pack1-3 | Knocks. In the night, twice, and then once. I knocked back. It has asked what I am in for.
Cobra in a Basket | 3-4.4 Olive m=f0d060 eyes3*.9 hood=a hood1.3 lamp=a @7,21,23 guard sings | I had only a tin whistle. It listened, right to the end, and it went back in, and it pulled the lid down after it.
Hot Tap | 2.6-4 Pewter m=e83020 fade*.5 rough.05 crest=a *hem*.6 l=ff6040 @9,10 bites pack1-2 | The other one is the cold one. They are the other way round.
Measuring Tape | 2.4-3.6 Lemon m=1a1a1a line30*1 rough.2 @16 nosy pack2-4 | Forty, thirty-eight, and it wrote something down, and it looked at my feet.
Ribbon Development | 3-4.6 Rose m=f8f0f0 lace9*.6 film1 silk34 rough.1 tail=b frill=a @16,6,7 pack2-4 | It goes all along the side of the road.
Rattle | 2.6-4 Terracotta m=f0e8d0 dice6*.9 tail=c tail1.6 horn=a @6,23,11 guard pack1-2 | It was given to the baby to keep him quiet, and he was, very.
Anaconda in Season | 9-14 Moss m=101808 spot5*1.1 g1.3 rough.12 @9,24,17 swallow rare giant | There were two banks, and a stream between them. The stream went one way. Then the banks did.
Wet Rope | 3-5 Peat m=8aa090 barber14*.7 silt.5 crest=b @9,18 asleep | It is made fast to something at the other end. I have hauled in forty yards.
Telephone Cord | 2-3.2 Tar m=3a3a40 rib30*1.4 rough.1 tail=a @15,1 thief pack2-4 | It is for me. There is nobody there. It is always for me, and there is never anybody there, and it has got a coil round my wrist.
Rainbow Trousers | 3-4.4 Kingfisher m=f04080 patch6*1.1 film1 @14,7,23 bold | There is one leg.
Christmas Lights | 3-5 Moss *stars14*2 l=ffd060 n=ff4040 lamp=a rough.2 @14,23,24 rare pack1-3 | One of them has gone. It may be any one of them. It knows which. It thinks that it is very funny.
Smoke Ring | 3-4.6 Dove clear.8 glass1 film.5 fade*.6 @20,15,18 follow high | It goes through itself, and is gone, and one smells somebody else's tobacco.
Quicksilver Tongue | 2.4-3.6 Pearl m=ffffff rough.03 film.8 glaze*.2 hood=b @12,21,13 nosy | It said that I had an honest face. I bought two.
Skirting Adder | 1.6-2.6 Tobacco m=1a1008 chevron8*1 @1,2,19 guard pack1-3 common | Runs along by the wall. It is a tidy sort of poisonous.
Loose Thread | 1.8-2.8 Navy m=ffffff stitch14*.5 tail=c film.3 @16,14 follow pack2-5 | Do not pull it. I pulled it. I have not got that jersey any longer.
Lamp Flex | 2.4-3.6 Mulberry m=f0e8c0 gingham12*.8 lamp=a lamp1.4 *tips4*1.6 l=fff0b0 @2,14,13 pack1-3 | It is still plugged in at the wall. I followed it back. I have not found the wall.
Boiled String | 1.8-2.8 Linen m=d8c8a8 @4,18 pack3-7 shy | Forty minutes and it is still a bit stringy.
Mourning Band | 3-4.4 Ink m=6a5a80 band*.5 silk40 hood=a frill=a @8,18 rare pairs | It goes round one's arm. It is quite right. One had forgotten.
Sprung Mattress | 3.6-5 Pewter m=2a2a30 ring10*.9 rough.1 horn=a @6,11,14 bold bites | Boing.
Hearth Serpent | 4-6 Ember l=ff7a20 m=1a0806 *veins*1.3 tiger8*.7 crest=a crest1.3 hood=a @20,10 rare guard | Coiled round the hot end of the house, with its chin on its tail. It is the reason that the floor is warm. I thanked it.`).map(l => l.replace(' fringe1 ', ' ').replace(' n=ff4040', ' n=ff4040')),
  toad: L(`
Footstool | 1.6-2.4 Mulberry m=f0c860 damask6*.9 stool=a button=a quilt10*.6 sac=a @7,1,20 pack1-3 common | He was here when we came. One puts one's feet up. After a time one is asked, quite politely, to put them down.
Organ Bellows | 2-3 Tobacco m=c8a050 rib14*1 sac=b sac1.4 lamp=a @8,21 sings pack1-2 | He is the wind. They cannot start until he has got it.
Doorstop Toad | 1.6-2.4 Anthracite m=8a8a90 wart14*1.2 button=a rough.6 sac=a @0,1,13 sulk | He has been holding that open for years and nobody has come through it.
Gulp | 3.4-5 Bottle m=e8f0a0 g1.3 sac=a sac1.2 spot5*.8 @17,24,18 swallow rare still | I was driving along, and there was a small hill with a very wide door.
Blancmange | 1.4-2 Rose m=ffffff clear.8 glass1 film.5 rough.05 sac=b @4,22,6 pack2-4 | It wobbles before one has touched it.
Judge's Clerk | 1.6-2.4 Soot m=f0f0e8 saddle*.8 frill=a sac=a @15,12 pack1-3 | He says all rise. He has never seen anyone get higher than he is.
Paperweight | 1.2-1.8 Seaglass clear.9 glass2 marble3*1 film.5 rough.03 sac=b @15,2 asleep pack2-4 | If one looks into him there is a flower, and it is a long way down.
Hot Cinder | 1.4-2.2 Coal *veins*1.3 l=ff6a20 crackle6*.5 horn=a sac=a @20,10,3 bold pack1-3 | Hops out on to the rug. One picks him up with the tongs and he says, much obliged, and he hops out on to the rug.
Lucky Penny | 1.2-1.8 Copper m=5aa080 ring4*.7 rough.1 sac=b @19,9 rare | Heads. I called heads. He is sitting on it.
Bath Plug | 1.2-1.8 Tar m=c8c8d0 rough.06 button=a sac=a tail @9 pack2-4 | He sits on the hole. It is all that is holding it in.
Gooseberry | 1.2-1.8 Pea m=f0f8c0 line9*.7 fur.6 clear.6 sac=b @24,4 follow pack1-3 | He comes with us. He sits in the middle.
Old Etonian | 1.8-2.6 Teal m=1a1a2a barber6*.9 frill=a frill1.2 horn=a sac=a @15,7,1 bluff | He knew my father. My father was a signalman. He says he knew him very well.
Mushroom Seat | 1.6-2.4 Poppy m=ffffff spot5*1.1 stool=a sac=b silt.2 @17,24 pack2-4 | He has gone and sat on the wrong one, and it is not a mushroom either.
Snuff Taker | 1.4-2 Rust m=f0e0b0 freckle10*.8 sac=a horn=a @2,15,18 sings pack1-2 | A-, he says. A-. One stands there with one's hat off. A-.
Lead Balloon | 1.8-2.6 Pewter m=5a6a7a sac=b sac1.8 fade*.5 rough.5 @21,13 sulk pack1-2 | He told his joke. I laughed, a bit. He said that it was not the joke.
Damp Course | 1.6-2.4 Storm m=8aa080 drip5*.9 clear.4 silt.4 sac=a @9,13,19 pack3-6 common | They come up the wall as far as the dado, and stop, and there is a line.
Drawing-room Ballad | 1.8-2.6 Heather m=f8e8f0 lace8*.7 button=a frill=a sac=a sac1.5 @21,7 sings pairs | He sings the man. He sings the lady, too, while she is turning over for him.
Ginger Beer | 1.4-2 Marmalade m=fff8e0 bead14*.7 clear.5 sac=b rough.08 @18,4,24 bold pack2-3 | He went off in the night. There is some on the ceiling.
Moon Toad | 1.8-2.6 Pearl m=ffffff wart12*.9 lamp=a *stars9*.8 l=d0e8ff film.5 sac=b @24,14 rare sings | He sings to it. Lately it has been coming down a little at the end of each verse.
Rubber Stamp | 1.4-2 Blood m=fff8f0 stitch3*1 button=a button1.5 sac=a rough.3 @15,1,13 guard pack1-3 | He comes down on one with both feet. I have got REFUSED on the bonnet, twice, and APPROVED on the hat.
Frost Heave | 2-3 Frost m=6a90b0 facet10*.7 crackle6*.7 film.4 horn=a sac=a @22,0 still | He was under the floor. The floor is under him, now.
Velvet Frog | 1.2-1.8 Emerald m=f0d050 silk30 fade*.4 button=a sac=b @7,16,5 pack2-5 | A sort of fastening, on a smoking jacket. He does up at the front.
Compost | 2-3 Peat m=a8c060 fur.6 wart16*1 silt.7 *belly*.3 sac=a horn=a @24,17 asleep pack1-2 | Warm, right in the middle. I put my hand in up to the shoulder, and somebody shook it.
Wine Skin | 2-2.8 Wine m=f0d8c0 wrinkle14*1 sac=b sac1.6 clear.3 rough.2 @18 pack1-3 | He is a hundred and four, and he ought to have been drunk at twenty.
Two-tone | 1.6-2.2 Magpie dice3*1.2 frill=a sac=a rough.08 @23,7,21 bold pack2-3 | He is wearing one black shoe and one white shoe. He has got another pair just like it at home.
Whoopee | 1.4-2 Flamingo m=8a2040 sac=b sac1.6 stool=a rough.4 @23,6,15 pack2-4 | One sits down. One looks round at the others. The others have all looked at one.
Night Soil Man | 1.8-2.6 Gloaming m=c8a060 lamp=a lamp1.2 *tips5*.9 sac=a silt.5 rough.8 @13,11,24 shy pack1-3 | He only comes when it is dark, and he would be obliged if we did not make remarks.`).map(l => l.replace('Emerald', 'Bottle').replace(' tail @9', ' @9')),
  geode: L(`
Sugar Bowl | 1.4-2.2 Milk m=e8c8d8 crystal=a film.4 rough.2 @4,1,22 pack2-5 common | Two lumps. Then it wants to know who is asking.
Amethyst Aunt | 1.6-2.4 Iris m=ffffff crystal=b crystal1.3 film.7 *veins*.5 @7,6,8 pack1-3 | It is only paste, dear, she says. It is not paste.
Coal Fire | 1.6-2.4 Coal m=ff7030 crystal=c *veins*1.3 l=ff6a20 lamp=a @3,10,20 pack3-6 | One pokes it, and it puts its feet up.
Desert Rose | 1.6-2.6 Terracotta m=f0d8c0 crystal=d fade*.5 rough.7 @0,13,24 pack2-4 | It opens once in a hundred years. I had just gone to get my coat.
Smoky Quartz | 1.6-2.4 Smoke m=e8e0d8 crystal=a crystal1.2 clear.7 film.4 @18,15,20 pack1-3 | Sits in the corner of the bar, and has a cough, and knew your wife.
Garnet Yard | 1.4-2 Wine m=ff90a0 crystal=b lamp=a *tips8*.7 l=ff6070 @18,21,8 pack2-4 | Diamonds are forever. It will do you these until Friday.
Bathstone | 1.4-2.2 Seaglass m=ffffff crystal=c clear.6 film.6 rough.05 @9 pack3-6 common | Gets in with one, and goes smaller, and by Sunday one is standing on it.
Gypsum | 1.8-2.6 Pearl m=ffffff crystal=d crystal1.4 clear.8 film.5 @5,9 pack2-4 | It grew an inch while we were having lunch, straight through the sandwiches.
Moss Agate | 1.6-2.4 Moss m=d8f0c0 crystal=b moss=a clear.5 net6*.6 @17,24 pack2-5 | There is a wood in it. I could see the wood. I could not see any trees.
Paste Diamond | 1-1.6 Pearl m=ffffff crystal=a clear.95 glass2 film1 rough.02 *stars10*.7 @7,21,14 rare nosy | It will scratch glass, it says. I said that so would I, if I were asked to prove it so often.
Kidney Stone | 1.4-2 Brick m=2a0a08 crystal=c rough.1 marble4*.6 @4,18,11 bites pack1-3 | It took two of us to pass it.
Emerald Isle | 1.8-2.6 Bottle m=c0f0c0 crystal=b crystal1.2 moss=a clear.5 film.5 @24,5 sings rare pack1-2 | It has been away a long while, and it means to go back, and it does not.
Rock Salt | 1.4-2 Peach m=fff0e8 crystal=a clear.6 rough.2 @4 pack3-7 | One ought not to take more than a pinch. It has been taking a pinch of me.
Lodestone | 1.8-2.6 Anthracite m=c86040 crystal=c lamp=a spur1 rough.4 @13,3,12 follow | All my spanners went over to live with it.
Fool's Gold | 1.4-2.2 Brass m=ffffff crystal=a rough.05 facet14*.8 @3,13,9 pack2-5 | I filled the car with it. I filled my hat. I have a very clear picture of my own face.
Opal Fruit | 1.4-2 Opal m=ff80b0 crystal=d film1 clear.6 rough.05 @23,4,7 pack2-4 | Made to make your mouth water. Mine did. I had a word with it.
Ice Cube | 1.2-1.8 Frost m=ffffff crystal=b clear.95 glass2 film.6 rough.02 @22,18 pack4-9 common | It was in my drink. It got out, on the side, and shook itself.
Philosopher's | 1.8-2.4 Honey m=c02020 crystal=c *veins*.8 l=ffd060 eye2=a lamp=a @15,18 rare still | It turns lead into gold. It has given it up. It could not stand the people.
Milk Tooth | 1-1.6 Bone m=ffffff crystal=a rough.15 glaze*.2 @6,19 pack2-5 | I put it under my pillow. In the morning it had left me sixpence, and taken another one.
Black Opal | 1.8-2.6 Night m=40e0c0 crystal=b marble4*1 film1 clear.4 *veins*.6 l=60ffd0 @3,17,16 rare pack1-2 | All the lights in it are a long way off, and some of them go out.
Plinth | 2-3 Slate m=e8e0d0 crystal=d marble3*.9 rough.08 @12,8,7 asleep | It is waiting for somebody important to be dead.
Concretion | 1.6-2.4 Clay m=6a5a4a crystal=c ring4*.7 rough.95 silt.5 @13,24,3 pack3-6 | Dull. I broke one open. It is dull all through, and it was very hurt.
Cufflink | .9-1.4 Pewter m=2040a0 crystal=a rough.05 lamp=a @14,16,1 pairs | I lost the other one at a wedding. I have found the wedding.
Heart of | 1.6-2.4 Flint crystal=b crystal.7 *belly*.9 l=ff5060 rough.6 @13,20,18 shy | It is a very hard stone. It is a little bit warm if one holds it. I did not mention it.
Sugar Mouse's House | 1.6-2.2 Rose m=ffffff crystal=d film.4 clear.5 moss=a @23,4 pack2-3 | It rained, and there was a mouse.`).map(l => l.replace('Smoke', 'Storm').replace('Flint', 'Slate').replace(' spur1 ', ' ').replace('Diamonds are forever. It will', 'It had them off a duchess. It will').replace('Opal Fruit |', 'Boiled Sweet |').replace('Made to make your mouth water. Mine did. I had a word with it.', 'It had been in somebody\'s pocket. It had some of the pocket on it.')),
  shroom: L(`
Mr. and Mrs. Buttons | 1.4-2.2 Milk m=c8a080 cap=a skirt=a @4,17 pairs common | They have brought a cake. They are always bringing a cake. I have not got anywhere left to put it.
Bishop's Mushroom | 1.8-2.6 Iris m=f6e0a0 cap=b skirt=b damask6*.6 @8,17 rare bluff | He confirms one, on the top of the head, and one is an inch shorter for the week.
Fly-by-night Agaric | 1.6-2.4 Poppy m=ffffff wart8*1.3 cap=a skirt=a rough.15 @17,24 pack3-7 common | White spots. One of them is a door.
Lady with a Parasol | 1.8-2.8 Linen m=8a5a30 spot9*.8 cap=c cap1.3 skirt=a @24,17 pack2-5 | Does not go out in the sun. There has been no sun since she was a girl, and she puts it down to the parasol.
Ink Cap | 1.6-2.4 Pearl m=101014 drip4*1.2 cap=d fade*.7 rough.3 @15,17,8 pack2-5 | He writes until he has gone. The last word is always the same word, and it is mostly tail.
Lampshade | 1.6-2.4 Marmalade cap=b lamp=a lamp1.2 *belly*1.1 l=ffc070 clear.5 skirt=b @17,6,13 pack2-4 follow | Comes round to sit with one in the evenings. It is very good company, and one can get on with one's mending.
Bouncer | 2.6-3.8 Terracotta m=2a1408 cap=e g1.4 wrinkle16*1 @17,18,21 guard pack1-2 | Not in those shoes.
Umbrella Organisation | 1.4-2 Soot m=8a8a90 cap=c skirt=a line12*.6 @0,13,17 parade pack6-11 | There are thirty of them, and they have all got a chairman.
Chanterelle, Young | 1.4-2.2 Marmalade m=fff0c0 cap=e cap1.2 rib16*.8 @17,24 sings pack3-6 | They follow the old one about, and do her voice behind her back. She has not turned round yet.
Morel Tale | 1.6-2.4 Tobacco m=e8d0a0 net5*1.2 cap=d wrinkle10*1.2 skirt=a @17,20,24 pack2-4 | It turned out, in the end, that they had been mushrooms all along.
Death's Cap | 2-3 Olive m=f0f8d8 cap=a skirt=a skirt1.4 fade*.6 film.3 rough.12 @8,17,18 rare follow still | She has very good manners. She will not sit down until one has started.
Velvet Shank | 1.4-2 Honey m=5a2a10 cap=a fur.8 silk20 rough.2 @17,13,24 pack4-8 | Comes out in the frost, in stockings.
Ghost Pipe | 1.4-2 Pearl clear.9 glass1 film.5 cap=d *veins*.5 l=e0f0ff @17,8,22 pack3-6 | They were a choir. They stood in the damp. They are still, at a guess, about half way down the page.
Blue Milk | 1.4-2 Cobalt m=c0e0ff ring5*.7 cap=c clear.4 *hem*.7 l=70b0ff skirt=b @17,22,24 pack3-6 | Cut it, and it is blue. Apologise, and it goes green.
Pan Handler | 1.6-2.4 Copper m=1a1008 cap=b rough.08 glaze*.3 skirt=a @4,10,17 thief pack1-3 | Could I spare a bit of butter? I have not got any butter. He looked so sorry for me that I took one of his.
Jelly Ear | 1.4-2 Rhubarb m=f0c0c0 clear.7 film.4 cap=e rough.05 @17,21 nosy pack2-5 | All ears.
Turkey Tail | 1.6-2.4 Teal m=e0a050 ring8*1.1 cap=b cap1.3 rough.6 @17,24 pack2-5 | There is a pattern in it, if one stands back. One stands back. There is a pattern in the others, too, and one of them is one.
Shaggy Mane | 1.6-2.4 Milk m=6a5a50 plume14*.8 cap=d skirt=b @17,16,21 sulk pack1-3 | He is letting it grow. He is letting it all just grow, man.
Chimney Sweep's Hat | 1.4-2.2 Coal m=4a4a58 cap=d rough.95 lamp=a *hem*.6 l=ff9040 @20,3,17 bold pack2-5 | It is lucky to shake hands with one. It is not lucky to have shaken hands with one and then to have sat down.
Teacher's Apple | 1.2-1.8 Blood m=f0e0a0 cap=a rough.06 fade*.4 clear.3 @6,15,17 pack3-6 | Polished on the sleeve. It has got half a worm in it.
Snow Fungus | 1.4-2 Frost m=ffffff cap=c clear.7 film.6 skirt=a @22,17 pack3-6 | It does not melt until one has admired it.
Pillbox | 1.2-1.8 Peach m=ffffff cap=b cap.8 line4*.9 skirt=b @6,9,17 pack4-8 parade | One, three times a day, with water. They come round by themselves, and wait until one has swallowed.
Butler's Tray Mushroom | 1.6-2.2 Ink m=f0f0f0 cap=b cap1.4 rough.06 saddle*.6 @7,1,17 follow pack1-2 | There is a glass on his head, and it is full. He has never spilt a drop of it. He has never once got it to anybody.
Witch's Pantry | 1.8-2.6 Plum m=a0ff60 cap=d *marks6*1 l=90ff60 skirt=a skirt1.3 @17,24 rare bites pack1-3 | Eye of newt, she said, and I saw the newt go very quietly round the back of the shelf.
Bread and Butter | 1.2-1.8 Biscuit m=fff0b0 cap=a crackle6*.5 rough.7 @4,17 pack5-10 common | It always walks butter side down.
Foxfire | 1.4-2 Peat *veins*1.4 l=60ffb0 cap=e silt.3 @17,13,18 pack4-8 | It is only rotting wood. It has been explained to me what it is, and it is only rotting wood, and there were eleven of them in a line, going past the window.`),
};
