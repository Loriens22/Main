import type { Sheet } from '../census';
const L = (s: string) => s.trim().split('\n');
/** From the Census of the House, kept by E. Wren. Underfoot: what one hears before one has the lamp on */
export const FLOOR: Sheet = {
  crab: L(`
Copper Bottom | 1.6-2.6 Copper m=2a1a10 claw=a rim=a rough.08 @4,10 pack1-3 common | It hung with the others in order of size. It is the seventh. There is a gap on the wall, and one behind me.
Card Table | 1.8-2.6 Leaf m=f8f0e0 dice4*.6 claw=b pad=a @7,18,15 thief pack1-2 | It has folded. It has got a seven up its leg.
Tin Opener | 1.4-2 Pewter m=c02020 claw=c claw1.4 rough.12 @4,13,0 bites pack1-3 | It walks round one, looking for the place to begin.
Coal Tongs | 1.6-2.4 Coal claw=b claw1.4 grain30*.7 lamp=a *tips4*.8 l=ff7030 @3,20,10 guard pack1-2 | One lump at a time. I was the lump.
Mantel Crab | 1.6-2.4 Milk m=3a6ab0 china5*1 rim=a claw=a rough.04 @20,7,2 pairs pack2-2 | They are a pair, and worth a great deal, and each has privately told me that the other one is a copy.
Night Safe | 2.4-3.6 Slate m=c8b060 claw=a claw1.2 pad=a rough.3 g1.2 @15,13,3 guard rare | Eleven, left. Four, right. It has forgotten the last one, and it wondered if I would put my ear to it.
Cobbler | 1.4-2 Tobacco m=e8d8b0 claw=c stitch8*.7 @11,1,14 follow pack1-3 | It has mended my left boot. I had not taken it off.
Turned Turtle Table | 2-3 Marmalade m=5a2a10 wood5*.7 claw=b garden=a @24,5,17 pack1-2 | Tea is laid on it. One has to eat rather quickly, and sideways.
Curling Stone | 1.6-2.2 Frost m=c02838 speck1 rough.03 claw=a @22 bold pack3-6 | They come down the ice with a noise like a door being closed on somebody. Two more of them run in front, sweeping.
Prop Basket | 1.6-2.4 Mulberry m=f0c040 patch5*.9 claw=c horn=a @21,23,14 bluff pack1-3 | A skull, a crown, half a donkey. It put on the crown, and told me to kneel.
Drain Inspector | 1.6-2.4 Bottle m=f0e060 band*.5 claw=b lamp=a silt.4 @9,11 nosy pack1-2 | He went down there with a rod. He says that there is another house.
Bone China | 1.4-2 Bone m=c06080 rosette5*.8 rim=a claw=a clear.2 rough.04 @4,7,6 shy pack2-5 | Hold it up to the light, and one can see one's fingers, and it can see how much they are worth.
Toll Bar | 2.2-3.2 Magpie band*1.1 claw=a claw1.3 lamp=a @13,0,12 guard | Two pins. I paid. It put up its arm. It put it down again on the back half.
Moss Garden | 1.8-2.8 Moss m=e8f0c0 garden=a garden1.3 claw=b silt.4 @24,17 asleep pack1-2 | There is a raked part, and three stones, and a very small bridge. I felt a good deal calmer, and then it got up.`).map(l => l.replace(' speck1 ', ' ')),
  scorp: L(`
Coal Miner's Friend | 1.6-2.4 Coal m=f0c040 claw=a tail=a lamp=a *tips4*1.2 l=ffd070 @3,10 pack1-3 common | It goes in front, and if it falls over one goes back.
Telephone | 1.6-2.4 Tar claw=b tail=c rough.05 m=c8b070 @1,15 sings pack1-2 | It rings. I picked it up. It had me by the ear, and it asked if I was satisfied with my present arrangements.
Coat Hook | 1.4-2 Brass claw=a tail=b rough.08 thorn=a @1,14,16 roof pack2-4 common | Hangs there. One hangs one's coat on it. In the morning the coat has been hung somewhere else, a little higher.
Question Mark | 1.2-1.8 Ink m=f0f0e0 claw=b tail=a tail1.5 @15,2,6 nosy pack1-3 | What? it says. Who? Where? I told it everything. It has a way of standing.
Tack Hammer | 1.6-2.2 Marrow m=c8c8d0 claw=a tail=c tail1.3 wood6*.6 @19,16,14 bold pack1-3 | It goes along the edge of the carpet with its mouth full of tacks, and cannot say what it is that is behind one.
Sergeant | 2.2-3.2 Olive m=c02828 barber4*.8 claw=a claw1.2 tail=b @0,13,3 guard rare pack1-2 | He has never been so insulted in all his life. He has been looking forward to it since breakfast.
Glass Blower's Pet | 1.6-2.4 Seaglass clear.85 glass2 film.7 claw=b tail=a lamp=a *veins*.5 @5,22 pack1-3 | One can see the lunch.
Fish Knife | 1.4-2 Pearl claw=c1 claw=a tail=b rough.04 film.6 @4,7,9 pack2-5 | Outside inwards. It started with my outside.
Poker | 1.8-2.8 Anthracite claw=b tail=a tail1.3 *tips4*1.5 l=ff5a20 @20,10 hunt pack1-2 | The end of it has been in the fire. It is showing one the end.
Dowager's Lorgnette | 1.4-2.2 Damson m=f0d070 claw=a tail=c lace7*.5 eye1.5 @7,21 bluff | She put it up. She looked at me, from my boots to my hat, and she put it down.
Sewing Kit | 1.2-1.8 Rose m=f0f0f0 claw=a claw1.2 tail=a stitch8*.7 @16 bites pack2-4 | Only a stitch, she said, and bit off the end.
Curse, Egyptian | 2-3 Honey m=2050a0 band*.8 claw=b tail=b *marks4*.6 l=60e0ff cage=a @18,8,14 rare guard | Death shall come on swift wings. It has not got wings. It has come on foot, and it is a little out of breath.
Iron Gate | 2.4-3.6 Bottle claw=a claw1.3 tail=c cage=a rough.4 @24,18,0 guard rare | It lets one out. It is the other thing that it does not do.
Frostbitten | 1.6-2.4 Arctic m=4070a0 claw=b tail=a facet9*.6 film.5 @22,0 bites pack1-3 | One does not feel it at all. I have asked to be told how many fingers I am holding up.
Corkscrew | 1.4-2 Wine m=e8d8b0 claw=c1 claw=b tail=b tail1.3 rough.1 @18,4 bold pack1-3 | It turned round, and round, and round, and it braced its feet on my hat.
Lamplit Sting | 1.6-2.4 Plum m=ff90ff claw=a tail=a lamp=a *veins*.7 l=ff80ff @17,24,13 pack1-3 | It is a pretty violet light, and one leans down.`).map(l => l.replace(' claw=c1 ', ' ')),
  spider: L(`
Under the Bath | 1.6-2.6 Soot m=6a5a50 hair=a @9,11 pack1-1 common | I ran the tap. It has come up with an umbrella.
Lace Maker | 1.4-2.2 Linen m=c8a0a8 lace9*1 @16,7,2 pack1-3 common | Bruges. She does one a year. This year's has got my outline in the middle of it, with the hat.
Chandelier Cleaner | 1.8-2.8 Pearl m=f0d070 film.6 rough.1 lamp=a1 @7,1,21 roof pack1-2 | She lets herself down on a thread, with a cloth, and does each drop, and breathes on it.
Money | .7-1.1 Honey m=2a1a08 rough.1 @15,2,1 shoal10-18 | One gets one on one's sleeve, and it is lucky. I have got eleven. I have begun to look about for what is coming.
Parlour, Will You Walk into My | 2.4-3.6 Mulberry m=f0e0c8 damask5*.8 g1.1 horn=a @7,2 rare lure | It is the prettiest parlour. There was a fly there who said that he had only dropped in.
Coal Cellar Aunt | 2-3 Coal m=c8c0b0 hair=a hair1.4 @3,11 hunt pack1-2 | She has not had visitors. She has got a chair, and she has got a great deal of string.
Trapdoor | 1.8-2.6 Tobacco wood5*.8 m=2a1a10 @19,14,8 trap | I had stepped on that board every morning for a year. It had wanted to be quite sure of me.
Harvest Home | 1.6-2.4 Gorse m=8a5a20 fade*.5 @24,14 pack2-5 | Knees. There is a small person in the middle somewhere, and the rest is knees.
Snow Spider | 1.4-2.2 Milk m=a0c0e0 film.4 hair=a @22,0 pack1-3 | One sees eight small holes in the snow, and another eight, and another, and they stop at one's feet.
Bishop Spider | 2-3 Iris m=f0d060 rosette4*1 horn=a @8 still rare | He has a place up in the vault. He comes down on the thread for christenings, and is always so very interested in the baby.
Gin Trap | 1.8-2.8 Rust horn=a grain20*.9 m=2a1008 @24,13 trap | It says MIND THE. I was looking round for the rest of the notice.
Egg Cosy | 1.4-2 Peach m=ffffff knit18*1 egg=a @4,6 pack1-2 | She has got four hundred, in the bag. She is hoping for a boy.
Ink Spider | 1.4-2.2 Navy m=ffffff maze7*.5 rough.05 @15,2 follow pack1-3 | It walked over the page while it was wet. I handed it in. I got a prize for it.
Spokes | 1.6-2.4 Pewter m=c02020 ring5*.6 rough.08 @13,0,23 bold pack1-3 | It went by like a bicycle. There was a boy on it, going no hands.
Mother-in-Law's | 1.8-2.6 Bottle m=f0e0c0 hair=a horn=a stitch5*.4 @1,4,7 nosy pack1-1 | She has moved the web. She thinks it was better by the window.
Velvet Eight | 1.4-2.2 Wine silk30 fur.6 m=f0c8d8 @21,18,7 bold pack1-2 | It dances. It has got eight left feet, and it is the best tango I have ever been in.
Ember Weaver | 1.6-2.4 Ember *veins*.9 l=ff7020 m=1a0806 @20,10 guard pack1-2 | The web is alight. It is mending it faster than it burns, and it has got a look on its face like the last week of term.
The Landlady | 4-6 Anthracite m=c8a870 hair=a hair1.2 egg=a g1.1 @14,16,18 rare giant hunt | No visitors after ten. She has got them all still, in the back.`).map(l => l.replace(' lamp=a1 ', ' ')),
  trilo: L(`
Coal Louse | 1.2-1.8 Coal m=6a6a70 rough.4 @3,11,19 pack4-8 common | Roll one down the shaft, and it says whee, and it says it for a long time.
Boot Scraper | 1.6-2.4 Anthracite spine=a grain26*.8 @0,1 guard pack1-2 | One does feel that one ought.
Hot-water Bottle Cover | 1.4-2 Brick m=f0e8d8 knit18*1 tartan5*.6 @6,20,14 asleep pack1-3 | It has slipped off. It is no use without him, and he is no use without it, and he is up the other end of the bed.
Shoe Brush | 1.4-2 Marrow m=1a1008 fur14*.9 @1,11 pack2-4 | A spit and a polish. I said that I would just have the polish.
Bath Mat | 1.6-2.4 Teal m=ffffff wart10*.8 rough.1 clear.2 @9 pack2-5 common | It has got suckers underneath. It has got hold of the bath, and will not be parted from it.
Stair Tread | 1.8-2.6 Blood m=f0d080 damask6*.7 @1,14,12 parade pack5-9 | I went up eleven. There are ten. I have counted them since, from the bottom, quietly.
Visored | 1.8-2.6 Pewter m=c02020 spine=a rough.08 trident=a @12,7,8 bold pack1-2 | Have at thee. It has got the lid stuck again. We used a spoon.
Fridge Magnet | 1-1.6 Lemon m=e03030 dice4*.8 rough.1 @22,4 pack3-7 | It is holding up a note. The note says, eat me first.
Blanket Box | 2-3 Bluebell m=f0e8d8 quilt7*.8 patch4*.7 @6,14 asleep pack1-2 | Mothballs, a christening gown, and right at the bottom something with its hand up.
Cockroach, by Appointment | 1.4-2 Marrow rough.03 film.4 m=f0c060 @4,1,7 thief pack3-7 common | It has the crest. It was a mistake at the palace, and nobody has liked to write.
Draughtsman | 1.2-1.8 Soot m=f0f0f0 ring3*.9 @23,15 parade pack6-12 | It got to the other side, and somebody stood another one on it, and now it goes backwards as well.
Roof Slate Louse | 1.6-2.4 Slate m=8aa070 silt.3 crackle6*.4 @14,24 pack2-4 | It was under the last slate. It said to put it back, there was somebody in.
Moss Louse | 1.2-2 Moss m=e8e8b0 spot7*.6 silt.4 @17,24 pack4-8 common | One lifts the stone. They have the table laid, and they all stand up.
Ice Tray | 1.4-2 Frost clear.7 film.5 facet6*.9 @22 pack2-5 | Bend it, and twelve of them jump out, and they all go down the same sleeve.`),
  slug: L(`
Draught of Cream | 1.6-2.4 Milk m=e8d0a0 back=a ear=a glaze*.4 rough.05 @4,17 pack1-3 | It got the cat. It was the usual way round for as long as anyone looked.
Velvet Tongue | 1.4-2.2 Rhubarb back=b hem=b silk22 clear.3 @17,7,18 follow pack1-2 | It has a very pleasant voice, a little wet in one's ear.
Piped Icing | 1.2-1.8 Flamingo m=ffffff back=c hem=b film.4 @22,4,6 pack2-5 common | HAPPY BI. It had run out, or had been called away.
Gilt Frame | 1.6-2.4 Honey m=6a3a10 damask5*.6 back=d ear=b rough.1 @7,8,2 bluff | It is the portrait of a slug. It is quite a good likeness, and I said so, and it moved on to the next wall.
Oil Slick | 1.6-2.6 Tar film1 rough.02 back=a hem=a m=5a50a0 @10,3,13 pack1-3 | There is a rainbow in it. It had been a very small one. It could not have known.
Moss Slipper | 1.4-2.2 Leaf m=f0f0a0 back=b ear=a silt.2 @24,17,5 pack2-4 common | It has eaten the lettuce, and it has eaten the pellets, and it left the wrapper folded.
Glow Slug | 1.2-2 Teal clear.6 *veins*1.1 l=70ffd8 back=c ear=b @17,18,13 follow pack2-4 | It leaves a line of light where it has been. I followed it, for two hours, back to a place where I had been standing.
Lace Edge | 1.4-2.2 Lilac m=ffffff lace8*1 hem=b hem1.4 back=d @16,6,9 pack1-3 | Best hem. It never drags it in the wet. It goes round by the Ballroom, and that is eleven weeks.
Ember Slug | 1.4-2.2 Coal *veins*1.2 l=ff6a20 back=b hem=a crackle5*.5 @20,10 pack1-3 | It is burning through the floor, very slowly, and is as surprised as anybody.
Chess Bishop | 1.4-2 Bone m=2a1a10 dice5*.8 back=c ear=a @23,15,8 bold | It goes from one corner to the other one, and it takes all night, and there is a snail there.
Potted Meat | 1.4-2 Peach m=8a3028 marble4*.8 back=a glaze*.3 @4,18 asleep pack1-2 | Seal with butter.
Midnight Slug | 2-3 Night m=c0c8f0 *stars14*.6 back=d hem=b ear=b film.4 @14,24,18 rare shy | All the stars are on it, in the right places, and there was one which I did not know.
The Admiral's Hat | 1.8-2.6 Navy m=f0d050 saddle*.8 back=c back1.2 ear=a @9,14,1 parade pack1-2 | I saluted. It was only a slug. It returned it, however, very correctly.
Wet Sock | 1.2-1.8 Ash m=c03030 band*.7 knit20*.9 back=b silt.2 @9,0,14 sulk pack1-4 | It was a dry sock. It has not been able to talk to anybody about it.`),
  conch: L(`
Newel Post | 1.6-2.4 Tobacco shell=a wood5*.8 m=e8c890 rough.08 @1,14 pack1-2 common | One puts one's hand on it at the turn of the stairs, every night, and one night it was a little lower.
Jelly Mould | 1.4-2.2 Copper shell=b m=f0a0b0 rough.05 rib9*.8 @4,22 pack1-3 common | Turn it over, tap it, and out comes the snail, in the shape of a castle.
Snail Mail | 1.4-2 Linen m=c02838 stitch4*.8 shell=c news5*.4 @15,2,1 follow pack1-3 | First class. It had a letter for me from the spring before last. I was quite well, it hoped. I was, then.
Ear Trumpet | 1.6-2.4 Brass shell=d m=2a1a10 rough.1 @7,21,1 nosy pack1-2 | What? it said. I had not spoken. I had only thought it.
Garden Snail, Garden Size | 2.6-4 Terracotta m=f0e0b0 ring6*.9 shell=c silt.2 @24 pack1-3 | It came over the lawn like an evening.
Stair Snail | 1.6-2.4 Brick m=f0d080 damask5*.8 shell=a hem=a @1,12,14 asleep pack1-2 | It started up them when I was thirty. We say good evening.
Organ Snail | 1.8-2.6 Iris m=f0d060 line14*.6 shell=b shell1.2 lamp=a1 @8,21 sings rare | He plays very slowly, and he has not got to the end of the note.
Coal Snail | 1.4-2.2 Coal *veins*.8 l=ff6a28 shell=d rough.5 @3,20,10 pack1-3 | It draws up the fire behind it when it goes in.
Moss Cottage | 1.8-2.8 Moss m=c89060 garden=a garden1.2 shell=c silt.4 @24,17 shy pack1-2 | Roses round the door. The door goes in, and there is one eye, and it says that it has already got one.
Blown Glass Snail | 1.4-2.2 Seaglass clear.9 glass2 film.9 shell=a rough.02 @5,7 rare pack1-2 | I could see where it was going to go before it did.
Whipped Cream | 1.2-1.8 Milk shell=b film.3 m=c02840 wrinkle8*.6 @4,22 pack2-5 | Ninety-nine.
Turban Shop | 1.6-2.4 Cobalt m=f0f0e0 barber7*.9 shell=d shell1.1 @16,7,14 pack1-3 | It is one piece of cloth, and eleven yards long, and the snail is a good deal shyer without it.
Tun Snail | 2-3 Wine m=e8d8c0 wood4*.8 shell=c shell1.2 @18 bold pack1-2 | He has moved into a barrel. It was not empty when he moved in.
Death's Lodging | 2.2-3.2 Bone m=3a3028 crackle6*.8 shell=a *windows1*.7 @8,18 rare still | There is a light on, right up at the top turn. Somebody is reading.`).map(l => l.replace(' lamp=a1 ', ' ')),
  worm: L(`
Bookworm, Junior | 1.6-2.6 Biscuit m=6a4a30 news6*.7 @15,2 pack2-4 common | He is on the pictures.
Tape Worm, Red | 2-3 Blood m=f0e0d0 stitch10*.8 @15,1 pack1-3 | It ties one up in it.
Bell Rope | 2.4-3.6 Linen m=c02030 barber10*.8 plume=a @8 roof pack1-2 | Pull. He goes up. Do not hold on.
Carpet Fringe | 1.6-2.4 Mulberry m=f0d8a0 oar1.4 @1,7,2 pack3-6 common | It combs itself. It is all one way by morning, and I have never seen it done.
Hot Wire | 2-3 Copper *veins*1.3 l=ffb060 rough.1 @10,13 guard pack1-3 | It said not to touch the red one. They are all, by now, the red one.
Spaghetti | 2-3.2 Custard m=c03018 glaze*.3 rough.08 @4 pack4-8 | It takes the fork, and it turns.
Fuse Wire | 1.2-1.8 Pewter *tips4*1.2 l=c0e0ff rough.1 @10,14 bold pack2-5 | Fifteen amps. It was the cooker, the iron, and me.
Drain Eel's Cousin | 2.4-3.6 Bottle m=a0b080 silt.5 drip6*.5 jaw=a @9,11 bites pack1-2 | It came up between the taps, and it looked about, and it said, sorry, wrong house.
Christmas Ribbon | 1.8-2.6 Leaf m=f0d060 barber8*1 film.6 @23,14 pack2-5 | Run a blade along it, and it curls up, and giggles.
Pipe Lagging | 2.2-3.4 Ash m=f0f0f0 band*.4 fur.8 @10,9 asleep pack1-3 | It is round the hot pipe, and has its eyes shut. I got in at the other end.
Frost Worm | 1.8-2.6 Frost clear.8 glass1 film.5 *veins*.4 @22 pack2-4 | It goes through ice as I go through money.
Glue Worm | 1.6-2.4 Honey clear.6 glaze*.5 rough.02 m=ffffff @16,15,23 pack1-3 | It was mending a chair. It has mended the chair, the rug, the cat, and my glove.
Catgut | 1.8-2.6 Bone clear.4 m=8a5a30 rough.1 @21 sings pack2-4 | G, D, A, and one which has been told.
The Long Good Night | 5-8 Ink m=6a70a0 tusk=a jaw=a scale=a rough.2 @18,13,8 hunt rare giant | It has got no eyes. It has got no need of them. It had my hat in the dark, at the first try, and gave it back, and had it again.`),
  star: L(`
Paper Star | 1.2-2 Lemon m=ffffff arm=b crumple8*.5 @14,8,23 roof pack2-5 common | It fell off the top of the tree, and it says that it was pushed.
Deputy | 1.4-2 Brass arm=c rough.05 m=2a1a08 spine=a @13,23 guard pack1-1 | This room is not big enough. He has got up on to a chair to look round it.
Pastry Star | 1.2-1.8 Honey m=fff0d0 arm=b glaze*.3 @4,20 pack3-6 common | Out of the trimmings.
Star of the Show | 1.8-2.6 Flamingo gem=a film1 arm=a m=ffffff *row10*.6 @21,7 bold rare | She has got a cold. She has gone on. There is not a dry eye, and the front row has a cold.
Coal Star | 1.4-2.2 Coal arm=d lamp=a *veins*.7 l=ff7a30 @3,20 pack1-3 | It was one, once. It does not go on about it.
Cake Stand Doily | 1.2-1.8 Milk lace=a lace6*1.1 arm=b @7,4,16 pack2-5 | It gets under one's cake.
Frost Star | 1-1.8 Frost lace=a clear.8 film.7 arm=c @22,14 pack4-8 common | No two alike. There were two alike. They have stopped speaking.
Map Corner | 1.6-2.4 Bone m=c02028 arm=c ring4*.5 @15,0,12 parade pack1-3 | North by a bit north. It turns itself round until it is right.`),
  urchin: L(`
Pin Cushion, Full | 1.2-2 Blood quill=a m=f0f0f0 @16,14 guard pack1-2 common | All in, right up to the heads. It does not feel a thing. It does like to be asked.
Gooseberry Bush | 1.4-2 Pea quill=b m=e8f0c0 clear.3 @24,5 pack1-3 | It is where I was found. I went to thank it.
Sputnik Lamp | 1.6-2.4 Pewter quill=c lamp=a *tips12*1.2 l=fff0c0 rough.06 @7,14 pack1-2 | Beep.
Toothpick Holder | 1-1.6 Mint quill=d m=ffffff @4,7,9 pack2-4 | It has done the whole table, and is looking at me with its head on one side.
Hat Pins | 1.4-2 Ink quill=a hat=a m=f0c060 @16,1,14 guard pack1-1 | She is wearing the hat. They are what the hat is on with.
Conker Case | 1.2-1.8 Leaf quill=b m=5a2a10 @24 pack2-5 common | There is something very smooth in there, and it is not to be opened until October.
Coal Hedgehog | 1.4-2.2 Coal quill=c *tips8*.7 l=ff6020 @3,20,10 pack1-3 | It rolled up at the fire to be safe. It got better and better at it.
Chimney Brush Head | 1.6-2.4 Soot quill=d quill1.3 @20 bold pack1-1 | It put its head out at the top, and it said, I say, one can see the sea.`),
  scallop: L(`
Castanets | 1-1.6 Marrow m=f0c060 rough.06 wood5*.6 @21,7 bold pairs pack2-2 common | They came in, both of them, with a rose, and it was between them.
Compact | 1-1.6 Rose m=f0d080 film.6 rough.05 @6,9,7 pack1-3 | It shuts when one sees oneself, out of tact.
Letter Box | 1.4-2 Poppy m=101010 rough.1 @1,2,15 bites pack1-2 | I put my hand in for the letter. It had my hand out for the ring.
Toast Rack | 1.4-2 Pewter spine=a rib8*1.1 m=c89040 @4 pack1-3 | It holds it up to get cold.
Ash Tray | 1.2-1.8 Seaglass clear.7 m=6a6a60 film.4 @15,20,18 sulk pack1-3 | A present from Tarn. It has got a picture of the sea in it, and somebody has put him out on the pier.
Hinged Icebox | 1.8-2.6 Frost m=c0e0ff weed=a film.4 @22 pack1-2 | The light goes out when it shuts. I know. I was in there.`),
  cuke: L(`
Neck Roll | 1.6-2.4 Mulberry m=f0c860 damask6*.7 quilt6*.6 @7,6,14 pack1-3 common | It has rolled off. It has rolled as far as the door. It has got a hand on the door.
Draught Sausage | 1.8-2.6 Tweed m=c02828 gingham6*.9 knit18*.7 @0,1,13 parade pack2-3 | They go round the house at ten, and each lies down at its door, and that is us shut in.
Marrow | 1.8-2.8 Leaf m=f0f0a0 streak7*.8 rough.1 @24,4 asleep pack1-2 common | It is not going in for the show. It has said so. It is just having a lie-down in the light.
Rolled Rug | 2.2-3.2 Brick m=3a5a8a damask5*1 hoops=a @1,14,7 follow rare | There is a pair of feet out of the end of it. The feet say that it is not what it looks like.
Haggis | 1.4-2 Peat m=c8a070 wrinkle14*.8 leg1.4 @24,4 bold pack2-3 | Its legs are shorter on the one side. It goes round the hill very well. There is not a hill. It lies down a lot.
Smoke Sausage | 1.6-2.2 Rust m=2a0a08 *hem*.5 l=ff7030 rough.2 @20,10 pack3-6 | They hang up in the flue, and talk about how dry it is.
Eclair | 1.4-2 Soot m=f0d8a0 saddle*1.1 glaze*.4 rough.04 @4,22 pack1-3 | One bites it at the one end, and one is wearing the other.
Night Bolster | 2-3 Navy m=c0c8e8 line9*.5 sail=a @6,14 rare shy | It has got into the bed, and pulled the sheet up, and it is being me, in case anyone should come and look.`),
  feather: L(`
Ostrich Duster | 1.6-2.4 Rose arm=a stalk=a m=ffffff @1,7,14 pack1-3 common | It did the top of the door. There is a village there. There was a village there.
Shuttlecock Duster | 1.2-1.8 Milk arm=b m=c03030 @23,24 bold pack2-4 | It lands on its nose.
Fan Dancer | 1.6-2.4 Flamingo arm=c arm1.2 film.5 m=8a2050 @21,7 rare bluff | There are eleven fans and I would not like to say that there is a dancer.
Soot Feather | 1.4-2.2 Coal arm=a m=8a8a98 @20,3 pack2-4 | It comes down the chimney before the rest does.
Peacock's Leftovers | 1.6-2.4 Kingfisher arm=b eyes4*1 film.8 @7,24,5 pack1-2 | It has kept the eyes.
Chandelier Duster | 1.6-2.4 Pearl arm=c *tips9*.7 film.7 stalk=a @7,1,21 high pack1-3 | It tinkles all night, and in the morning everything is a little brighter, and in a slightly different order.
Ice Plume | 1.4-2.2 Frost arm=a clear.6 film.7 m=ffffff @22 pack2-5 | It is what one's breath does next.
Mourning Plume | 1.6-2.6 Ink arm=b arm1.2 m=6a5a80 stalk=a @8,18 still pack1-3 | It came off the horse. It is still going at that speed.`),
};
