import type { Sheet } from '../census';
const L = (s: string) => s.trim().split('\n');
/** From the Census of the House, kept by E. Wren. Dust, Umbrellas, Feather, Windows and Paper: whatever is overhead */
export const DUST: Sheet = {
  moth: L(`
Wool Merchant | 1.4-2.2 Tweed m=e8d8b0 gingham7*.9 wing=a feel=b @14,16,1 pack2-5 common | He has had the elbows out of my jersey. He paid for them, in holes.
Emperor's New Clothes | 2-3.2 Pearl m=ffffff wing=b clear.95 glass2 film1 veins9 @7,16 | I admired it. Everyone had been admiring it. A child would have said something.
Dead Letter | 1.6-2.4 Linen m=3a2a4a news6*1 wing=c feel=a @15,2,1 pack3-7 | It was for my grandmother. It has been going round and round the hall, trying doors.
Lampblack | 1.8-2.6 Soot m=6a6a80 fade*.7 wing=a rough.95 @3,10,20 | It leaves a moth on whatever it lands on.
Widow's Weeds | 2.2-3.4 Ink m=8a80a0 lace6*.9 wing=d streamer=a feel=b @8,18 rare | She comes to all of them. She did not know him, either.
The Moon by Post | 2.4-3.6 Mint m=f8f0c0 eyes3*1.2 wing=d streamer=a streamer1.5 crown=a *rings7*.7 l=e8ffd0 @24,5 rare | Pale green, and as broad as the car, and one does not hear it. I wrote down the time. I do not know why I wanted the time.
Tablecloth | 1.6-2.4 Milk m=d03030 gingham6*1.1 wing=a ruff=a @4,24 pack2-4 | Still has the crumbs in.
Powder Puff | 1-1.6 Rose m=ffffff wing=b fur1.5 ruff=a @6,9,21 pack3-6 | Sneeze, and there are two of it.
Theatre Ticket | 1.2-1.9 Custard m=c02848 stitch8*.9 wing=c crown=a @21 pack3-8 common | Row F. It was a very good seat. It was sitting in it.
Old Flame | 1.6-2.6 Ember m=2a0a06 tiger7*.8 wing=c *veins*1.2 l=ff7830 @20,10 bold | They do say that one should not go back.
Peacock Feather Bed | 2-3 Kingfisher m=f0c040 eyes5*1.1 wing=b film.8 tongue1 @7,2,14 pack2-3 | It is unlucky to have one in the house. We have about nine hundred.
Page Turner | 1.4-2 Biscuit m=201810 news8*1 wing=a feel=a @15 pack4-9 common | I read one, once, as it went by. I should dearly like to know how it ended.
Curtain Call | 1.8-2.8 Blood m=f0c860 damask6*.9 wing=c streamer=a @21,8,7 | Comes back, and comes back, and comes back.
Dust Jacket | 1.4-2.2 Slate m=f0e8d8 line9*.7 wing=a ruff=a rough.95 @15,14,13 pack2-5 | A little rubbed at the edges. Some foxing.
Death's Head Butler | 2.4-3.6 Anthracite m=e8dcb8 eyes4*.9 wing=c crown=a @1,8,18 guard rare | He says that one is expected. He does not say by whom.
Christmas Cracker | 1.4-2.2 Poppy m=f8e080 chevron7*1 wing=b crown=a crown1.4 film.5 @23,14 pack2-4 | There is a hat in it, and a joke. I have still got the hat.
Spare Room | 1.6-2.4 Frost m=ffffff quilt10*1 wing=a wing=a @22,6,9 | Soft. Strong. And very, very long, when it is on the turn.
Bruise | 1.6-2.4 Damson m=c8c050 marble3*1 wing=a @11,13,17 sulk | It went black, then blue, and now it is at the yellow stage and wants to be left alone.
Lamp Trimmer | 1.3-2 Marmalade m=fff0c0 saddle*.7 wing=c lamp=a feel=b *tips8*.8 l=ffd080 @1,13 follow pack2-4 | It comes to the lamp. When the lamp is out it brings one.
Blotting Paper | 1.2-1.9 Flamingo m=2a3a8a marble6*.8 wing=a rough.95 @15,2 pack3-6 | If one holds it up to the mirror one can read what was said.
Great Aunt Vera | 3-4.4 Lilac m=e8d0f0 lace5*.9 wing=b ruff=a ruff1.6 streamer=a crown=a @6,14,7 follow rare | Lavender water, and a kiss with whiskers in it.
Ash Wednesday | 1.6-2.4 Ash m=f0f0f0 fade*.6 wing=a rough.95 film.3 @20,8 pack3-6 | It used to be a letter. I burnt it myself. I had thought it was a private matter.
Spotted Dick | 1.2-1.8 Custard m=2a1a10 spot11*1 wing=a @4,24 pack3-6 | With custard.
Lightshade | 1.6-2.6 Peach m=8a3a5a line10*.6 wing=d film.7 clear.6 lamp=a *hem*.9 l=ffc8a0 @6,2,21 pack2-5 | It had gone to the bulb, and it had liked it, and it had stayed.
Glaucous | 1.4-2.2 Verdigris m=e8f0e0 moire6*.7 wing=c feel=b @5,24,17 | I looked it up. It means the colour of a plum before one has touched it.
The Grey Raincoat | 1.8-2.6 Pewter m=1a1a1a chevron6*.8 wing=a wing=a rough.5 @13,1,18 nosy | It has been behind me since the station. It has a newspaper with two holes in it. It is all holes, to be fair.
Persian Rug | 2.2-3.4 Brick m=3a5a8a damask5*1.1 wing=b tassel1 ruff=a @7,14,1 rare | There is one mistake in the pattern, on purpose. I have been over it with a glass. It is the third foot.
Hawk | 2.6-3.8 Rust m=1a1008 streak7*.8 wing=c wing1.2 g1.2 tongue1.6 @24,17,13 bold | Stands still in the air in front of one's face, humming, and drinks one's tea.`).map(l => l.replace(' veins9 ', ' ').replace(' tongue1 ', ' ').replace(' tassel1 ', ' ')),
  bat: L(`
Gamp | 1.4-2.2 Soot m=8a8a98 ear=a wing=b fade*.6 @0,13,1 pack3-6 common | Hangs up in the hall, dripping, until it is wanted. When it is wanted it is not there.
Pocket Handkerchief | .8-1.3 Linen m=3060a0 gingham8*.9 ear=c wing=a @11,16,14 shoal10-18 | One up each of my sleeves. I had not put them there.
Leather Bookmark | 1.2-1.8 Brick m=f0d080 stitch10*.8 ear=a wing=a leaf=a @15 pack3-7 | It has lost my place on purpose.
Opera Cloak | 2.4-3.6 Night m=c02840 fade*.6 ear=b wing=c wing1.3 film.4 @21,7,18 bold rare | He sweeps in. He sweeps out. That is the whole of the part, but he does do it well.
Coal Bat | 1.4-2.2 Coal m=4a4a60 wart18*.8 ear=c wing=a rough.6 @3,10 pack4-8 | One puts one's hand in the scuttle, and it is all of them.
Rusty Hinge | 1.6-2.4 Rust m=2a1408 crackle8*.8 ear=a wing=b tail=a @13,0,12 sings pack2-4 | It is not the door. I have oiled the door.
Chimney Cowl | 2-3 Slate m=c8b8a0 ear=b ear1.4 wing=b tail=a rough.7 @20,10 high pack2-5 | Turns to face the wind, all of them together, a moment before there is any.
Vicar's Wife | 1.6-2.2 Heather m=f8f0e0 tartan6*.7 ear=a wing=a fur=a @8,4 nosy | She has heard. She does not wish to say what. She comes and hangs over one until one asks.
Belfry | 2.2-3.2 Verdigris m=f0d890 ear=c ear1.5 wing=c rough.15 thumb2=a @8,12 sings pack3-7 | They ring eight changes, and end, always, on the one that is cracked.
Night Nurse | 1.6-2.4 Milk m=c02838 patch3*.6 ear=b wing=a lamp=a *tips6*.8 @6,9 follow | Are we comfortable?
Boot Polish | 1.4-2 Tar rough.04 film.3 ear=a wing=a @11,1 pack2-5 | One can see one's face in it. It is upside down, and it has got nicer ears.
Fruit Drop | .9-1.4 Rhubarb m=fff0f0 fade*.5 ear=c wing=a clear.5 fur=b @5,24,4 shoal10-20 | One grape each, held in both hands.
Radio Ears | 1.6-2.4 Custard m=4a2a10 ear=b ear2 wing=a leaf=a *rings6*.5 @21,15 | It can hear one's watch. It can hear what time one's watch thinks it is.
Bin Liner | 1.8-2.6 Anthracite m=6a7080 crumple9*1 ear=c wing=b rough.06 film.4 @13,4,19 thief pack2-4 | Thursdays.
Velvet Glove | 1.4-2 Wine m=f0c8d8 ear=a wing=c thumb2=a silk20 @7,21 bites | There is a hand in it.
Cough Mixture | 1.2-1.8 Plum m=e8e0c0 ear=b wing=a glaze*.3 rough.1 @9,6,18 pack2-5 | One spoonful, at bedtime. It takes the spoon as well.
Ice House Bat | 1.6-2.4 Frost m=4a80b0 net9*.5 ear=c wing=c film.8 clear.6 @22 high pack3-6 | They hang in a row among the icicles, and one of the icicles sneezes.
Vampire, Retired | 2-3 Damson m=e8d8c8 ear=b wing=b tail=a hem.1 @18,8 rare | Beetroot. The doctor was quite firm about it.
Kite Tail | 1.3-1.9 Sky m=f0c030 patch5*1 ear=a wing=a tail=a tail1.8 @23,24 high pack2-5 | It is somebody's. There is a bit of string still on it, going up into the dark, and it is tight.
Bagpipe | 2-2.8 Moss m=c83020 tartan5*1.1 ear=c wing=b g1.4 @7,24 sings rare | It is a noble instrument, in the open air, at a distance of about four miles.
Paper Dart | 1-1.5 Linen m=2a4a9a line10*.7 ear=a ear.6 wing=a wing1.3 tail=a @6,15,23 bold shoal10-16 | Someone at the back is going to get detention.
Fly by Night | 1.6-2.4 Navy m=f0f0c0 freckle16*.9 ear=b wing=c *stars18*.8 @24,13,14 pack3-7 common | With the rent.
Mudlark | 1.4-2.2 Peat m=a88a60 ear=c wing=a silt.6 wart14*.9 @9,17 thief pack2-5 | Two clay pipes and somebody's teeth. It wanted ten pins for the lot.
Old Leather Armchair | 2.4-3.4 Tobacco m=e0b070 crackle9*.8 ear=b wing=b g1.5 rough.3 @20,15 asleep | It has got wings. They are called that.
Bishop Upside Down | 1.8-2.6 Iris m=f0e0a0 rosette6*.7 ear=a wing=b leaf=a leaf1.5 thumb2=a @8 pairs | If one stands on one's head to talk to him, he turns the right way up, and one feels a fool.
Swimming Costume | 1.2-1.8 Navy m=ffffff band*1.1 ear=c wing=a clear.3 @9 bold pack3-6 | They go in off the taps. One of them always says that it is lovely once one is in.`),
  owl: L(`
Barn Dance | 1.8-2.8 Honey m=ffffff disc=a wing=a tail=a tuft=a @7,24 pairs | They take their partners. I was a partner. I was put back very gently.
Schoolmaster | 2-3 Tweed m=f0e8d0 disc=b wing=b line9*.6 eyelit.6 @15,6 bold | He is not angry. He is disappointed.
Wiseacre | 1.6-2.4 Peat m=e8d8b0 disc=a tuft=a tuft1.4 freckle14*.8 @14,24 nosy | Knows everything, and can spell some of it.
Snowdrift | 2.4-3.6 Milk m=8a98a8 freckle16*.5 disc=a wing=b tail=b film.3 rough.95 @22,0 rare | It was a heap of snow. Then the heap of snow had its eyes open.
Tawny Port | 1.8-2.6 Wine m=e8c8a0 band*.6 disc=b wing=a @18,4 | After dinner. To the left. He does not like to see it stop.
The Night Porter | 2.6-3.8 Night m=c8a050 disc=b wing=b tuft=a *marks5*.5 l=ffe0a0 @1,12,13 guard | Which floor? There is not a floor of that name, sir. He did take me, however.
Long-eared Listener | 1.8-2.6 Ginger m=f8f0e0 disc=a tuft=a tuft2 wing=b tail=a @19,21,24 still | At the back of the stalls, with a score on his knee.
Moth-eaten | 1.8-2.6 Ash m=c8a878 patch5*.9 disc=b wing=b rough.95 plume14*.7 @14,11 sulk | He was very fine once. He was under a dome.
Barn Owl's Ghost | 2.2-3.2 Pearl m=ffffff disc=a disc1.2 wing=b tail=b streamer=a film.6 clear.6 *veins*.4 @8,24,13 rare high | It makes no sound at all. I do not mean that it is quiet. My own engine stopped making one.
Screech | 1.4-2 Rust m=1a1008 streak8*.8 disc=b wing=a tuft=a @20,10,3 bold bites | I have answered it once. It was for me.
Cushion with an Owl on | 1.6-2.2 Mint m=8a3a4a stitch9*1.1 disc=a tail=a wing=a wing.8 g1.3 quilt12*.5 @7,16,6 asleep pack2-3 | From the Parish sale. There is a zip up the back.
Eagle Eye | 2.8-4.4 Brass m=2a1a08 band*.8 disc=b wing=b wing1.2 eyering @7,15,24 hunt | He picked my hat off at sixty yards. He has got a row of them.
Woodcut | 2-2.8 Bone m=100c08 line16*1.2 disc=a wing=b tail=b @15,2 | All lines. One of an edition of two hundred. He is a little cross about the other hundred and ninety-nine.
Soot Owl | 2-3 Coal m=ff8030 disc=b wing=a eyelit1 *belly*.5 l=ff8030 @20,3,10 pairs | Two red eyes up the chimney. I put another log on, and there were four.
Little Owl, Large | 4-6 Tobacco m=f0e0c0 spot10*.8 disc=a wing=b tail=a tuft=a g1.1 @24,8,12 rare giant hunt | I had it down as a Little Owl. I had the scale of the drawing wrong.
Mother Superior | 2.6-3.6 Magpie m=ffffff saddle*1 disc=a wing=b tail=a rough.9 @8 bluff | She does not say anything. I have been carrying it about ever since.
Peacock Owl | 2-3 Teal m=f0c040 eyes6*1 disc=a wing=a tail=b tail1.5 streamer=a film1 @7,5,24 rare | He has eyes in the back of his head, and all down his back, and all down his tail, and he was asleep.
Clock Tower | 2.6-3.6 Verdigris m=f8f0d0 ring4*.9 disc=b disc1.2 wing=b eyelit.8 @12,8 sings | Twelve hoots. I made it twenty past four.
Post Early | 1.8-2.6 Poppy m=f8f0e0 stitch6*.8 disc=b wing=a carry @1,15,14 follow | It has a letter for me. It will not give it to me. It says I have to be in.
Winter Wren's Uncle | 1.4-2 Terracotta m=f0d8b0 mackerel8*.8 disc=a wing=a tail=a tail.7 @24,17,14 nosy pairs | Mine, he claims. On my mother's side. He knew a surprising amount about the business with the piano.
Velvet Curtain | 2.4-3.4 Blood m=f0c050 streak8*.7 disc=b wing=b streamer=a wrinkle14*.8 @21 roof | When it opens there is another one behind it.
Frostbite | 1.8-2.6 Arctic m=ffffff net8*.6 disc=b wing=a tuft=a film.7 rough.1 facet12*.6 @22,0,5 hunt | It is all right when it does not hurt. That is when it is not all right.
Whose Coat | 2.2-3 Dove m=6a5a50 tartan6*.8 disc=a wing=b tail=b @1,14 follow | It asks whose, and whose, and whose. I looked in the collar. It is mine.`).map(l => l.replace(' eyering ', ' eyering1 ')),
  fly: L(`
Window Pane | 1.2-2 Seaglass m=ffffff wing=a tail=a clear.9 glass2 film1 @5,9,2 pack3-6 common | It has been trying to get out of the window for forty years. The window is painted on.
Stained Glass | 1.8-2.8 Iris m=f0c040 net7*1.2 wing=b tail=b film.8 clear.7 *veins*.5 @8 pack2-5 | A saint in each wing. When it flies through the light, there are people on the wall.
Darning Needle | 1.8-2.6 Pewter m=4060c0 wing=c tail=b tail1.6 rough.06 @16,24 bold | It sews up the mouths of children who tell lies. I got out of the car and I walked up and down and I told the truth for an hour.
Bluebottle | .8-1.3 Cobalt m=b0f0ff wing=a wing.8 tail=c film.7 rough.05 g1.3 @4,9,18 shoal14-24 common | It has been at the ham. It has been at my ham.
Chandelier Drop | 1.2-1.8 Pearl m=ffffff facet8*1 wing=a tail=b lamp=a film1 clear.8 *tips7*.7 @7,21 pack4-8 | Tinkles when it turns.
Biplane | 1.8-2.6 Custard m=c03020 stitch10*.6 wing=b wing1.2 tail=c horn=a @14,23,24 bold pack3-5 | Loops the loop, falls off the top of it, and says that it meant to.
Greenhouse Effect | 1.2-2 Leaf m=f8f0b0 wing=c tail=a film.5 hair=a @5,24 pack3-6 common | It gets warmer when they are in.
Kaleidoscope | 1.4-2 Flamingo m=40c0c0 dice9*1 wing=b tail=a film1 clear.6 @23,8,5 pack2-5 | Give it a quarter turn. No, now it has gone. It will never be that again.
Obituary | 1.4-2.2 Ink m=e8e8e8 news7*.9 wing=c tail=b rough.5 @15,18,13 follow | It is very well written. I have asked it to take out the bit about the piano.
Fairy, Allegedly | .8-1.2 Lilac m=ffffff wing=b film1 clear.8 lamp=a *belly*1.2 l=f0d0ff @24,17,6 shoal10-18 | I photographed them at the bottom of the garden. I am told one can see the hatpins.
Pilot Light | .7-1.1 Teal l=60a0ff wing=a tail=c *tips6*2 @10,20,4 shoal12-20 | Small, and blue, and never quite out.
Lace Wing | 1.2-1.8 Mint m=ffffff lace8*1 wing=c tail=a film.8 clear.7 @16,5 pack3-7 | Made by hand. Seven years, and she went blind, and it is a fly.
Spectacle | 1.4-2 Tobacco m=e0e8f0 ring3*.8 wing=a eye1.6 rough.06 @15,2 nosy | It has found mine. It is wearing them. I cannot see what else it has done.
Engine Driver | 1.6-2.4 Moss m=f0d060 barber8*.6 wing=b tail=c horn=a lamp=a lamp1.3 @23,13,10 pack2-4 parade | All stations.
Swat | 1.8-2.6 Anthracite m=f02020 net10*.9 wing=c tail=c hair=a @4,11 hunt | It has turned the tables. It has got one with a long handle.
Bubble Pipe | 1-1.6 Opal m=ffffff wing=a clear.95 glass2 film1 g1.4 tail=c @9,6,23 pack4-8 | Do not touch. I touched it.
Ballpoint | 1.2-1.8 Navy m=f0f0f0 fade*.5 wing=a tail=b tail1.3 rough.08 @15,6,1 pack2-5 | It ran out half way through my sig
Hoverfly of the Yard | 1.4-2 Tweed m=f0c040 band*.8 wing=a wing=a tail=a @1,13,0 nosy | It would like to ask a few questions. Where was I on the night of. It did not say of what. I have not slept.
Amber Alert | 1.4-2 Honey m=3a1a08 wing=b tail=b clear.7 film.5 *veins*.6 @14,20,8 still | It has been stopped at the lights for forty million years.
Ice Skate | 1.2-1.8 Frost m=ff6080 streak8*.5 wing=c tail=b film.7 rough.04 @22,9 bold pack2-5 | A figure of eight. A figure of nine. It got ambitious.
Dust Mote | .5-.9 Pearl m=fff0c0 wing=a hair=a fur16*1 film.4 @14,19,15 shoal18-30 common | One sees them when the light comes in. When the light goes one can still see them.
Demoiselle | 1.8-2.6 Petrol m=40e0c0 fade*.6 wing=b tail=b tail1.4 film1 rough.05 @24,9,5 pairs | She rests on the end of one's rod. She knows perfectly well that it is the end of one's rod.
Moustache | 1.2-1.7 Tar m=f0e0d0 wing=c hair=a hair1.8 tail=a @7,21 pack2-3 | Waxed.
Gnat King | 1.6-2.4 Night m=f0d060 wing=a crown1 horn=a lamp=a *stars12*.6 @18,9,24 sings rare | He has a very smooth voice, and one would forgive him nearly anything, except the biting.
Hinge and Bracket | 1.4-2 Brass m=2a1a08 wing=c tail=c horn=a rough.08 @2,11,1 pairs | They have lodged together for years.
Wasp Waist | 1.6-2.4 Lemon m=100c08 band*1.2 wing=a tail=b tail1.2 rough.08 @24,4,14 bites pack2-4 | Eighteen inches. She cannot sit down in it.`).map(l => l.replace('my sig\n', 'my sig').replace(' crown1 ', ' ')),
  lantern: L(`
Paper Moon | 1.8-3 Milk m=c8b890 crackle5*.4 shade=a rim=a *belly*1 l=fff0c8 @24,6,23 high pack1-2 | It is hung up on a nail. I have seen the nail. It made no difference, I still got out and looked at it.
Jack Without | 1.6-2.4 Marmalade m=2a1a08 shade=b rib8*1.1 *windows3*1.6 l=ffb040 @13,24,17 bold pack2-4 | He has cut the face himself, from the inside, without a mirror. He has done his best.
Stop Light | 1.4-2.2 Poppy m=f0c040 china5*.6 shade=c bow=a *veins*.9 l=ff4030 @13,3,19 follow pack3-6 | Stop. It is all it knows. I stop. It is pleased, and it stops too, and there we both are.
Kitchen Shade | 1.6-2.4 Mint m=ffffff gingham6*.9 shade=d *hem*1.2 l=fff0b0 @4,1,10 pack2-3 | There is a string. One pulls the string, and it says ow.
Ballroom Blitz | 1.8-2.6 Honey m=ffffff facet9*1 shade=a wing=a film1 rough.05 *stars14*1.1 l=ffe8b0 @7,21 rare | It has got little mirrors on. It goes round. I went round.
Night Watchman | 1.8-2.6 Soot m=8a8a90 shade=c grain30*.6 *windows4*1.2 l=ffd080 @0,1,12 guard | Two o'clock and all is well. Three o'clock. Four o'clock. He is not saying it any more.
Chinese Whisper | 1.2-1.8 Rose m=8a2a50 damask7*.7 shade=a rim=c bow=a *veins*.6 l=ffb0c0 @2,16 pack4-8 common | Send reinforcements. Lend it four pennies. Friend, it is raining newts.
Morgue Lamp | 1.8-2.6 Arctic m=5a7a8a shade=d *belly*1.3 l=b0e8ff rough.5 @22,8,18 still | It is not a friendly light. It is, however, very good for seeing exactly what one has got.
Gin and Lantern | 1.4-2 Seaglass m=ffffff shade=b clear.9 glass2 film.7 *rings6*.8 l=c0fff0 @18,9 pack2-5 | Goes the same way home every night. Not along it. Across it.
Beacon | 2.4-3.4 Rust m=1a0a04 shade=c wing=a *lines8*1.6 l=ff8a30 @20,14,0 high | The Armada has been sighted. It lights up. A long way off another one does. It has been wrong eleven times.
Hatbox | 1.6-2.2 Lilac m=ffffff barber9*1 shade=d bow=a bow1.5 *hem*.6 @6,16,14 pack2-3 | There is a hat in it, and the hat is lit.
Lamp Oil | 1.4-2 Olive m=f0e0a0 shade=c clear.6 rough.05 *belly*.8 l=ffe080 @3,18,11 pack2-4 | Low. It has been low since I was a boy.
Bedside Manner | 1.4-2 Peach m=fff0e0 line8*.5 shade=d film.3 *belly*1.1 l=ffd8b0 @6,9 asleep pack1-2 | It turns itself down. It stays till one is off. I have heard it breathing, after.
Skull | 1.6-2.4 Bone m=2a2018 crackle6*.6 shade=b *windows2*1.3 l=ffe8c0 rough.6 @8,12,18 bluff | Alas. He goes on at some length. I knew him, he says, and it is me that he means.
Fishing Float | 1-1.6 Poppy m=ffffff saddle*1.2 shade=a rough.05 *tips4*.6 @9,24 pack3-7 | If it goes under, strike.
Wedding March | 1.6-2.4 Pearl m=f8e8d8 lace7*1 shade=a bow=a wing=a *veins*.5 @8,7 parade pack4-8 | They come in pairs down the aisle, and there is one over.
Storm in a Teacup | 1.4-2 Storm m=ffffff china6*.8 shade=b *veins*1.4 l=c0d0ff film.4 @4,22 sulk | One can hear it, if one puts one's ear to it. Do not put one's ear to it.
Coal Gas | 1.4-2.2 Anthracite l=90ffb0 marble4*.7 shade=c clear.5 *belly*1.4 @3,11,10 follow pack2-4 | They come and stand round. One feels a little sleepy. They are very sympathetic.
Library Ticket | 1.4-2 Leaf m=f0d880 shade=d *hem*1.4 l=d0ffb0 rough.1 @15 guard pack2-3 | Shh.
Turnip | 1.6-2.2 Bone m=8a4a8a fade*1 shade=b wart16*.6 *windows3*1.2 l=ffc060 silt.3 @24,17,18 pack2-5 | Before there were pumpkins there were these. They were better at it. One wakes up and there is a turnip.
Sky Lantern | 1.6-2.4 Ember m=f8d8a0 shade=a shade1x1x1.3 *belly*1.5 l=ff9a40 film.3 @14,7,24 high pack5-9 | One writes a wish on it. I have read a good few of the wishes. We are none of us very original.
Green Room | 1.6-2.4 Moss m=f0d060 damask5*.7 shade=c *hem*1 l=b0ff90 @21,5 pack2-3 | You were marvellous, darling. It was not referring to me. There was nobody else there.
Interrogator | 1.8-2.4 Pewter m=101010 shade=d shade1.2 rough.08 *belly*2 l=ffffff @13,19,11 bold guard | It only wants to know where I was.
Lighthouse Keeper's Lunch | 2.2-3.2 Milk m=c02020 band*1.3 shade=c wing=a *rings4*1.6 l=fff8d8 @9,0 rare | Goes round once every nine seconds. The lunch goes round with it, on a wire.
Birthday | 1.4-2 Custard m=e85090 spot8*.9 shade=a bow=a *tips9*1.4 l=ffe090 @23,6,4 pack3-6 | One is asked to blow. It has got two hundred and eleven on.
Poacher's Moon | 1.6-2.4 Tweed m=c8a070 shade=c *windows2*.7 l=ffe0a0 rough.7 @24,13 thief shy pack1-2 | Opens a crack, and shows one the thing that it has got in its coat.`),
  bird: L(`
Paperweight Wader | 1.8-2.8 Slate m=e8e0d0 fade*.5 beak=a tail=a @9,24 pack3-8 common | Stands in the shallows on one leg. The other one is a pencil.
Flamingo, Lawn | 2-3 Flamingo m=2a1010 fade*.4 beak=b tail=b rough.3 @24 pack4-10 | They come in packs of six. One pushes the leg into the grass. I did not push these in.
Parson's Nose | 1.6-2.4 Peach m=6a2a18 tail=c crest=a wattle=a @8,4 pack2-5 | He turned round, during the blessing, and bowed the other way.
Boardroom Rook | 1.6-2.4 Soot m=8a90b0 beak=c tail=a rough.1 film.5 @15,24,12 pack5-9 | All those against? One of them put a foot up. He was not at the next one.
Coat Hanger | 1.8-2.6 Marrow m=2a1a10 wood5*.8 beak=d crest=c crest1.3 tail=d @14,16 pack3-6 | They get in the wardrobe two at a time, and by the morning there are nine.
Spoonbill Service | 1.8-2.6 Pewter m=ffffff beak=d beak1.3 tail=a rough.05 film.3 @4,7 pack4-8 | Apostle. There are twelve. There ought to be thirteen, and nobody will talk about it.
Cancan | 2-2.8 Poppy m=ffffff lace6*.9 beak=a tail=b tail1.7 crest=b @7,21 pack6-10 bold | They all kick. The one on the end kicks a little after.
Weathercock | 2.2-3.2 Brass m=2a1a08 beak=c crest=a crest1.5 wattle=a tail=c tail1.4 rough.08 @14,0,20 sings | He points at where the trouble is coming from. He was pointing at me.
Dusty Miller | 1.6-2.4 Ash m=ffffff fade*.6 beak=b tail=d rough.95 silt.5 @19,14,4 pack3-6 | Four and twenty of them, and no pie in sight. They look about, though.
Lady Bracknell | 2.4-3.4 Damson m=f0d0e0 damask6*.8 beak=c crest=c crest1.8 tail=b wattle=a @7,2,21 bluff rare | I had mislaid my umbrella. She made it sound as though there were two.
Quill | 1.4-2 Milk m=20284a streak6*.8 beak=a tail=d tail1.5 crest=c @15,6 pack2-5 | It has written something in the dust. It says, WREN. Then it says, SIX OUT OF TEN.
Hot Coals | 1.6-2.4 Coal m=ff7030 beak=c tail=a *veins*1.1 l=ff7a30 @20,10 bold pack3-5 | It walks up and down on them. I asked it whether it hurt. It said that it was a matter of attitude, and its feet were on fire.
Icing | 1.6-2.2 Frost m=ff90b0 beak=b crest=b tail=c film.5 rough.1 @22,4 pack3-7 | Piped.
Umbrella Bird | 1.8-2.6 Night m=5a70a0 beak=c crest=b crest2 tail=a @0,13,1 pack2-4 | Puts it up indoors. That is bad luck, for whoever is next to it.
Crane | 3.4-5 Custard m=101010 band*.7 beak=a beak1.3 tail=a crest=a rib10*.7 @3,10,12 rare | It lifted the back of the car, very smoothly, and set it down facing the other way, and gave me a chit.
Dodo's Solicitor | 2-2.8 Dove m=6a5a4a beak=c beak1.2 tail=b wattle=a g1.3 @15,1 follow | It is about the estate.
Peg Leg | 1.8-2.6 Teal m=f0d040 beak=d tail=a crest=a spur2=a @9,18,11 bold thief | He has got a parrot on his shoulder. He is a parrot. It gets quite small.
Marigold | 1.4-2 Marmalade m=ffffff beak=b tail=c film.4 rough.15 @4,9 pack2-5 | She does the washing up. She does it with a look.
Mourning Dove | 1.4-2 Pewter m=1a1a1a lace8*.7 beak=c beak.7 tail=a tail1.3 @8 pack3-6 sings | Oh dear, oh dear, oh dear, oh.
Secretary | 2-2.8 Ash m=1a1a22 saddle*.9 beak=c crest=c crest1.4 tail=a @15,12 bold | It takes this down.
Turkey Carpet | 2-3 Blood m=3a5a9a damask5*1.1 beak=b wattle=a wattle1.5 tail=b tail1.5 @2,7,20 pack2-4 | Christmas is coming. It is the only one of us who is not looking forward to it.
Tickle | 1.2-1.8 Lilac m=ffffff beak=d tail=d tail1.8 crest=c plume16*1 @6,16,23 nosy pack2-4 | It found the back of my neck through a pressure suit.
Compass Needle | 1.8-2.6 Copper m=c02020 fade*.9 beak=a beak1.4 tail=a rough.06 @13,0 parade pack5-9 | They all face north. When they all face you it is time to look behind you, which is north.
Shuttlecock | 1.2-1.8 Linen m=c03030 beak=b beak.8 tail=b tail1.6 g1.2 @23,24 bold pack3-7 | Love, fifteen.
Umpire's Stork | 2.6-3.8 Milk m=101010 beak=a tail=a tail.8 crest=c rough.6 @6,24 parade pack2-4 | It has got something in a cloth. It looked at the number on my door and shook its head.
Ostrich Policy | 2.8-4 Tar m=f0e8e0 beak=b tail=b tail1.6 crest=a silt.3 @11,17,3 sulk pack2-3 | If it cannot see one then it does not have to think about one. I have found that it works very well.
Last of the Port | 1.8-2.6 Wine m=e8d0a0 beak=c wattle=a tail=c glaze*.3 rough.08 @18 pack2-4 | Unsteady.`),
};
