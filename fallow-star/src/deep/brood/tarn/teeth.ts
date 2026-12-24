import type { Sheet } from '../census';
const L = (s: string) => s.trim().split('\n');
export const TEETH: Sheet = {
  angler: L(`
Widow's Lantern | 2.6-4 Soot m=fc6 marble3*.6 wart16*1 crest=a *tips6*.8 l=fc8 @5,13,8 | In the window, in case he comes home. He has not. You might do.
Coal Mrs. Undertow | 3-5 Plum marble3*.5 wart16*1.4 crest=a @10,5,16 | Will you not come in.
Pudding | 1.4-2.2 Rhubarb m=832 spot9*.8 bead22*.8 g1.2 t1.3 tail=b dorsal=b @18,3 harmless nosy | Boiled in a cloth.
Night Porter | 2.4-4 Navy m=fd8 line6*.5 horn=a l=fe9 @9,2,13 | Shows you up. You do not come down.
Tar Baby's Mother | 4-6.4 Tar wart12*1.3 u.6,2 tooth1.6 l=8f6 @16,11 bold | You touched something. That was her.
Reading Lamp | 1.4-2.4 Bottle m=fc6 lure1.5 g.8 l=ffd @9,21,4 harmless | One more chapter.
Fisher of Men | 5-8 Hymnal m=fd6 rosette4*.7 plate14*1 horn=a tooth1.4 lure1.6 l=fd6 @8,10,7 | It says so on the wall of his chapel.
Will-o'-the-Wick | 1.2-2 Night *stars8*.8 glass1 clear.7 l=7ff @4,15,13 pack2-4 | Follow it and you will find out where the bog is.
Grandmother What | 4.4-7 Moth tooth=b tooth1.8 wrinkle14*1.2 crest=a l=fca @23,13 | Big teeth. We asked. She told us.
Gin Palace | 3-4.6 Wine m=fc6 lace5*.8 *marks9*1 film.4 l=fd8 @21,3,16 | Mirrors, brass, singing, and nobody leaves on his feet.
Honest Broker | 2-3.2 Brass rosette5*.5 glaze*.4 g1.3 l=fe9 @20,9 nosy | Takes ten per cent, beginning with the hand.
Wreckers' Light | 3.4-5.4 Slate wart14*1 silt.4 l=fff lure1.8 @12,1,10 | Every rock in the county has one of these behind it.
Mole Catcher's Boy | 1.8-3 Peat wrinkle20*1 beard=a eye.5 l=cf6 @6,13 | Sits by the hole.
Bulb | 1-1.6 Candle glass2 clear.9 film.4 silk10 l=ffd lure1.4 g1.3 t1.3 l1.3 @4,15,19 shoal10-20 harmless | Forty watts. Goes when you need it.
Old Tom Tun | 4-6 Gravy m=fd8 marble3*.6 g1.6 t1.4 l1.6 @7,20 asleep | Eleven thousand gallons, and he is the only one who knows of what.
Bad Tooth | 2-3.4 Bone tooth=a tooth2 wart18*.8 l=f66 @16,8 bold | It hurts him as well.
Cat's Eye | 1.4-2.2 Olive m=ff8 tiger7*.8 slit.35 eyelit1.4 l=ff8 @17,13 pack2-4 | Two lights in the grass, and then neither.
Lady with the Lamp | 3-4.8 Milk m=c33 lace6*.5 l=fd9 lure1.6 film.4 @7,5,22 | She will make you comfortable.
Chestnut Seller | 2-3.4 Cinder *veins*1 wart16*1 horn=a l=f83 @3,19,20 | Hot, she says. Hot, hot, hot.
Vicar of Fathom | 3-5 Ebony m=fff fade*.6 wrinkle22*.8 l=eff @8,2,10 | Do come in. We are rather few.
Boot Cupboard | 2.6-4.4 Tobacco patch4*.6 u.5,2 beard=a l=da6 @13,9,23 trap | Everything you ever lost in the dark, with a mouth.
Star Turn | 1.6-2.6 Iris *stars18*1.2 film.6 dorsal=b l=ff6 lure1.5 @21,15 bluff | Follow that.
Cold Caller | 2.4-3.8 Frost m=246 *row10*.8 l=9ff @22,7,16 | Is this a good moment?
Second Sight | 2.8-4.4 Damson eye2 eye1.6 eyes4*.9 eyelit1 l=d8f @16,5 nosy | Saw you coming.
Harbour Master | 6-9 Petrol m=5fe marble3*.7 tooth=b horn=a *lines7*.8 l=6fd @11,16,5 rare | All the lights of a small port. No port.
The End of the Pier | 8-13 Coal wart10*1.4 u.6,1.5 tooth=b tooth1.5 *marks12*1.1 lure1.4 l=fc6 @23,16,11 swallow rare | You could see it from miles off. That was the idea.`).map(l => l.replace(' eye2 ', ' ').replace('Coal Mrs. Undertow', 'Mrs. Undertow')),
  shark: L(`
Bailiff | 4-6.5 Slate saddle*.4 shagreen60*.6 slit.35 @1,12,2 common | Comes for the furniture.
Mr. Cutlery | 3-5 Pewter stitch7*.6 plate8*1 saw=a dorsal=c tail=e @9,20 | From the outside in.
Solicitor's Clerk | 2.4-3.6 Magpie fade*.8 beard=a g.8 @2,21 follow | Has some papers. You had better sit down.
Hammer of the North | 5-8 Anthracite hammer=a wrinkle30*.4 dorsal=a @14,12 pack3-5 | Everything looks to him like a nail.
Wobbegong Sofa | 3.4-5.4 Tobacco patch4*.9 maze5*.5 tassel=a tassel1.6 g1.5 t.6 l.6 @18,9 trap | Overstuffed. Do not sit.
Brass Monkey | 2-3 Brass m=246 ring10*.5 glaze*.3 rough.16 @22,7 pack2-4 | It is cold enough.
Greenland Widow | 7-11 Ash wrinkle22*1 marble3*.5 s1.1 dorsal=b eye.6 @7,22,10 harmless asleep | Four hundred years old and no reason to hurry now.
Thresher | 5-8 Copper m=fe9 fade*.7 tail=f tail2.2 g.8 @6,14 bold | You hear the tail afterwards.
Saw Mill | 5-7.6 Tweed wood4*.8 saw=a saw1.6 g1.2 t.8 @12,17,20 | Planks, while you wait.
Tiger of Tooting | 4.4-7 Marmalade tiger9*1 dorsal=a @17,18 | Burning bright-ish.
Pale Rider | 6-9 Milk fade*.3 eyelit1 *belly*.5 g.8 @16,7,23 bold solo | And hell followed. At a distance, out of respect.
Goblin Aunt | 3-5 Rose horn=a horn1.5 tooth1.5 wrinkle26*.7 eye.5 @5,16,13 | Her teeth come out to meet you. The rest of her stays seated.
Six-Gill Sexton | 6-9.5 Peat m=9f6 *lines3*.4 g1.2 eyelit1.2 @8,10,16 | Digs after dark. Fills in after.
Cookie Cutter | .8-1.3 Tar *belly*1.4 g1.1 tooth1.6 @15,16 shoal10-18 hunt | Neat round holes, five centimetres across, in the hull. Eleven so far.
Sandpaper Sam | 2.6-4 Biscuit shagreen30*1.6 freckle12*.6 @0,1 harmless low | Rubs along with everyone.
Bishop's Mitre | 3-4.6 Iris m=f6d rosette6*.7 horn=b dorsal=c @2,8 guard | Confirms you.
Zebra Crossing | 2.4-3.6 Magpie ring12*1 tail=a @0,14 harmless pack2-4 nosy | Wait until everything has stopped.
Milkman | 2.8-4.2 Dairy m=2f5 saddle*.4 rough.15 glaze*.3 @14,0,22 harmless | Every door, before light, whistling.
Electric Company | 3.6-5.6 Night m=7df *veins*1.3 net5*.4 @15,16 bold | Final reminder.
Carpet Bag | 3-4.6 Wine m=fc6 maze4*.9 knit20*.8 g1.4 beard=a @9,1,20 asleep | Left at the station in 1911 with something ticking in it.
Bride's Father | 4-6 Hymnal m=fff saddle*.5 dorsal=a tooth=b @18,8 guard | And what are your prospects?
Razor Gang | 2-3 Soot line3*.6 g.7 s1.3 dorsal=c @20,21,3 pack4-6 bold | Five of them. You notice the fifth last.
Frilled Lady | 4-6.4 Damson horn=a wrinkle18*.8 s1.6 g.6 tail=e *hem*.5 slit.3 @5,16,7 | Late of the Paris opera. Very late.
Basker | 11-17 Sage m=7a7 marble4*.6 g1.2 tooth.4 @14,17 harmless pairs rare | Mouth like a church door, and nothing in it but light.
Pike-Staff | 4-6 Bone s1.5 g.6 thorn1 line2*.6 @12,1 hunt | Plain as a.
Nurse | 3-4.4 Linen m=c12 fade*.3 rough.6 beard=a @13,18 follow harmless | This will not hurt.
Rust Bucket | 5-7 Rust m=4a8 marble2*.9 plate10*1.3 u.3,2 silt.3 @1,8,12 | Failed its inspection. Ate the inspector.
Megrim | 12-19 Storm m=eee streak3*.6 wrinkle16*.7 tooth=b g1.1 @11,16,10 swallow rare | The low mood that comes on in the late afternoon. This is what it is.`),
  maw: L(`
Nutcracker Suite | 3-4.6 Brick m=fc6 stitch8*.7 plate12*1 arm=a crest=a @1,3 | Dance of the, and then crunch.
Lord Anomal | 5-8 Petrol m=f5c lines5 eyes4*.7 arm=a crest=b tail=a @14,5 bold | Ruled the sea for thirty million years. Has not been told.
Sugar Tongs | 1.8-3 Pewter glaze*.3 rough.12 arm=b g.7 @18,9 harmless nosy | One lump. Or will it be all of them.
Tailor's Dummy | 3.4-5 Linen m=c33 stitch6*.9 knit24*.4 arm=b crest=a @9,21 follow | No head. Knows your measurements.
Paddle Steamer | 6-9 Brass m=c33 line5*.7 flap1.3 plate16*.7 *windows14*.9 @15,5 harmless | Calls at all stations to the bottom.
Toothcomb | 2-3.4 Bone brush=a barber14*.4 arm=b g.8 @17,2,6 harmless | Going through us with one.
Rag-and-Bone Man | 4-6 Tweed patch4*.8 wart16*1 gill=a silt.3 @9,20,13 thief | Any old iron.
Sir Pincer | 3-4.6 Blood m=fd6 lace6*.5 bead18*.9 arm=a crest=b crest1.5 @2,8 guard | First you must fight him. It is only polite.
Lobster Quadrille | 2.4-3.6 Coral spot7*.6 arm=a tail=a flap1.2 film.3 @18,0 pack2-4 harmless | Will you, won't you.
Vacuum | 5-8 Coal *lines9*.7 arm=a mouth1.5 wrinkle20*.8 @16,11,23 hunt bold | Nature abhors it. Quite right.
Rood Screen | 5-7.4 Tobacco wood3*.8 lace5*.8 brush=a crest=b @8,10 | Stands between you and the altar.
Dawn Raid | 3.4-5 Night m=fa6 *marks10*1 lamp=a arm=a @15,16 pack2-3 | Lamps on, all at once, from three sides.
Folding Chair | 2.4-3.8 Rubble line4*.6 arm=b flap.8 plate14*1 @1,12 bluff | Always gets one finger.
Boiled Shirt | 2.6-4 Milk m=111 saddle*.6 arm=a rough.2 @21,8 | Cannot sit. Cannot bend. Can hold a grudge.
Ice Tongs | 3.4-5 Arctic glass1 clear.6 film.5 arm=a arm1.4 @22,7 hunt | Lifts the block. Looks for the next.
Trencherman | 4-6.4 Gravy wart14*1 g1.3 gill=a mouth1.3 @3,20,6 bold | Second helpings of you.
Unlicensed Dentist | 3-4.6 Mint m=c23 spot9*.5 arm=b *tips9*.6 eyelit.8 @19,16 follow | Has the chair with him.
Grandfather Shears | 8-13 Rust m=fd8 fade*.8 plate10*1.3 arm=a arm1.5 crest=a *row12*.5 @11,10,6 swallow rare | For the big hedges.`).map(l => l.replace(' lines5 ', ' ')),
};
