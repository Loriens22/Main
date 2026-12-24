import type { Sheet } from '../census';
const L = (s: string) => s.trim().split('\n');
export const FLOOR: Sheet = {
  slug: L(`
Ballgown | 1.6-2.8 Flamingo m=fff hem=a back=b back1.3 film.5 *tips9*.6 @18,4 | Everyone else is in black.
Gas Ring | 1.4-2.2 Anthracite l=5af *tips14*1.3 back=a @3,19 pack2-5 | Blue, all round, with a hiss.
Trifling Matter | .8-1.4 Trifle spot9*.7 ear=b back=a film.4 clear.8 @0,18 pack4-8 | Sponge, jelly, custard, regret.
Bishop's Hem | 2.4-3.6 Iris m=f6d lace6*.7 hem=b hem1.3 back=c @8,2,18 | You kiss it. We drew lots.
Crown Jewels | 1.4-2.2 Wine back=c back1.3 *tips12*1 film.5 @9,21,13 rare | In a case, behind glass, at the bottom of the sea, with something sitting on them.
Bath Mat | 1.6-2.6 Mint back=b wart26*.7 @1,0,18 | Wet on both sides.
Lemon Curd | .7-1.1 Lemon m=fff clear.9 glass1 back=a @18,0,17 pack4-9 common | Home-made.
Mr. Slow | 2-3.4 Moss wrinkle16*1 silt.4 ear=a ear1.4 @6,12,17 parade pack4-6 | They are going to a meeting. They were going last year.
Feather Boa | 1.8-3 Plum m=fc9 back=a back1.7 hem=b film.4 @21,4 | Sheds.
Tallow Drip | 1.4-2.4 Candle clear.9 glass1 rough.06 back=b *veins*.5 @19 pack3-6 | Down one side and along the floor.
Dead Man's Fingers | 2-3.2 Pearl back=b back1.6 wrinkle26*.7 *tips10*.7 @13,16,23 | They all point the same way. It is worth going that way slowly.
Sea Hearse | 3.4-5 Tar m=c9f fade*.5 glaze*.3 rough.06 back=d back1.4 hem=b @7,10,8 follow | Drawn by nothing. Stops outside.
Magic Carpet Bagger | 1.8-3 Marmalade m=246 maze6*1 back=a back.8 @18,2 | Asks after your mother and takes the spoons.
Poor Man's Caviar | .5-.9 Coal m=222 bead14*1.4 glaze*.3 rough.06 back=c @20,1 pack5-10 | On toast.
Ruff | 1.6-2.6 Lace back=d back1.7 hem=b film.3 @8,2,21 | Head on a plate, so to speak.
Hot Water Bottle | 1.8-2.8 Brick m=fdc knit22*1 clear.4 back=a back.7 @23,13 follow | Knitted cover. Climbs in with you.
Acid Drop | .8-1.3 Absinthe glass2 clear.9 film.6 silk14 back=b *tips8*.8 @3,20 bites | Do not suck.
Spanish Dancer | 2.2-3.6 Poppy m=ffd hem=b hem1.8 back=a film.4 @18,14,4 bold | Takes off from the floor. You will want to stand up too.
Wet Blanket | 2.4-4 Storm wrinkle14*1.2 g1.3 hem=b back=d @13,20 sulk | It will not work, you know. It never does.
Glow Worm Willie | .7-1.2 Peat m=dfa *belly*1.4 l=df6 back=a back.6 @13,5,4 shoal10-18 | Glimmer, glimmer.
Shag Pile | 2-3 Heather back=b back1.4 rough.8 @23,9 asleep | Things live in it. It lives in something.
Sunday Hat Pin | 1-1.6 Bluebell m=fc4 ear=b ear1.5 back=c eyes6*.6 @18,21 nosy | Rests on the pew in front.
Quicksilver | 1.2-2 Pearl m=fff glaze*.2 rough.03 film1 back=d @22,7,15 pack2-5 | Break it and there are more of it.
The Upholsterer | 2.6-4 Verdigris quilt10*1.2 back=c back.9 stitch6*.6 @9,23,2 | Does chairs, sofas, the slower kind of visitor.
Lava Lamp | 1.4-2.2 Marmalade glass2 clear.9 film.3 marble2*.8 *marks5*1.1 @3,19,21 | One can lose an evening.
Mother Slipper | 3-4.6 Rose wrinkle18*.8 back=a hem=a ear=a silt.2 g1.3 @23,11 follow rare | The other one is upstairs. You do not want to be between them.`).map(l => l.replace('Magic Carpet Bagger', 'Carpetbagger').replace('Sunday Hat Pin', 'Hat in Church')),
  conch: L(`
Mr. Attic | 2-3.4 Bone m=742 shell=a wood5*.6 wrinkle22*.7 @1,2,12 | All that junk, and up four flights with it.
Spiked Helmet | 1.6-2.6 Anthracite m=fc6 shell=b glaze*.3 rough.15 @20,3 guard | Attention.
Moon Snail | 1.6-2.4 Milk shell=d *veins*.4 film.3 @22,7,14 | Rises over the next ridge if you wait.
Silver Spoon | 1.2-2 Pearl shell=c glaze*.2 rough.05 film.8 @18,9 pairs | Born with it.
Helter Skelter | 2.2-3.4 Poppy m=fff barber10*1 shell=a shell1.2 @18,21 | Threepence, mat included.
Bishop of Bath | 2-3 Iris m=f6d shell=b rosette5*.8 horn=a @8,2 | He has been in there a long time and there is steam coming out.
Kitchen Range | 2.4-3.6 Coal plate12*.8 shell=d *marks8*1 garden=a @3,19 | Something on the back ring since Tuesday.
Garden Suburb | 2.4-3.8 Leaf m=d44 garden=a garden1.4 shell=d silt.3 @17,18,12 pack2-3 | Semi-detached.
Dunce | 1-1.6 Linen m=111 shell=a shell1x1.6x1 news3*.6 @9,2 pack3-5 | Stood in the corner so long it grew.
Lighthouse Keeper | 2.6-4 Milk m=c22 band5*.9 shell=a shell1x1.5x1 *tips3*1.6 l=ffd @12,0,1 rare | Third relief this month did not come. He is not worried. He is writing something.
Conker | .7-1.1 Gravy glaze*.2 rough.05 shell=d wood4*.6 @17,1 pack5-10 | Fifty-niner.
Hunchback | 2.4-3.8 Rubble shell=b shell1.3 wart16*1 horn=a @8,10 shy | The bells, the bells.
Easter Bonnet | 1.4-2.2 Mint m=f9c n=fe6 spot9*.8 shell=c garden=a @18 nosy | Won the parade. There was one entry.
Whelk Stall | 1.4-2.2 Clay streak8*.5 shell=a wrinkle26*.6 @0,17 pack3-6 common | He could not run one.
Bolted Door | 2.4-3.6 Rust plate10*1.2 shell=d shell1.2 horn=a @13,9 guard | It was not locked against you. It was locked against that.
Tortoise and the | 2-3 Olive net6*.7 shell=d g1.2 @6,12 | Hare. It is still on the first word.
Pepper Mill | 1.4-2 Tobacco ring8*.7 shell=a glaze*.3 @18,20 | Say when.
Opera House | 4-6 Coral m=fff streak9*.4 shell=c shell1.4 film.5 *hem*.6 @2,14,21 rare | Late, over budget, and nobody would now be without it.
Turban | 1.6-2.4 Kingfisher m=f29a3f barber9*.7 shell=d film.4 @18,4 | Wound by hand, every morning, nine metres.
Bone House | 3-4.6 Bone marble3*.5 shell=b shell1.3 silt.3 horn=a *veins*.4 @23,11,8 hunt | Ex libris, ex officio, ex everybody.`),
  scallop: L(`
Best Teeth | 1-1.8 Pearl m=e77 streak9*.6 spine=a film.4 @23,9 bluff | In a glass by the bed, until the light goes off.
Rude Awakening | 1.4-2.4 Brick m=fd6 wave=b @13,1 asleep | Bang.
Boiler Door | 2-3 Rust plate10*.9 spine=a *hem*1.1 l=f73 @3,19 guard | Open it and lose your eyebrows.
Purse | .7-1.2 Rose m=fc4 lace6*.6 glaze*.3 feel=a @0,18 pack4-8 | Snap. Nothing in it but a button.
Castanet | .5-.8 Ebony m=fc6 glaze*.3 rough.08 @0,17,18 shoal10-20 sings | Olé.
Book of Hours | 1.4-2.2 Hymnal m=fd6 news3*.8 lace8*.4 @8,2 | Opens at Compline.
Clamshell Alley | 2.6-4 Moss wave=b weed=a silt.4 wrinkle14*1 @12,17,1 trap | We measured the gape with a broom. We now need a broom.
Powder Compact | .6-1 Flamingo film.6 glaze*.2 rough.05 @18,21 pack3-7 | Looks at itself, shuts itself, sighs.
Flapjack | .8-1.3 Biscuit fade*.6 wart20*.6 @0,3 pack3-6 | Heaviest thing in the sea for its size.
Trouser Press | 1.8-2.8 Tweed line9*.5 wave=b @9,1 | A crease you could cut yourself on.
Little Piano | 1.6-2.4 Magpie line14*1 spine=a glaze*.2 rough.05 @21,2 sings | Four octaves and one bite.
Eyes in the Back | 1-1.6 Smoke feel=a *hem*.9 eyes9*.5 @5,13,16 pack3-6 nosy | Two hundred of them, blue, all along the lip.
Mousetrap | 1-1.6 Biscuit wood4*.8 spine=a spine1.4 @9,13,20 trap | Longest run in the West End.
Toasted Sandwich | .9-1.4 Honey patch4*.6 fade*.5 @3 shoal10-14 | Molten in the middle.
Giant's Snuffbox | 3-4.6 Brass m=2a8 china6*.8 wave=b glaze*.3 @11,10,2 rare | A clue, we think. The dust in it is not dust.
Clapper Board | 1.2-2 Magpie band6*1 @14,4,21 pack2-4 | Scene nine, take eleven thousand.`),
  star: L(`
Compass Rose | 1.6-2.8 Hymnal m=fd6 line6*.6 arm=a *marks9*.6 @5,14,10 | Points north. All of its arms. Bless it.
Bathroom Window | 1.4-2.4 Opal net7*.6 arm=b glass1 clear.8 film.5 @22,21 | Frosted, for modesty.
Sheriff | 1.4-2.2 Brass plate14*1 arm=a gem=a glaze*.3 rough.15 @1,3 guard | This cave is not big enough.
Eleven Plus | 1.6-2.6 Coral spot8*.8 arm=c @0,18 pack2-4 | It passed. It has been insufferable.
Christmas in the Cupboard | 1.8-3 Honey m=fff gem=a *tips7*1.2 arm=a arm1.1 @9,13 rare | On top of a tree, eleven months in the dark.
Splash | 1-1.6 Kingfisher marble3*.8 arm=b film.4 @0,17 pack3-7 common | The moment after somebody fell in.
Doily | 1.2-2 Lace lace=a lace6*1 arm=c @18,8 | Under a cake that has long gone.
Black Star | 2.4-3.8 Tar *rings9*1 spine=a spine1.4 arm=d @11,16,7 hunt | Gives out less light than none.
Hand of Friendship | 1.8-2.8 Peach wrinkle24*.8 arm=a arm1.1 @23,9,13 follow | Five fingers. We shook it. Mr. Adair would like his glove back.
Catherine Wheel | 1.6-2.4 Night m=fa4 *lines6*1.4 run5,14,1 arm=c @21,3,19 | Nailed to a post and goes round till it is out.
Spider Star | 2-3.4 Peat arm=d arm1.3 ring22*.6 @13,5,12 shy | All leg and no commitment.
Biscuit Cutter | .7-1.1 Biscuit arm=b wart20*.7 @0,1 shoal10-20 | Leaves holes that shape.
Cloister | 2.2-3.4 Bone net5*.5 lace=a plate16*.8 arm=a @8,10 asleep | Five walks and a garth.
Asterisk | .5-.9 Linen m=222 arm=d @0,2,9 pack5-10 | See below.
Red Carpet | 2.4-3.6 Poppy m=fd6 line5*.6 arm=c arm1.2 gem=a @21,18 bold | Everybody is arriving and no one gets out.
Order of the Garter | 1.6-2.4 Cobalt m=fd6 ring12*.8 gem=a arm=a spine=a @2,8,21 | Shame on him who thinks. That is as far as we read.
Sucker | 1.4-2.4 Mulberry *hem*.6 arm=c arm.8 wrinkle18*.8 @20,16 bites | There is one born every minute.
Cartwheel Penny | 1.2-1.8 Copper glaze*.3 rough.2 arm=b @3,19,1 | George the Third on one side. On the other, a mouth.
Snow Crystal | 1-1.8 Arctic glass2 silk18 film.8 arm=d lace=a clear.9 @22 pack4-8 | No two. We have checked nine hundred.
Drain Cover | 2-3 Anthracite plate9*1.3 arm=b silt.4 @1,12,20 | Something under it lifts it a little when you have gone past.
Lamplighter's Star | 1.2-2 Soot lamp=a *tips5*1.4 arm=a @5,13,15 | He leaves one on each ledge.
The Seven Sleepers | 5-8 Damson arm=a u.4,2 wrinkle14*1 *marks12*.7 @23,11,16 trap rare | Head to head, in a ring, under one blanket. Two too few. Count them again.`),
  urchin: L(`
Sea Mine | 1.6-2.6 Tar quill=a quill1.3 glaze*.3 *tips12*.9 l=f43 @20,1,16 guard | Contact.
Pincushion | 1-1.6 Rose quill=c quill.8 lamp=a @9,18 pack2-5 | Every one of them was once in somebody.
Hedgehog Pudding | 1.2-2 Custard m=742 quill=b @18,17 | Almonds, sponge fingers, malice.
Sunday Hat | 1.2-2 Heather hat=a hat1.2 quill=a @18,0 nosy pack2-3 | Wears whatever it finds. This week, a tin.
Bad Haircut | 1-1.7 Marmalade quill=d quill.9 @0,17,21 pack3-6 | He said it would grow.
Porcupine Quartet | 1.4-2 Tobacco quill=b quill1.2 ring5*.8 @2,8 sings pack4-4 | Rubs its spines. It is the late Beethoven.
Chimney Brush | 1.2-2 Soot quill=d silt.3 rough.8 @3,20 pack2-5 | Up it goes.
Acupuncture | 1.6-2.4 Pearl quill=d quill1.4 *tips14*.7 film.4 @7,22 | You will feel a slight.
Halo | 1.4-2.2 Honey *tips18*1.3 quill=a quill.8 film.5 l=fe9 @8,5 | Slipped.
Teasel | .7-1.2 Lilac quill=c @17,6,12 shoal10-20 | Sticks to your legs all the way home.
Matchhead | .8-1.4 Poppy quill=b *tips10*1.2 l=fa5 @3,19 pack3-7 | Light blue touch-paper.
Cathedral Organist's Nightmare | 2.4-3.6 Bone quill=b quill1.6 @8,10 rare | All the pipes, none of them labelled.
Black Look | 1.2-2 Coal quill=d eyes3*1 *marks3*1.3 @13,16,23 follow | From across the room.
Sputnik | 1.2-1.8 Pewter glaze*.2 rough.05 quill=d quill1.5 *row5*1 @14,22 sings | Beep.
Cactus House | 1.8-2.6 Leaf m=f9c quill=c hat=a @18,17 | Flowers once a century. It was last week.
Iron Maiden's Bouquet | 2.8-4.4 Blood quill=a quill1.7 thorn1 *veins*.8 @11,10 trap | For you. Do smell it.`).map(l => l.replace(' thorn1 ', ' ').replace("Cathedral Organist's Nightmare", "Organist's Nightmare")),
  feather: L(`
Eleven O'Clock | 1.6-2.6 Candle arm=a claw=a *tips10*.6 @19,2 | All hands up.
Thin Man | 2-3.4 Soot arm=c arm1.2 stalk=a stalk1.3 @13,12,5 follow | Always at the edge of the light.
Ostrich | 1.6-2.8 Flamingo arm=b arm1.3 film.3 @18,21,4 | For a hat.
Dust Buster | 1.2-2 Moth arm=b silt.3 @9,23 pack2-5 | Goes over the ornaments.
Head Gardener's Rake | 1.8-2.8 Rust arm=a barber12*.5 @6,1 | The furrows are straight because of something. This may be the something.
Palm Court | 2.4-3.6 Leaf arm=b stalk=a stalk1.6 @18,4 pack2-4 | A trio plays behind them. Never well.
Fingers Crossed | 1.4-2.4 Rhubarb arm=c ring16*.7 @0,17,14 | That is ten pairs. It needs all of them.
Shuttle Loom | 1.6-2.6 Tweed arm=a gingham8*.4 @1,18 pack2-4 | Back and forth. Somewhere there is a great deal of cloth.
Christmas Fern | 1.2-2 Nettle arm=b *tips9*.8 l=fd6 @17,4 pack3-7 | Up since the war.
Fire Drill | 1.4-2.2 Poppy m=fff barber14*.9 arm=a @3,21 shoal10-14 | Assemble in the car park.
Mourning Fan | 2-3 Tar arm=b arm1.4 film.4 *lines7*.4 @7,8,10 | Opens, shuts, opens. She is not sorry.
Upside-Down Umbrella Tree | 2.2-3.4 Iris arm=c arm1.4 roof *tips14*.9 @4,13 rare | The right way up is a matter of where you were born.
Loose Ends | 1.4-2.2 Linen arm=c m=c33 barber9*.6 @9,13,12 pack2-5 | We must tie those up.
Bird of Paradise | 1.4-2.4 Kingfisher arm=b arm1.4 film.8 @18,4 bold | Dances for you. Then waits. You are supposed to do something.
Crossing Sweeper | 1.8-2.8 Clay arm=a claw=a claw1.4 silt.3 @10,12 | Keeps the third step clear. Nobody pays him.
Widow's Weeds | 2.4-3.8 Damson arm=b stalk=a wrinkle20*.6 *veins*.6 @11,16,23 trap | They grow on her. She lets them.`),
  cuke: L(`
Pig in Clover | 1.4-2.4 Rose m=fff clear.9 glass1 @6,7 pack5-9 common | Seven of them, trotting, and all of them pleased.
Bathchair | 2-3 Milk hoops=a leg1.2 @10,12 pack2-3 | Pushed by nobody, downhill.
Prize Marrow | 2-3.4 Marrow line8*.8 g1.4 hoops=a @6,17 | First in show. Got up and left before the photograph.
Hot Dog | 1.2-1.8 Terracotta m=fd4 glaze*.3 rough.12 g.8 @21,3 pack3-6 | Mustard.
Pink Elephant | 2.4-3.8 Flamingo wrinkle20*.8 leg1.3 horn1.3 g1.3 @6,16 rare pack2-3 | Yes. We all see it.
Curtain Rail | 1.6-2.4 Brass hoops=a hoops1.3 skirt=a film.4 @23,9 | Dressed for a window.
Mr. Toad's Motor | 2-3.2 Leaf glaze*.2 rough.05 *marks2*1.4 l=ffc skirt=a @12,1 bold | Poop poop.
Sausage Procession | 1-1.6 Clay g.9 @6,20 parade pack7-11 | From the butcher's to the sea.
Ghost Nurse | 1.6-2.4 Pearl clear.9 glass2 silk20 *belly*.9 film.5 @7,22,13 follow | On her rounds.
Sail Barge | 2.2-3.4 Tobacco m=a31 sail=a sail1.4 @6,12 | Tan sail, and no hurry.
Bolster Boy | 1.6-2.6 Lace quilt12*.9 knit30*.3 @23 asleep pack3-6 | Up, and round the bed, and under it.
Tortoise Stove | 2-2.8 Coal plate10*.9 *windows6*1.3 l=f83 g1.3 @3,13 pack2-4 | Slow but sure.
Bath Salts | 1.2-2 Mint clear.9 glass1 film.7 bead20*.8 @18,22 pack4-7 | Dissolves if you wait. We felt awful.
Aldermen | 1.8-2.6 Wine m=fd6 band4*.6 g1.4 hoops=a @2,8 pack5-8 | All in favour. All in favour of what?
Umbrella Stand | 1.4-2.2 Verdigris m=fc6 horn1.8 ring6*.6 @9,10 | Holds six. Has five. Watches your periscope.
Wandering Eye | 1.6-2.4 Smoke eye1.8 eyelit1 *belly*.4 @16,5,11 nosy | It has gone off without the rest.
Milk Float | 2.2-3 Dairy m=36a gingham5*.4 clear.7 sail=a sail.7 @14,1,6 pack2-3 | Very early. Very slowly. Clink.
Long Pig | 3.4-5 Peach wrinkle22*.8 leg1.3 horn1.2 s1.3 @11,23,20 bold rare | We are not going to explain the name.`),
  worm: L(`
Hundred Oars | 2.4-4 Brick m=fc4 ring*.7 @0,1,12 | Stroke. Stroke. Stroke.
Tea Service | 2-3.2 Cobalt m=fff scale=a plume=a ring24*.4 glaze*.2 rough.06 @18,9 | Forty-two pieces.
Bobbit's Husband | 4-7 Iris jaw=a jaw1.5 tusk=a film1 @1,18,20 trap | He had it coming. So have you.
Stair Carpet | 4-6 Blood m=fd6 line4*.8 scale=a knit24*.5 @10,2,21 | With rods.
Bedspring | 1.8-3 Pewter ring12*.9 glaze*.3 rough.1 s.8 @23,13 pack3-6 bluff | Goes for you as soon as you sit down.
Clippie | 2-3 Leaf m=fff ring18*.4 *windows20*.9 @5,15,2 follow | Room for one on top.
Iridescent Mrs. Mouse | 1-1.7 Peat film1 scale=a rough.4 streak14*.6 @0,6,13 pack2-4 shy | Under the wainscot, in evening dress.
Fire Hose | 4-6.4 Poppy m=fff jaw=a line2*.8 @19,3,21 hunt | Uncoils first.
Christmas Paper Chain | 2-3.4 Poppy m=2a4 n=fd4 ring10*1 *row20*.7 @18,4 pack2-3 | Licked together by children.
Backbone | 3.4-5.4 Bone ring20*.8 scale=a wrinkle26*.6 *row24*.5 @8,10,23 | Nobody has come forward.
Trans-Siberian | 7-11 Slate m=c22 ring26*.5 *windows40*1.1 tusk=a @6,16,11 rare | Seven days, eight time zones, one samovar.
Zip | 1.2-2 Pearl ring30*.8 glaze*.3 rough.12 g.7 @9,1 shoal10-16 | Undoes things.
Lady Plume | 1.6-2.8 Lilac plume=a plume1.7 film.4 @18,4 shy | Goes in backwards when spoken to.
Hedge Trimmer | 3-4.6 Nettle jaw=a tusk=a jaw1.2 @17,20 hunt | Neat, all along the top, and then a gap.
Cough Mixture | 1.8-2.8 Damson clear.8 glass1 rough.06 *veins*.5 @20,19 | Three times a day until the worm goes. Then who will bring it?
Gravedigger's Tape | 3-4.6 Moth silt.5 scale=a wrinkle18*1 @13,8 follow | Six feet and a bit for luck.
Spinal Tapper | 2.4-3.6 Frost glass2 silk30 clear.9 film.6 *lines3*1 @22,7 | You can see everything it has eaten, in order.
Mooring Line | 6-10 Tobacco barber28*.8 wrinkle14*1 jaw=a @12,14,10 asleep | One end round a rock. The other end round what?
Ragged School | 1.4-2.2 Tweed feel=a patch5*.7 @1,2,9 shoal10-18 | Can spell its name.
The Long Appetite | 9-15 Ember jaw=a jaw1.7 tusk=a tusk1.3 *rings14*1 wrinkle20*.8 @11,23,16 swallow rare | Begins at the mouth. Has not been known to end.`),
};
