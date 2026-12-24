import type { Sheet } from '../census';
const L = (s: string) => s.trim().split('\n');
/** From the Census of the House, kept by E. Wren. Fur and Upholstery: what one could sit down on, if it would let one */
export const FUR: Sheet = {
  mouse: L(`
Skirting Board | 1.2-1.9 Dove m=f8f0e0 ear=a tail=a fade*.5 @1,2,19 pack3-7 common | Lives behind it, and is painted the same colour, so as not to cause remark.
Church Mouse | 1-1.6 Ash m=c8b8a0 ear=b tail=a patch4*.7 @8 pack2-5 | As poor as. There is a box by the door. I put in two pins, and saw a very small hand take one out.
Three Blind | 1.2-1.8 Pearl m=f0c8c0 eye.4 ear=a ear1.4 tail=d @4,1,18 parade pack3-3 rare | One holds on to the next one's tail. The first one is holding on to nothing, with great confidence.
Pincushion | 1.4-2.2 Blood m=e8e8f0 quill=a fur=b ear=c tail=c @16,14 guard pack1-3 | Do not. Whatever it was.
Lord Mouse | 1.6-2.4 Magpie m=f0c840 horn=a ear=a tail=b saddle*.9 @7,15,21 bold | He has lost his hat, his gloves, his card case and his seat in the county, and he will not hear a word against cats.
Sleeping Partner | 1.6-2.4 Ginger m=fff0d8 fur=c tail=c tail1.5 ear=c @6,20,14 asleep pack1-3 | He comes in on Fridays, to sign things.
Tea Cosy | 1.4-2 Mulberry m=f0e0a0 gingham7*.8 ear=b tail=a knit16*1.2 @4,20 pack2-4 | Knitted. It has a hole for the spout, and that is where it looks out.
Shrew Husband | 1.2-1.8 Peat m=e8d0a8 ear=c tail=d whisker1.4 @4,11,6 pairs | Yes, dear.
Tusker | 1.8-2.8 Rust m=f8f0e0 tusk=a tusk1.4 tail=c ear=a @24,11 guard | He charged the car. He came up to the hub caps.
Lampwick | 1.2-1.8 Tallow lamp=a *tips8*1 l=ffd070 tail=a ear=b @13,1,18 follow pack2-4 | Goes to bed with me, in the sense that when I go to bed it goes out.
Velveteen | 1.4-2 Honey m=8a5a30 ear=c ear1.3 tail=c fur.8 stitch6*.7 @6,23 asleep pack1-3 | He has been loved until his nose came off. They can come real, if that happens. I have seen it looking at its own paw.
Coal Scuttle Mouse | 1.2-1.8 Coal m=ffffff ear=b tail=d rough.9 @3,10,20 pack4-8 common | White, underneath. It leaves two sorts of footprint.
Quill Driver | 1.4-2.2 Slate m=f8f0e0 quill=a quill1.4 ear=b tail=a line9*.6 @15,2 nosy | Does the minutes. They are entered in red, on whoever is nearest.
Loose Change | .8-1.2 Copper m=e8e8e8 spot8*.9 fur=b rough.2 ear=c tail=a @19,14 shoal10-20 | Down the back of the sofa there are seventy pins, and they breed.
Hot Potato | 1-1.5 Terracotta m=f8e0b0 fur=b ear=c tail=c wart14*.5 *belly*.6 l=ff9040 @20,4 bold | One passes it on.
The Dormouse's Pot | 1.6-2.2 Bluebell m=ffffff china5*1 rough.05 fur=b ear=b tail=b @4,6 asleep rare | He was in it when I bought it, and I have not liked to tell him that it is mine.
Rat Race | 1.8-2.6 Pewter m=c02020 stitch3*.8 ear=a tail=a tail1.4 @1,10,13 parade pack6-12 | All in ties. The one in front has no idea.
Rat, Capital R | 2.8-4.2 Gravy m=f0c8b0 ear=c tail=a tail1.6 tusk=a wrinkle20*.8 @11,18,13 hunt | He was sitting in my seat. He had the wheel, he had done up the belt, and he was looking at me as if I were late.
Dust Ruffle | 1.4-2 Linen m=c8a8b0 fur=c fur1.4 ear=b tail=c @19,6,14 pack3-6 | One pulls it out from under the bed, and it goes back.
Cheshire | 1.8-2.6 Plum m=f8d0f0 tiger7*1 ear=a tail=b tail1.4 *marks2*.7 film.6 @17,24 rare nosy | It left. I still had the feeling of being smiled at for the whole of that week.
Mouse of Commons | 1.2-1.8 Moss m=f8f0d8 ear=b tail=c saddle*.7 @15,12,8 pack6-10 | Hear, hear, says one side. Oh, says the other.
Snow Slipper | 1.2-1.9 Milk m=a8c8e8 fur=c fur1.3 ear=c tail=c film.3 @22 pairs | Pairs. One is always a bit further under the wardrobe than the other.
Moleskin Diary | 1.2-1.8 Soot m=e8d8b0 line7*.6 ear=b tail=d rough.6 @15,14,13 shy | Private, it says, on the front. It is very interested in what I put in mine.
Harvest Festival | .9-1.4 Custard m=d83020 ear=a tail=a tail1.4 leaf1 @24,8,4 pack4-9 common | They bring marrows. They have carried the marrow a long way, and they want one to say something about it.
Tuck Shop | 1.4-2 Rhubarb m=fff0c0 barber8*.9 ear=c tail=d g1.4 @23,4,6 pack2-5 | Ha'porth of what I had yesterday.
Needle's Eye | 1.2-1.7 Pewter m=ffffff rough.08 fur=b tail=a tail1.8 ear=a @16,14 pack2-5 | A camel tried it, and there was some unpleasantness.
Smallholding | 1.4-2.2 Olive m=e8c890 tail=c ear=c horn=a horn.6 silt.3 @24,17 pack2-4 | An acre and a half and a cow. The cow is also a mouse.
Midnight Feast | 1.4-2 Navy m=f8f0c0 fur=a *stars10*.6 ear=b tail=b @6,4,22 thief pack3-6 | There was a pork pie. I say was.`).map(l => l.replace('Tallow', 'Candle').replace(' leaf1 ', ' ')),
  mole: L(`
Minister Without | 1.6-2.4 Soot m=f0f0f0 nose=a saddle*.7 @11,12,24 pack1-2 | Without what, he has never been able to find out. They have left it off the door.
Star Turn | 1.6-2.4 Damson nose=c nose1.4 *tips8*.9 l=ff90c0 @17,24,21 bold | It is all in the nose.
Miner's Lamp | 1.8-2.8 Coal m=f0c040 lamp=a saddle=a nose=a *tips6*1.3 l=ffd880 @3,10,13 pack3-6 parade | Down at six, up at six. They sing, going down. They do not sing when they are coming up.
Gentleman in Velvet | 1.4-2.2 Ink m=c8b0f0 fur=b silk30 nose=b @7,24 pairs | A little gentleman, a toast, and somebody's horse. History is mostly holes.
Earthworks | 2.4-3.6 Peat m=c8a070 tusk=a silt.6 nose=a g1.2 @24,17,13 guard | He is putting in a ditch. When there is a ditch he will put in a bank. After that, he says, we shall see.
Post-hole Digger | 1.8-2.6 Rust m=f0e0d0 nose=c tusk=a stitch6*.6 @24,11 pack2-4 | He dug one, and he put the earth from it in the next one. It is a good system. He has been going since the spring.
Bald Patch | 1.6-2.4 Peach fur=b wrinkle28*1.2 nose=b tusk=a tusk1.3 @13,20,11 pack4-8 | Bare as a thumb. They run everything by committee, and there is a queen, and she is in the airing cupboard.
Tunnel Vision | 1.8-2.6 Slate m=e8f060 ring6*.6 nose=a saddle=a @13,19 follow | Will only go forward. I led it round in a circle, and it thanked me. It said it had never been so far.
Excavator | 3-4.4 Custard m=101010 streak7*.7 fur=b plate1 nose=a tusk=a tusk1.5 rough.3 @3,24,10 rare bold | Reverses with a beep.
Muff | 1.2-1.9 Milk m=d8c8b8 nose=b fur1.4 @16,6,22 asleep pack1-3 | A hand goes in from either end. In the middle there is somebody.
Truffle | 1-1.5 Gravy m=f8e8c8 freckle20*.7 nose=a wart20*.6 @4,17 pack2-6 | Dug up by a pig, sold by weight, and grated over my egg. I felt I should have been told.
Spy | 1.8-2.4 Olive m=2a2a2a nose=b saddle=a fade*.6 @15,1,12 nosy | He has been in the Registry eleven years, and nobody suspected, because he was so very bad at it.
Star of Bethnal Green | 1.6-2.2 Flamingo m=fff0a0 nose=c nose1.7 stitch5*.6 @21,23 sings pack1-2 | She was going to be somebody.
Coal Merchant's Bride | 1.6-2.2 Pearl m=2a2a2a nose=a drip4*.9 @3,8 pairs | In white. It was a lovely service, and a very short reception.
Ground Rent | 1.8-2.6 Bottle m=f0d080 nose=b saddle=a line8*.5 @24,1 guard | Every quarter day it comes up through the lawn, with a book.
Velvet Rope | 1.6-2.4 Wine m=f0c860 damask6*.6 silk24 nose=b @21,7 guard pairs | You are not on the list. I said I was the list. It looked. I was not.
Hush Puppy | 1.4-2 Tobacco m=f0e0d0 nose=b ear1 fur1.3 @11,13,19 shy | Walks so as not to be heard. I heard that it was not there.
Potato Clock | 1.6-2.2 Terracotta m=2a1a10 wart16*.6 nose=c saddle=a @4,12,24 | I must get up at eight, it says. I must get a potato clock.
Night Shift | 1.8-2.6 Navy m=f0a030 lamp=a *row8*.9 band*.6 nose=a @10,13,19 pack2-4 | They were digging up the corridor. They had a little tent, and a brazier, and a sign. In the morning there was no hole, and there was no corridor.
Snuffler | 1.6-2.4 Moss m=e8e0c0 nose=c nose1.3 tusk=a silt.3 @17,24 nosy | It knew what I had had for dinner on Tuesday. It was very interested in the Wednesday.
Buried Treasure | 1.8-2.6 Honey m=c02020 damask5*.6 film.5 rough.2 nose=a tusk=a @9,18,13 rare shy | X.
Digger's Rest | 1.8-2.6 Clay m=f0e8d8 nose=b saddle=a wrinkle18*.8 @24,18 asleep | A pub. I went in. It turned over.`).map(l => l.replace(' plate1 ', ' ').replace(' ear1 ', ' ')),
  mop: L(`
Best in Show | 1.8-2.8 Milk m=f0c0d8 coat=a bow=a tail=a silk30 @7,16 bold | She has been blow-dried. She has been told. There was another dog, once, and we do not speak of it.
Hearth Rug | 2-3 Brick m=e8c890 coat=b fade*.6 tail=b @20 asleep | I have wiped my feet on him. He said not to mention it.
Yes Man | 1.4-2.2 Honey m=ffffff coat=c tail=a tail1.4 @1,15,7 follow pack2-4 common | Whatever I say. I said that the earth was flat. He said, as a pancake, sir, and it is not even our planet.
Floor Mop | 1.6-2.4 Ash m=c8c8b8 coat=a coat1.2 tail=b clear.3 silt.2 @4,9,11 pack2-5 | Wet, and pleased to see one.
Bell-ringer | 1.8-2.6 Copper m=f8e8b0 coat=b horn=a lamp=a @8,12 sings | He pulls the rope, and he goes up with it.
Chimney Brush | 1.8-2.8 Coal m=f0f0f0 coat=c coat1.4 fur1.3 rough.9 tail=a @20,3,10 bold pack1-3 | There were pink cushions, in this room, before it was let in.
Wig | 1.2-1.8 Pearl m=8a8078 coat=a fur=1 crimp1 tail=b @15,7,21 pack3-6 | It has been in the court of appeal, on somebody else.
Fetch | 1.6-2.4 Leaf m=f0f0a0 coat=c tail=a @24,23,1 thief follow | It brought me a stick. It brought me a bigger stick. It has brought me part of the car.
Knots | 1.8-2.6 Plum m=f0d0a0 coat=b coat1.3 tail=b tort5*.6 @16,13 sulk | I had a comb in there yesterday, and a man looking for the comb.
Tassel | 1.2-1.8 Wine m=f0c850 coat=a tail=a tail1.6 bow=a barber8*.6 @7,2,21 pack3-7 | They hang on to the edge of the curtain by their teeth. Somebody tied them back like that.
Wolf in Sheets | 2.6-3.8 Linen m=5a5a68 coat=b horn=a eyelit1 *marks2*.8 l=ffd040 tail=b tail1.3 @6,14,18 hunt | What big eyes. I got as far as the eyes.
Unmade Bed | 2.4-3.4 Bluebell m=ffffff gingham5*.6 coat=a wrinkle14*.8 tail=b @6,14 asleep rare | Nobody has made it, on principle.
Bottle Brush | 1.2-1.8 Mint m=ffffff coat=c fur1.4 tail=a tail2 rough.2 @4,9 pack2-5 bold | Goes in. Goes round and round. Comes out again very cross.
Highland Fling | 1.8-2.6 Moss m=c83020 tartan5*1 coat=a horn=a tail=a @7,24 sings pack2-4 | It threw itself. It has been measured, and it is a record.
Doormat | 1.8-2.6 Custard m=2a1a10 news2*.9 coat=b coat.7 fur.7 rough.9 @0,1 sulk | WELCOME, it says. It does not mean it. It has been trodden on by better people.
Black Dog | 3-4.6 Tar rough.05 m=2a2a3a coat=b eyelit.6 l=8aa0ff tail=b @13,18,19 follow rare | It came and lay on the end of the bed. It is no trouble. It does not bark. It is only rather heavy, and I could not get up.
Candlewick Bedspread | 1.6-2.4 Peach m=ffffff line9*.7 coat=a quilt9*.8 tail=b @6,14 pack2-3 asleep | One picks at it, when one is ill. It has bald places in the shape of my having had measles.
Shampoo and Set | 1.6-2.4 Lilac m=ffffff coat=c coat1.2 bow=a film.4 tail=a @9,16 nosy pack2-3 | Been anywhere nice?
Haystack | 2.6-3.8 Gorse m=c89030 coat=b coat1.4 g1.3 leaf1 tail=b tail.6 @24 asleep pack1-3 | There is a needle in him. He knows where it is. It is why he walks like that.
Permanent Wave | 1.6-2.4 Marmalade m=6a2a10 mackerel7*.7 coat=c tail=a silk18 @9,16,7 bold | It is not coming out. It has been under the dryer since Thursday.
Fringe Theatre | 1.4-2.2 Night m=e84080 coat=a coat1.3 bow=a horn=a @21,14 pack3-5 bold | It is done entirely in the dark, in a cupboard, and there is a discussion after.
Ash Bin Terrier | 1.4-2 Gloaming m=c8b8a0 coat=c tail=a patch5*.8 @3,20,13 guard pack2-4 | Everything he can see is his. Everything he cannot see he barks at until it is.
Snow Plough | 2.4-3.4 Frost m=5a90c0 coat=b coat1.2 lamp=a tail=b film.3 @22,0 bold | One hears it in the night, and in the morning somebody has written a rude word in what is left.
Stair Rod Collie | 1.6-2.4 Magpie m=c8a050 saddle*1 coat=a tail=a @1,14,24 parade pack2-5 | He likes us all to be on the same step.
Muff the Magic | 1.4-2 Teal m=f0e0a0 coat=c horn=a tail=b *hem*.5 @17,24,9 rare nosy | It has got one trick, and that is that it is still a dog at the end of it.`).map(l => l.replace(' fur=1 crimp1 ', ' ').replace(' leaf1 ', ' ').replace('Muff the Magic', 'Conjuring Terrier')),
  hoover: L(`
Front Room | 2-3 Brick m=f0d8a8 damask5*1 hose=a tail=a @1,2,7 | For best. It has got covers on, and a cover on the covers.
Dust to Dust | 2.4-3.6 Ash m=e8e8e8 hose=b fur=a rough.95 silt.4 @8,19,14 pack1-3 | Does the crypt, when everybody has gone, with a small attachment.
Aunt Eater | 2.2-3.2 Lilac m=f8f0ff china6*.6 hose=a handle=a ear=a @6,16,2 bites | We used to have five. There was a sixth who was no relation, but she was slow.
Bag for Life | 2-3 Tweed m=2a1a10 patch4*1 hose=a tail=a @11,1,14 pack2-3 common | It is full. It has been full since the war.
Beater Bar | 2.4-3.4 Teal m=f0c040 streak6*.8 hose=b button=a lamp=a *tips5*1 rough.12 @1,19,10 bold | Beats, as it sweeps, as it cleans, as it goes through one's sandwiches.
Turkey Rug Pig | 2-3 Blood m=3a4a8a damask6*1.1 hose=a ear=a fur=a @7,2,20 pack2-4 | It is a pig, or it is a rug. I have been under it, and it is both.
Wind Bag | 2.2-3 Peach m=8a3a4a hose=b hose1.4 g1.3 fade*.4 @15,7,21 sings | I will be brief, it said.
Sunday Best | 1.8-2.6 Navy m=ffffff spot9*.9 hose=a button=a tail=a @8,4 pack2-3 | A clean one, every week. I will not say of what.
Elephant's Foot | 2.8-4 Dove m=5a5a5a crackle8*.6 hose=a hose1.3 ear=a ear1.4 wrinkle16*1.2 @15,24,1 | There are walking sticks in it. He says that they do not hurt so long as he does not laugh.
Hedge Fund | 2-2.8 Leaf m=f0e060 hose=b fur=a fur1.4 tail=a silt.2 @24,17 thief | It has had an acorn off me, and it says that there is a great deal of interest.
Stove Polish | 2-3 Anthracite m=ff7030 hose=a rough.05 *hem*.7 l=ff7030 handle=a @10,20,3 pack1-3 | One can see one's face in the side of it, going past, looking tired.
Sleeve Board | 1.8-2.6 Linen m=c07850 hose=b stitch7*.6 tail=a @16,9 pack2-4 | It has never been any use to anybody, and it falls out whenever one opens the door.
Bubble Bath | 1.8-2.6 Seaglass m=ffffff spot14*.7 clear.7 film.8 hose=a hose.8 g1.2 @9 pack2-5 | Do not let it go up the plug.
Ottoman | 2.6-3.6 Mulberry m=f0c860 damask5*.9 quilt8*1 hose=a tail=a button=a @7,6,2 asleep | It was an empire. Now one puts one's feet up on it.
Snoring Husband | 2.8-4 Gravy m=e8d0b0 hose=b hose1.2 fur=a g1.3 @6,18,20 asleep sings | One pokes him, and he stops, and one lies there waiting for him to start.
Parcel Bag | 2-2.8 Biscuit m=c02020 stitch4*.9 hose=a handle=a crumple10*.8 @1,15,14 follow | It has been round to the neighbours. The neighbours are out. It will try again on Tuesday.
Sniffer | 1.8-2.6 Ginger m=ffffff hose=a hose1.5 ear=a tail=a @0,13,4 nosy | Anything to declare? I declared a cheese.
Wedding List | 2-3 Milk m=e8b0c8 lace7*1 hose=b tail=a film.3 @8,16,4 pack1-2 | Two toasters, and a set of these.
The Great Unwashed | 2.4-3.4 Peat m=a89a70 drip4*.8 hose=a silt.6 wrinkle20*.7 @11,17,3 pack3-6 | They have come about the bath. They are not in favour of it.
Ectoplasm | 2.2-3.2 Pearl hose=b hose1.3 clear.95 glass2 film.7 *belly*.5 @8,13,6 high rare | Is there anybody there? There was a pause. It said that it had been going to ask me that.
Leaf Blower | 2-2.8 Marmalade m=2a2a2a hose=b lamp=a button=a rough.2 @24 bold pack1-3 | Half past seven, on a Sunday.
Pouffe | 1.6-2.2 Rose m=f8e0e8 quilt7*1.1 hose=a hose.8 g1.4 button=a @6,7,16 pack2-4 asleep | It is what the noise is, when one sits on it.
Laundry Bag | 2-3 Bluebell m=ffffff gingham6*.8 hose=a tail=a @9,14,16 pack2-4 | It has got my other shirt in it. I can see the arm. The arm is waving.
Night Vacuum | 3-4.6 Ink m=4a4a68 hose=b hose1.4 rough.4 eyelit.5 fade*.5 @13,19,18 hunt rare | It leaves a clean stripe. I followed the clean stripe. At the end of the stripe there was a boot, and it was very clean.`),
  bear: L(`
Counterpane | 1.8-2.8 Bluebell m=f8f0e0 patch4*1 quilt12*1 @6,14 pack3-7 common | Eight legs, and it tucks in all of them.
Chesterfield | 2.6-3.8 Tobacco m=2a1408 stud=a quilt9*1.3 rough.2 @15,7,1 asleep pack1-3 | Buttoned. I found four pins, a comb and a man called Desmond down the side.
Boxing Glove | 1.8-2.6 Poppy m=ffffff stitch5*.9 rough.12 g1.2 @23,10 bold pairs | Seconds out.
Water Wings | 1.6-2.4 Lemon m=e84040 barber7*.9 film.5 clear.5 rough.06 @9 pack3-6 | They go down with one, very buoyantly.
Moss Piglet's Cousin | 1.4-2.2 Moss m=e8e8a0 fur=a tuft=a wart16*.6 silt.3 @17,24 pack4-9 common | Boil it, freeze it, leave it on a windowsill for thirty years. How do you do, it says.
Meringue | 1.4-2.2 Milk m=f0d0b0 crackle7*.4 tuft=a rough.9 @4,22 pack3-6 | Hard outside. Inside it is nothing at all, and sweet.
Tank Corps | 2.4-3.6 Olive m=2a2a1a plate=a stud=a spot7*.8 rough.6 @0,3,13 parade pack3-5 | They do not go round things.
Eiderdown | 2.2-3.2 Rose m=fff0f0 damask6*.6 quilt8*1.3 g1.3 @6,22 asleep pack1-3 | I had one arm in it. I had to be woken by the winch.
Armadillo Sofa | 2.6-3.6 Bottle m=f0d080 plate=a plate1.3 tartan5*.7 @7,1,20 guard | Three seats and it will not let anyone have one.
Christmas Pudding | 1.8-2.6 Gravy m=ffffff freckle12*.9 drip2*1 tuft=a *hem*.8 l=60a0ff glaze*.3 rough.1 @4,20,23 rare | On fire, very quietly, all over, in blue. There is a sixpence in it.
Bolster | 1.6-2.4 Linen m=6080b0 line10*.8 l1.2 quilt6*.7 @6,14,11 pack2-5 | Goes down the middle of the bed. It takes no sides.
Hassock | 1.4-2 Blood m=f0d890 stitch7*1.1 quilt10*.9 tuft=a @8,15 pack5-9 | Worked by the ladies of the parish. They are very comfortable to kneel on, and they go to the front, a foot at a time, while one is praying.
Studded Collar | 2-3 Tar m=c8c8d0 stud=a stud1.4 band*.7 rough.06 @13,18,10 guard pack2-3 | A softy, really. One has to get past the collar.
Bun in the Oven | 1.6-2.2 Honey m=8a4a18 fade*.8 glaze*.3 rough.1 *belly*.7 l=ff9040 @10,4,20 pack3-6 | They get bigger. I shut the door, very gently, and I went and sat down.
Ice Bun | 1.6-2.2 Frost m=ff90b0 drip3*1 film.4 rough.08 @22 pack3-7 | With a cherry. The cherry is how it breathes.
Michelin | 2-3 Milk m=2a2a2a ring5*.7 rib6*1.4 rough.5 g1.3 @10,13,24 bold | He is a very jolly man, he is made of tyres, and he took one of mine.
Dressing Gown | 2-2.8 Brick m=2a3a6a tartan6*1.1 fur=a tuft=a @20,6,1 pack1-3 | Has not got up yet. It is four in the afternoon, and there is egg on it.
Lamp Bear | 1.8-2.6 Heather lamp=a *row8*1.1 l=ffd8a0 quilt12*.7 @13,24,17 parade pack3-6 | Four little lamps to a side. They go to see each other home, and then the other one has to be seen home.
Space Suit | 2.2-3 Ash m=e06020 plate=a stitch6*.6 rough.5 film.3 @0,22,14 nosy | He tapped on my visor. I tapped on his. There was somebody in there, tapping back.
Rock Cake | 1.4-2 Terracotta m=2a1408 freckle9*.9 wart10*1.2 rough.95 @4,24,3 pack3-6 | I broke a tooth. It was very sorry. It gave me one of its own.
Beanbag | 1.8-2.6 Marmalade m=ffffff spot5*.9 g1.4 quilt5*.5 @23,6 asleep pack2-3 | One gets in quite easily.
Velvet Cushion | 1.6-2.2 Wine m=f0d060 fade*.3 tuft=a tuft1.4 silk26 quilt7*.8 @7,8,21 pack2-4 | There ought to be a crown on it. It keeps looking up, to see if there is one.
Fairground Prize | 2.4-3.4 Flamingo m=ffffff dice5*.8 fur=a tuft=a tuft1.3 @23,24 rare follow | Three hoops for sixpence. I won it. It has not let go of my hand.
Concrete Mixer | 2.8-4 Dove m=f0c040 plate=a stud=a barber6*.7 wart12*.6 @3,10,11 bold | Round and round. If it stops it sets.
Hot Water Bear | 1.8-2.6 Rust m=f0e0d0 knit18*1 clear.4 *belly*.6 l=ff8050 @6,20 follow asleep pack1-2 | I had cold feet. I had them for about a minute and a half.`).map(l => l.replace('Michelin |', 'Spare Tyre |')),
  pango: L(`
Artichoke | 1.8-2.8 Leaf m=8a4a7a fade*.6 scale=a @4,24 pack1-3 | One takes off the leaves, one at a time, and dips them. In the middle there is a very annoyed face.
Slate Roof | 2.2-3.4 Slate m=6a7a4a scale=b scale1.2 silt.2 @14,0,24 pack1-3 | A slate came down in the night. In the morning it came back for it.
Fir Cone | 1.4-2.2 Tobacco m=e8c890 scale=a scale1.3 grain30*.8 @24,20,14 pack2-5 common | Open, it will be fine. Shut, it will rain. Rolling at one down the stairs, there is some other kind of weather.
Roller Shutter | 2-3 Pewter m=c83020 scale=b band*.7 rough.12 lamp=a @1,13,10 guard | CLOSED. BACK IN FIVE MINUTES.
Bookkeeper | 1.8-2.6 Biscuit m=202a4a scale=a news6*.8 ear=a @15,2 pack1-3 | Every scale is a page. He turned over a new one while I was there.
Coat of Mail | 2-3 Linen m=c02020 scale=b stitch5*.9 @1,15 follow | It is made of letters. One of them was mine. I had never sent it. I thought that I had never sent it.
Petticoat Lane | 1.6-2.4 Rose m=ffffff lace7*.9 scale=a scale1.4 hem.12 ear=a @16,14 pack2-4 | Everything one-and-six.
Ammunition | 2-3 Olive m=e8c050 scale=a spike=a spike1.3 rough.2 @3,13,18 guard | It rolls up, and one gets down, and one counts to five, and it says, boo.
Roast Chestnut | 1.4-2 Marrow m=f8e8c0 scale=b fade*.6 rough.08 *veins*.6 l=ff8030 @20,24,4 pack2-5 | Pop.
Crazy Paving | 2.2-3.2 Terracotta m=e8d8c0 scale=b tort5*1 silt.4 @24,11 asleep pack1-3 | I walked up him to the front door.
Lamellar | 2-2.8 Petrol m=f0d060 scale=a film1 rough.05 lamp=a @12,7,8 rare | A knight, a very small one, inside a large number of spoons.
Playing Cards | 1.6-2.4 Milk m=d02030 dice5*.9 scale=a rough.2 @7,23,18 thief pack1-3 | It is only a pack of cards. It had five aces, and they were all sharp.
Coal Hod | 2-2.8 Coal scale=a scale1.2 *veins*.8 l=ff6020 ear=a @3,10,20 pack1-3 | Rakes itself out.
Rolling Pin | 2-3 Custard m=fff8e8 scale=b scale.7 grain22*.6 ear=a @4 bold pack1-2 | I had only been out to look at the moon, I said. There is no moon, she said.
Snow Tyre | 2-2.8 Tar m=a0c8e8 scale=b wart12*.8 film.3 @22,0 pack1-3 | It gets a grip. I wish that I could.
Pine Kernel | .8-1.2 Honey m=5a2a10 scale=a rough.2 @17,24 shoal10-16 | They come down when somebody shakes the tree. I had not shaken the tree.
Medal Ribbon | 1.8-2.6 Navy m=e83040 barber8*1 scale=b lamp=a rough.1 @12,15,7 bluff | For gallantry. He would rather not talk about it, and then he does, until Thursday.
Fish Out of | 1.8-2.6 Pearl m=5a90b0 mackerel7*.8 scale=a film1 clear.3 rough.05 @9,13,4 sulk | It has scales, and it has been put in with the fur. We had words about it at the committee.
Thatch | 2-3 Gorse m=6a5a2a scale=a scale1.5 streak9*.7 silt.3 @24,14 asleep pack1-2 | Chocolate box. There are mice in him, and he charges them.
Tin Soldier Ant-eater | 1.6-2.4 Poppy m=f0d050 scale=b saddle*.9 rough.08 spike=a @23,19 parade pack3-6 | They were ants when they were called up.
Verdict | 2.4-3.4 Ink m=e8e0d0 scale=a ear=a fade*.4 spike=a rough.3 @15,8,13 still rare | We find the defendant. That was the whole of it. They had been looking for me.
Banana Skin | 1.6-2.4 Lemon m=4a2a10 freckle12*.8 scale=a scale1.3 @1,4,23 pack1-3 | I saw it. I walked round it. I stepped back to look at it, and there was another.`),
  tortoise: L(`
Pie Crust | 1.6-2.6 Honey m=fff0c0 dome=a glaze*.3 rough.12 crackle6*.5 *belly*.5 l=ffa050 @4,20 pack1-3 | There are four and twenty in it. He has been told that he must on no account be opened.
Desirable Residence | 2.6-3.8 Brick m=f0e8d8 dome=d chimney=a lamp=a *windows3*1.2 l=ffe0a0 @24,1,0 rare | Compact. In need of some modernisation. Moves in a fortnight.
Upholsterer's Button | 1.6-2.4 Mulberry m=f0d060 dome=b quilt9*1.2 @7,16,6 pack1-3 common | Pull it, and the whole of the other side comes up.
Mossback | 2.2-3.4 Moss m=c8d880 dome=a moss=a moss1.4 silt.4 @24,17,9 asleep pack1-3 | There is a picnic going on, on top. I was waved at.
Tin Hat | 1.6-2.4 Olive m=2a2a1a dome=c rough.3 wart16*.4 @3,13,0 guard pack2-4 | He put his head out, when it stopped, to see if it had stopped.
Porcelain Tureen | 1.6-2.4 Milk m=3060b0 china4*1.1 dome=b rough.04 glaze*.3 @4,7 pairs | It is soup. No, he says. It is not soup. Everybody thinks that it is soup.
Umbrella Stand | 1.8-2.6 Bottle m=e8d080 dome=c spur=a spur1.2 damask6*.6 @0,1 pack1-2 | He has had his shell in the hall since it began to rain, and that was before the oceans went.
Leadlight | 1.8-2.6 Iris m=f0c040 net5*1.1 dome=b film.7 clear.7 *veins*.7 l=ffd0a0 @8,5 rare | With the light behind him he is Saint Peter, and a fish, and the donor's wife.
Hearthstone | 2-3 Slate m=ff8040 dome=a crackle7*.8 *veins*.7 l=ff7030 rough.8 @20,10 asleep pack1-3 | Warm for days. One moves him about the bed with a pole.
Snuff Colour | 1.4-2 Tobacco m=f0e0b0 dome=c tort6*1 rough.08 @15,14,2 pack2-4 | He was a comb, on his mother's side.
Lodge | 2.4-3.4 Peat m=c8b080 dome=d wood4*.7 chimney=a moss=a lamp=a *windows3*.9 @24,17,13 guard rare | One rings. There is a long pause. He asks if one has shut the gate.
Pressure Cooker | 1.8-2.6 Pewter m=c02020 dome=a chimney=a rough.06 ring5*.4 @10,4 bluff pack1-2 | Fsss. Fsss. I have stood behind the door, and I have come out, and I have gone back behind the door.
Snow Dome | 1.6-2.4 Frost m=ffffff dome=b clear.9 glass1 film.6 spot16*.6 @22,23 pack1-3 | One shakes him. There is a little house in there, and it is snowing. A light goes on in the little house, and somebody comes to the window, and he is as tall as this.
Helmet Law | 1.8-2.6 Navy m=f0f0f0 dome=c spur=a rough.05 band*.5 @13,1 parade pack2-4 | Evening, all.
Bandstand | 2.4-3.2 Mint m=ffffff barber10*.9 dome=d lamp=a *hem*.8 chimney=a @24,21 sings rare | Selections. If wet, in the church hall.
Geological Survey | 2.4-3.6 Clay m=e8d8b0 dome=a band*.5 marble4*.8 wart14*.6 g1.2 @3,17,24 asleep | I took a core. It was limestone, and shale, and limestone, and then it said ow.
Pincushion Tortoise | 1.6-2.2 Poppy m=f8f0d0 dome=b spur=a spur1.5 stitch6*.7 quilt12*.7 @16 guard pack1-3 | Every pin in him marks a town. He has been to all of them.
Hot Cross | 1.4-2 Marmalade m=fff8e8 dome=a glaze*.3 rough.08 net2*1 @4,8,10 pack3-6 common | One a penny. Two a penny. They were quite clear that there was no question of three.
Racing Tortoise | 1.4-2 Lemon m=101010 dome=c streak6*1 rough.05 lamp=a @1,23,24 bold pack2-4 | He is still in it. He says that the hare has peaked.
Tomb of the Unknown | 2.8-4 Bone m=6a6a60 dome=d lamp=a crackle5*.5 moss=a rough.95 *windows1*.6 @8,18 rare still | There was a wreath. The card said, See You Soon.
Bald Uncle | 1.8-2.6 Peach m=f0c8a0 dome=c rough.05 freckle8*.6 fur.5 @7,20,2 pack1-2 | He combs it across.
Trifle Bowl | 1.6-2.2 Trifle dome=b clear.8 film.5 band*1 rough.05 @4,22,6 pack1-3 | Sherry at the bottom. He walks as though there were sherry at the bottom.
Woolsack | 2-2.8 Blood m=f0e8e0 dome=a quilt6*1.1 stitch6*.5 @15,12,7 asleep | The whole of the law is sitting on him. He has stopped noticing.
Garden Shed | 2.4-3.4 Olive m=c8a070 dome=d wood3*.9 chimney=a silt.3 @24 shy pack1-2 | He goes down there after supper. One is not to ask. He comes back smelling of paraffin, and happy.`),
};
