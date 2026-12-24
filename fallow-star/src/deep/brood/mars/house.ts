import type { Sheet } from '../census';
const L = (s: string) => s.trim().split('\n');
/** From the Census of the House, kept by E. Wren. Household: what was furniture when one went to bed */
export const HOUSE: Sheet = {
  clock: L(`
Eight-day | 2-3 Tobacco m=f0e0b0 case=a grain26*.8 bell=a tail=a @12,1,15 parade pack1-2 | He is wound on a Sunday. By the Saturday he is walking with one hand on the wall.
Cuckoo, Deceased | 1.4-2.2 Moss m=c89850 case=b bird=a wood6*.7 @2,14,12 sings pack1-3 | The little door opens, and there is a pause, and the little door closes.
Station Clock | 1.8-2.8 Bottle m=f8f0d0 case=c lamp=a *rings3*.8 rough.2 @13,1 bold | Ten to three. He has been ten to three since they took up the line.
Travelling Clock | 1-1.6 Brass m=f8f0e0 case=d rough.06 film.4 bell=a @14,6,1 pack1-3 common | He goes everywhere, and he is on home time, and he will not be told.
Alarm | 1.2-1.8 Poppy m=f8f8f0 case=c bell=a bell1.4 rough.1 @6,14,12 bold sings pack2-4 | Six o'clock in the morning is not an hour. It is an accusation.
Water Clock | 1.6-2.4 Verdigris m=e8f0e0 case=d drip5*.9 rough.2 tail=b @9,12,10 | Drip. That was one of yours, he says. Drip.
Mourning Clock | 2-3 Ink m=c0a860 case=a finial=a lace9*.5 @8,12,18 still rare | Stopped at the moment. I asked at which moment. He looked at my watch.
Governess Clock | 1.8-2.6 Navy m=f8f0f0 case=b tail=a tail1.3 stitch10*.5 @6,15,12 follow | It is time. It does not say for what. One finds that one has washed.
Sundial, Indoors | 1.6-2.4 Bone m=6a6a58 case=c finial=a rough.95 wart12*.4 @12,24,5 sulk pack1-2 | He is right on a sunny day, and there has not been one, and he knows it.
Factory Hooter | 2.2-3.2 Rust m=1a1008 case=d lamp=a bell=a grain30*.7 @10,3,12 parade pack2-3 | Clocks on. Clocks off. In between he is a clock, and is paid for it.
Pocket Watch | .9-1.4 Honey m=ffffff case=c rough.04 film.6 tail=b @14,12,15 pack2-6 common | Late, he says, and runs off, and it turns out that he meant himself.
Astronomical | 2.6-3.8 Night m=f0d060 case=a finial=a finial1.3 *stars16*.8 l=ffe8b0 rosette5*.5 @12,14,8 rare | Shows the moon, the tides at a place called Margate, and which of us is next.
Metronome's Father | 1.8-2.6 Marrow m=e8d0a0 case=b tail=a tail1.6 wood5*.9 @21,12 parade | His boy went into music. He has been very steady about it.
Carriage Lamp Clock | 1.8-2.6 Anthracite m=f0d060 case=d lamp=a lamp1.3 *windows2*1.1 l=ffd890 @13,1,0 follow pack1-2 | He sees one to the gate, and tells one what time that was.
Clocking-off | 1.6-2.4 Ash m=c02828 case=a crackle6*.6 rough.8 tail=b @19,11,3 asleep | He struck four and lay down.
Grandmother | 1.8-2.6 Rose m=f8f0f0 case=a china5*.7 bell=a tail=a @6,7,16 pairs pack2-2 | Shorter than he is, and faster, and she has always been five minutes in front and has never once said so.
Ice Clock | 1.8-2.6 Frost m=6a98c0 case=d clear.7 film.6 rough.05 @22,12 rare still | There is nothing the matter with him. It is the time that has frozen.
Bomb, Allegedly | 1.2-1.8 Tar m=e03030 case=c lamp=a *tips3*1.4 l=ff3020 @3,13,12 bluff pack1-2 | Tick, he says, tick, and one runs, and he runs too, because nobody has told him either.
Late Uncle Clock | 2-3 Bone m=3a3028 case=b bird=a crackle8*.7 *windows2*.5 @18,8 rare follow | He strikes thirteen for company.`),
  chair: L(`
Kitchen Chair | 1.6-2.4 Custard m=8a6a40 wood5*.9 seat=a rail=a @4,1,11 pack2-5 common | One leg short. It has asked me whether I have seen it.
Carver | 1.8-2.8 Marrow m=c02838 seat=b rail=b arm=a rough.08 @7,1 guard pack1-2 | He sits at the head. If one moves the table he moves with it.
Musical Chair | 1.6-2.2 Rose m=f0c860 seat=a rail=c gingham7*.8 @21,7,23 bold parade pack5-9 | When the music stops there is one too few, and it is they who do the sitting.
Electric | 2-3 Anthracite m=c8a870 seat=b rail=a lamp=a *veins*1.2 l=a8d0ff arm=a @13,10,18 guard rare | Please, he says. Sit.
Deckhand | 1.6-2.4 Milk m=2a6ab0 barber8*1.1 seat=c rail=a @24,9,5 bluff pack2-4 | He goes up the wrong way round, with a finger in him.
Commode | 1.6-2.2 Gravy m=f0e0d0 seat=b skirt=a damask6*.7 @9,14,6 shy pack1-2 | Nobody mentions it. He is very grateful that nobody mentions it. We passed him, and we all looked at the ceiling.
Rocking | 1.8-2.6 Tobacco m=e8c080 seat=c rail=b wood5*.8 @20,14,6 follow | It was rocking when I came in. I sat in it. It went on at exactly the same speed.
Bath Chair | 2-2.8 Tar m=c8b890 seat=c rail=a arm=a skirt=a rough.2 wrinkle14*.5 @9,1,24 pack1-2 | He is pushed about by a nurse. There is no nurse. He gets along at quite a rate.
Dentist's | 2-3 Mint m=ffffff seat=b rail=c arm=a lamp=a *row4*1 rough.08 @9,16,13 hunt | This will not hurt. He is speaking for himself.
Antler Lodge | 2.2-3.4 Peat m=e8dcc0 seat=c antim=a antim1.3 fur.7 rail=b @24,20,7 rare guard | He was shot, and he was stuffed, and he was made into a chair, and one does feel that he has a point.
School Bench | 1.8-2.6 Marmalade m=2a1a10 seat=a rail=a wood5*.8 news2*.4 @6,15 pack3-6 parade | E.W. was here. I had thought that they would have sanded that off.
Throne, Second Best | 2.4-3.4 Blood m=f0c850 seat=b rail=c rail1.3 arm=a spike=a damask6*.9 @7,8,12 rare bluff | The best one is away being mended. He has said so for two hundred years.
Bar Fly | 1.4-2 Wine m=e8e0d0 seat=c rail=a rough.1 leg=b leg1.4 @18,21 asleep pack1-3 | He has been thrown out of better places, by the scruff, and it shows in the upholstery.
Dressing Table Stool | 1.2-1.8 Lilac m=ffffff lace7*.8 skirt=a skirt1.4 seat=b @6,7,16 pack1-3 | It has been sat on by a great beauty. It tells one, a little breathlessly, how much she weighed.
Ejector Seat | 1.8-2.4 Olive m=f0c020 streak6*.6 seat=a rail=a spike=a lamp=a @14,10,23 bold | I sat down.
Wicker | 1.6-2.4 Honey m=fff0d0 seat=c rail=b crumple16*.6 grain18*.9 @5,24 sings pack2-4 | Creaks. It creaks when one sits, it creaks when one gets up, and at three in the morning it creaks to see if one is awake.
Waiting Room | 1.6-2.4 Bottle m=c8a060 seat=a rail=c rough.4 @13,15,9 still parade pack6-10 | They sit round the walls. One comes in, and they all look up, and it is not their name.
Confessional | 2.2-3 Damson m=e8c890 seat=b rail=c arm=a skirt=a net6*.4 @8 rare | Go on, it says. It is a very comfortable chair, and I was in it for an hour and a half.
Porter's Hooded | 2.2-3.2 Moss m=e8d080 seat=c rail=c rail1.4 arm=a quilt9*.8 @0,1 asleep guard | There is somebody in there, right at the back, under the hood. It is only the back.
Milking Chair, Three-legged | 1-1.6 Peat m=e8e0c8 seat=a leg=b wood5*.8 @11,24,4 pack2-4 | It is the only one of them that has never wobbled, and it is insufferable about it.
Ghost Chair | 1.8-2.6 Pearl m=ffffff clear.92 glass2 film.6 seat=b rail=b @7,22,8 rare pairs | One puts a hand on the back of it to pull it out, and there is a hand there already.`),
  boot: L(`
Left Wellington | 1.6-2.4 Bottle m=e84030 shaft=a rough.1 @0,11,24 pack1-3 common | They are all left ones. I have been over the whole house with a torch, and there is not a right.
Seven League | 3-4.6 Tobacco m=f0d060 shaft=b spur=a stitch9*.6 @13,1,12 bold rare | It takes one step, and there one is, with a hand up, saying something to nobody.
Dancing Pump | 1-1.6 Ink m=ffffff shaft=c bow=a rough.03 film.4 @7,21 pairs pack2-2 bold | Slow, slow. Quick, quick, off the edge.
Army Issue | 1.8-2.6 Tar shaft=a stitch12*.5 rough.3 leg1 @0,3,13 parade pack6-12 | One can hear them on the gravel. There is no gravel. They have brought it with them.
Baby Shoe | .8-1.2 Sky m=ffffff knit22*1 shaft=d bow=a @6,14 shy pack2-4 | Dipped in bronze, the one. The other one got away.
Hobnail | 1.8-2.8 Peat m=c8c0b0 shaft=b wart18*.6 spur=a @11,3,24 guard pack1-3 | He kicks sparks off the step, to see where it is.
Skating Boot | 1.4-2 Milk m=6090c0 shaft=c spur=a spur1.4 film.3 rough.15 @22,9 pairs pack2-2 bold | Two of them, going round in the dark, very close. There is a small crack that goes round after them.
Riding Boot, Hon. | 2-3 Marrow m=f0e0c8 band*.4 shaft=b shaft1.2 rough.04 @1,7,24 bluff | Out of the way, he says. He is not talking to one.
Carpet Slipper | 1.2-1.8 Brick m=e8d0a0 tartan6*1 shaft=d fur.6 @20,6,1 asleep pack2-3 | There is a foot-shaped place in it. It is still warm, and nobody has been in.
Bride's Shoe | 1-1.6 Pearl m=f8e0e8 lace8*.9 shaft=c bow=a bow1.4 film.6 @8,16 rare follow | It was tied on to the back of the car. I had not been to a wedding. It has clattered after me since Tuesday.
Diver's Boot | 2.2-3.2 Pewter m=c89040 shaft=a shaft.8 g1.3 rough.4 @9,18 still pack1-3 | Lead in the sole. He knows where he stands.
Winkle Picker | 1.4-2 Teal m=f0e060 shaft=c shaft1.1 rough.06 *hem*.4 @13,21,23 bites pack1-3 | It goes round the corner before he does.
Gardener's Other Boot | 1.8-2.6 Peat m=a8c060 shaft=b silt.6 lamp=a @24,17,11 thief | Something has nested in the toe. It pays rent, in worms.
Lost Property Boot | 1.6-2.2 Rust m=f0f0e0 news3*.6 shaft=a @13,14,1 sulk pack1-4 | It has got a label on it with my name and the wrong size.
Old Woman's | 3-4.4 Mulberry m=f0e0b0 shaft=d shaft1.4 lamp=a *windows4*1 l=ffd890 stitch7*.6 @23,4,6 rare guard | There are a great many children in it, and she comes to the tongue and asks if I would like some.
Football Boot | 1.3-1.9 Gorse m=2a1a10 barber7*.7 shaft=c stitch6*.6 silt.3 @24,23 bold pack3-6 | Shot, everyone says. It was the lamp.
Galosh | 1.4-2 Tar m=8a8a98 rough.03 glaze*.4 shaft=d clear.2 @0,9 pack2-5 | It goes on over the top of whatever one has got on already. It has been over the bonnet twice.
Gum | 1.4-2 Flamingo m=ffffff shaft=a clear.4 film.4 rough.08 @19,23 sulk | Stuck to the underneath of something, and will not say what.`).map(l => l.replace(' leg1 ', ' ')),
  stool: L(`
Bar Stool | 1.4-2.2 Wine m=c8c8d0 seat=a leg=c rough.1 @18,21 pack2-5 common | It is a long way up. It is longer down.
Dairy Stool | 1-1.6 Peat m=e8c890 seat=b leg=a wood5*.8 @11,4,24 pack2-5 common | Come over, he says, to nobody, in a voice for cows.
Accompanist's Stool | 1.4-2.2 Soot m=8a2030 seat=a leg=a quilt8*.8 skirt=a rough.06 @21 follow pack1-2 | Goes round and round until it comes off in one's hand.
Library Steps | 2-3 Tobacco m=f0d080 seat=c leg=c wood5*.7 @15 nosy pack1-2 | They will take one up to the book, and then they remember something they have to do.
Shooting Stick | 1.4-2.2 Tweed m=c8a060 seat=d leg=b leg1.4 @24,1 bluff | One leg. He leans on his opinions.
Dunce's | 1.4-2 Slate m=ffffff seat=b leg=c news3*.6 @6,15 sulk pack1-1 | He is in the corner. I asked what for. He said that he had got the answer to that wrong as well.
Pouffe-in-Waiting | 1.2-1.8 Rose m=f0e0c0 damask6*.8 seat=a skirt=a skirt1.4 @7,6 parade pack3-6 | She goes in backwards, and comes out backwards, and has never seen a room from the front.
Three-legged Race | 1.2-1.8 Lemon m=e04030 barber6*.9 seat=b leg=a @23,24 pairs bold pack2-2 | They have two legs each and one between them, and nobody has let go.
Anvil Stool | 1.6-2.4 Anthracite m=ff8030 seat=c leg=b lamp=a *tips4*.7 l=ff7a30 @10,3,20 guard | It has been hit, every day, for its whole life, and has taken a very upright sort of pride in it.
Toadstool, Actual | 1.4-2 Poppy m=ffffff spot6*1.2 seat=d leg=c skirt=a @17,24 asleep pack2-4 | A toad was sitting on it, and got up, and I was offered the seat. I said that I was getting out at the next one.
Cutty | 1-1.6 Ash m=5a4030 seat=b leg=a crackle7*.7 @20,4,8 pack2-3 | It was thrown at a clergyman. It has not been able to settle to anything since.
Foot Warmer | 1.2-1.8 Copper m=1a0a08 seat=c *belly*.9 l=ff8040 rough.1 @20,6,13 follow pack1-2 | Little brass box, full of cinders, and it wants to be liked.
Dressing Step | 1.6-2.2 Mint m=ffffff seat=a leg=c lace7*.7 skirt=a @16,14 pack1-3 | One stands up on it, and is pinned, and turns round, and is pinned.
Camp | 1.4-2 Olive m=e8d8a0 seat=d leg=b stitch6*.8 @0,24,14 pack2-4 | It folds. Then I fold.
Pedestal | 1.8-2.8 Bone m=6a5a50 marble4*.9 seat=c leg=c rough.06 @7,12,8 still rare | There was something on it. Nobody can remember what. We all still look up.
Ducking Stool | 1.8-2.6 Bottle m=8aa080 seat=a leg=b silt.5 drip5*.6 @9,24,18 hunt | If one floats, that proves it. If one does not, they are sorry.
Hot Seat | 1.4-2 Ember m=1a0a08 seat=b leg=a *hem*1 l=ff6a20 lamp=a @20,10,15 bites pack1-2 | And for one's special subject. I had not got one. I jumped up.`),
  book: L(`
Ready Reckoner | 1.2-1.8 Navy m=f0e8d0 page=a tail=a lines1 @15,2 pack3-6 common | Two and two. It looks them up.
Railway Timetable | 1.4-2 Custard m=2a2a2a news5*.9 page=b tail=b @13,15,1 parade pack2-5 | It flies past, and one sees that one has just missed it.
Bestseller | 1.4-2.2 Poppy m=f0d050 page=a tail=a film.4 rough.1 @15,14 bold pack4-8 | Everyone has got it. Nobody has got past page forty. There is a great deal of sand in it.
Slim Volume | 1-1.6 Lilac m=ffffff page=b tail=a quill=a @15,5 shy pack1-2 | Verse. Privately printed. It fell open at the one about his mother, and I read it, and I have written to her.
Accounts, Second Set | 1.4-2 Soot m=c02020 page=a tail=b clasp=a rough.5 @15,18,3 guard | That is not the one that I am to look at. I am to look at the other one.
Encyclopaedia, HAM to HEN | 2-3 Brick m=f0d080 stitch4*.4 page=a tail=a clasp=a @15 rare pack1-3 | It knows everything there is about hats, Hebrides and hedgehogs, and it steers one towards them.
Colouring-in | 1.2-1.8 Milk m=101010 lines1 patch4*.9 page=b tail=b @6,23,15 pack2-5 | It has gone over the edges.
Guide Book | 1.2-1.8 Terracotta m=f8e8c0 page=a tail=a lamp=a @1,7,15 follow pack1-3 | On your left. I looked to the left. It said, I beg your pardon, on your right, and that is when it got my lamp.
Sermons, Vol. IX | 1.6-2.4 Tar m=e8d8b0 page=a clasp=a tail=b rough.7 @8,15 asleep pack1-3 | Tenthly.
Scrap Album | 1.6-2.4 Tweed m=f0a0b0 patch6*1.1 page=b tail=a @14,6,15 follow | It would like something for its page. It took a corner off my map. It was the corner I was on.
Unread | 1.4-2 Leaf m=f0e8d0 page=a tail=a silk20 @15,14 still pack2-6 common | The pages have never been cut. It turned its face to the wall when I got out the knife.
Manual | 1.4-2 Olive m=ffffff news7*.7 page=b tail=b @10,3,16 nosy pack1-2 | Insert tab A. It has been looking for A for some time, and it has started looking at me.
Marriage Register | 1.8-2.6 Pearl m=8a2a3a lace7*.6 page=a clasp=a quill=a @8 pairs pack2-2 rare | Sign here, and here. There is a witness already. It is a spider.
Black Book | 1.6-2.4 Ink m=6a6a70 page=a tail=b clasp=a rough.9 *marks3*.6 l=ff3030 @13,18,15 hunt | I am in it. I have been in it since I was nine.
Recipe, Handed Down | 1.2-1.8 Biscuit m=8a4a20 drip5*.8 page=b tail=a @4,20 pack2-4 | Take a good handful, it says. It does not say of what, and it has got hold of my good hand.
Bird Book | 1.4-2 Seaglass m=f0c040 page=a tail=a tail1.3 plume14*.4 @24,15 nosy pack2-5 | WREN, it says. Small, brown, loud. I bought every copy.
Dictionary Corner | 1.8-2.6 Slate m=f0f0e8 news8*.8 page=a corner1 tail=b @15 bluff | It comes up and it says SESQUIPEDALIAN and it waits.
Flick Book | 1-1.5 Lemon m=101010 page=b tail=a barber9*.6 @23,6,15 bold pack2-5 | A man, running. If one lets it go quickly, something is running after him. If one does it again slowly, he has a rover.
Burnt Diary | 1.4-2 Coal m=ffb060 *hem*1.1 l=ff7a30 crumple9*.6 page=b tail=b @20,15 rare follow | It says, Dear Diary, and it says, dear God, and then it is all edge.
Overdue | 1.6-2.4 Blood m=f0e8d8 stitch3*.8 page=a tail=b lamp=a @15,1,13 hunt pack1-3 | It has come to be taken back. It was due in the spring, and at a pin a day that is the car.
Song Sheet | 1.2-1.7 Linen m=101010 line16*.8 page=b tail=a film.3 @21,8 sings shoal8-14 | They all know the first verse. In the second they look at one another.
Pop-up Castle | 1.8-2.6 Bluebell m=f0d060 dice5*.6 page=a tail=b *windows3*.9 lamp=a @23,6 rare guard | It opens, and there it all is, with the drawbridge. It shut, and I was in the drawbridge.`).map(l => l.replace(' lines1 ', ' ').replace(' corner1 ', ' ')),
  kettle: L(`
Station Urn | 2-3 Pewter m=c02020 body=c spout=b lamp=a rough.05 @13,4,10 pack1-2 | It has been on since the war. One gets a cup with one's own face in it, going brown.
Tea for One | 1.2-1.8 Sky m=ffffff china5*.8 body=a spout=a @4,6,1 shy pack1-1 | It pours, and it looks across at the other cup, and it puts it away again.
Coffee Pot, Jealous | 1.6-2.4 Tobacco m=f0d8a0 body=b spout=a spout1.3 rough.08 @4,20 bold pack1-2 | It heard that I had been seen with a tea pot.
Whistler's Mother | 1.6-2.2 Slate m=e8e8f0 fade*.5 body=a spout=b @20,4 sings pack1-1 rare | She sits sideways. She has told him, and told him, about whistling indoors.
Oil Can | 1.4-2 Leaf m=f0d040 body=c spout=a spout1.6 rough.1 @10,13,3 follow pack2-4 | Comes and does one's door, and one had not known how much one had liked the squeak.
Chafing Dish | 1.6-2.4 Copper m=f0f0e0 body=b handle=b *belly*.8 l=60a0ff rough.05 @7,4,10 sulk | It chafes.
Tea Lady | 1.6-2.4 Mint m=ffffff gingham7*.8 body=a frill=a spout=a @1,10,13 parade pack2-3 | Eleven o'clock, and she comes round the corner of the lava tube with a trolley, and there is a bun. I do not question it. I have a jam one.
Soup Kitchen | 2-3 Anthracite m=e87030 body=c handle=a *hem*.7 l=ff8a40 grain30*.6 @4,11,18 pack1-3 | There is a queue. I joined it. I got to the front, and it was a ladle, and it put me in.
Milk Boiling Over | 1.6-2.2 Milk m=c8d8e8 drip4*1.2 body=c spout=b glaze*.4 @4,6 bold pack1-3 | It is all right. It is all right. It is all right. One looks away.
Wash-stand Jug | 1.6-2.4 Bone m=4a7ab0 china4*.9 body=b spout=b crackle6*.4 @9,14,6 pairs pack2-2 | A set, with the basin. The basin was taken up by a collector, and there have been no letters.
Hip Flask | 1-1.6 Pewter m=2a2018 body=a spout=a rough.05 @18,24,13 thief pack1-3 | For medicinal purposes. It asked me whether I had got a cough, and I said no, and it got me one.
Teapot, Cracked | 1.6-2.4 Peach m=6a8a5a crackle5*1.1 body=a stud=a @4,5,14 pack1-3 common | It has been riveted. It says that they do not make rivets like that now, and that nor do they make tea.
Boiler's Daughter | 2-3 Rust m=f0c070 body=c lamp=a stud=a *veins*.7 l=ff8a40 @10 guard pack1-2 | She has got her father's temper, and a smaller hat for it to come out of.
Geyser, Bathroom | 2.2-3.2 Copper m=5aa088 body=b spout=b drip5*.7 *belly*1 l=60a0ff @9,10 bluff rare | One lights it at arm's length. I have grown the eyebrows again since.
Ink Pot | 1.2-1.8 Navy m=0a0a18 body=a spout=a glaze*.4 rough.03 @15,2,6 pack2-5 | It is running low, and so it is putting things shorter.
Holy Water | 1.4-2 Pearl m=c8b060 body=b spout=a film.6 *hem*.4 @8,18 follow rare | It puts a drop on whoever is asleep, and whoever is asleep says a short word, and it writes that down as well.
Magic Pot | 1.6-2.2 Plum m=a0ff90 body=c handle=a *belly*1.1 l=90ff70 frill=a @4,17,23 bold pack1-2 | Stop, little pot. That is not what one says to it. I have forgotten what one says to it. The porridge was up to the axles.
Vinegar | 1-1.6 Olive m=f0e0b0 clear.6 body=a spout=a rough.05 @4,18 bites pack2-4 | And one on you.`),
  brolly: L(`
Hall Umbrella | 1.6-2.6 Soot m=8a8a90 silk=a crook=a @0,1,13 pack2-5 common | It is not mine. It is a better one than mine. I have been looking at it for some time.
Golf | 2-3 Poppy m=ffffff barber8*1.2 silk=a crook=b @24,0 bold pack1-3 | Fore, it says, afterwards.
Cocktail | .8-1.3 Flamingo m=f0f060 rosette5*.9 silk=b film.4 @18,7,4 shoal10-18 | They come out of the drinks at about eleven, and by midnight they are on the piano.
Nurse with a View | 1.8-2.6 Navy m=c02040 silk=a crook=a frill=a @6,14 high rare | The wind changed. We were all rather spoonful about it. I mean mournful. She would have corrected that.
Lace Sunshade | 1.6-2.4 Pearl m=e8c8d8 lace8*1.1 silk=b frill=a film.5 @5,24,7 pack1-3 | It keeps off the sun, the men, and conversation.
Inside Out | 1.6-2.4 Pewter m=e84050 rib8*1.2 silk=b crook=b @14,20,0 bold pack2-4 | Has seen a bit of weather. Now everyone can see how it was done.
Coal Hole Cover | 1.8-2.6 Coal m=5a5a68 grain30*.7 silk=a crook=b rough.7 @3,10,20 pack2-4 | It goes over the top of one very softly, and then one is delivered.
Satin Dancer | 1.8-2.8 Ember m=f8d080 silk30 silk=a frill=a frill1.4 *hem*.6 l=ffa050 @21,7,20 rare pack3-6 | Twelve of them, opening and shutting. I had my hat on my knee, and I had not breathed since the overture.
Wet Umbrella | 1.6-2.4 Teal m=a8e0e0 clear.5 drip6*.6 silk=a crook=a rough.05 @9,0,13 pack2-4 common | Shakes itself in the hall, whatever one has said about it.
Lamp Umbrella | 1.6-2.4 Marmalade silk=b lamp=a lamp1.3 *belly*1.1 l=ffc070 clear.4 @13,6,17 follow pack1-3 | It holds itself over one, and it is raining light, and for a while there is a dry place.
Chief Mourner | 2.2-3.2 Ink m=5a4a68 silk=a silk1.2 frill=a lace7*.4 @8,18 still rare | It stood at the back in the rain, and went away first, and nobody knew whose friend it was.
Hedge Umbrella | 1.8-2.6 Leaf m=f0a0c0 patch6*.6 silk=b leaf1 @24,5,17 shy pack2-3 | It put itself up when I came, and it thought that I could not see it. I said, what a nice umbrella, and I went the other way round.
Sword Stick | 1.6-2.4 Marrow m=d8d8e0 silk=a crook=b rough.2 @1,15,13 hunt | It is an umbrella. That is the sheath part of it.
Bishop's Canopy | 2.6-3.8 Iris m=f0c850 damask6*.9 silk=a frill=a frill1.5 lamp=a @8,7 parade rare pack1-2 | There ought to be somebody under it. It stops, now and again, to let him bless people.
Ice Parasol | 1.6-2.2 Frost m=ffffff clear.8 film.8 glass1 silk=b @22 pack2-5 | It opened, and there was a sound like a very small chandelier, and it was snowing under it.
Changing Tent | 2-3 Custard m=3a7ac0 barber6*1.1 silk=a silk1.2 frill=a @9,24 bluff pack1-2 | Occupied, it says.`).map(l => l.replace(' leaf1 ', ' ')),
  bellows: L(`
Hearthside | 1.6-2.4 Tobacco m=c02828 board=a nose=a stud=a wood5*.7 @20,4 pack1-3 common | It blows on the fire. The fire has asked it, before now, to mind its own business.
Accordion Lesson | 1.8-2.6 Poppy m=ffffff board=b key=a rough.05 film.4 @21,7,18 sings pack1-3 | It knows Lady of Spain. It has been asked not to.
Foot Pump | 1.4-2 Olive m=e8d060 board=a nose=b @0,6,13 pack2-3 | I had got a flat. It did the tyre, and it was so pleased that it did the next one, and the next one, and the spare, and the cushions, and my hat.
Asthmatic | 1.6-2.4 Ash m=c8a0a0 wrinkle16*.8 board=a nose=b @11,19,3 follow pack1-2 | He is coming. He is just getting his. He is coming.
Harmonium | 2.2-3.2 Marrow m=f0e0b0 board=b key=a lamp=a wood5*.6 @8,21 sings rare | Four stops, and three of them are the vicar's.
Bagpipe's Regret | 1.6-2.4 Moss m=c02020 tartan5*1.1 board=a nose=a @7,24,14 sulk pack1-2 | It saw what it had done to the room.
Organ-blower's Boy | 1.4-2 Biscuit m=6a4a30 board=a nose=b stitch7*.5 @8 follow pack1-2 | He was told that he could stop when he heard the amen. He was eleven. He is a bit deaf.
Wind Machine | 2.4-3.6 Slate m=e8e8f0 board=b lamp=a stud=a rough.3 @21,14,20 bold | He does storms, for the theatre. He did a breeze once, and he was told that it did not read.
Fire Eater | 1.8-2.6 Ember m=1a0a08 board=a nose=a nose1.3 *tips5*1.4 l=ff7a28 @20,10,23 guard | Breathes in, which is all right.
Vacuum Flask's Wife | 1.6-2.2 Mint m=f0f0f0 gingham8*.7 board=b @4,9 pack1-3 | There is nothing in him, she says. There has never been anything in him. It keeps hot for hours.
Squeezed Lemon | 1.2-1.8 Lemon m=ffffff board=a nose=b rough.1 wart20*.3 @4,18 pack2-4 | I thought that it was smiling.
Black Lung | 1.8-2.6 Coal m=6a3030 board=b nose=b crackle7*.6 @3,13,10 hunt pack1-2 | It breathes out what it has breathed in for forty years. One wants to be up the other end of the tube.
Hot Gossip | 1.4-2 Rhubarb m=ffe0c0 board=a nose=a nose1.2 *hem*.5 @1,16,7 nosy pack2-4 | It would not say anything for the world, and it takes a very big breath.
Weather, Small | 1.8-2.6 Storm m=f0f0ff board=a stud=a film.5 *veins*.6 l=d0e0ff @22,14,24 rare high | A front. One could see the back of it as well. It rained on me, and only on me, as far as the stairs.`),
  cloth: L(`
Tablecloth, Pulled | 1.6-2.4 Milk m=c03030 gingham7*1 tassel=a @4,7 bold pack1-3 | It came out from under the lot, and nothing moved. Everyone clapped. Then the table came out as well.
Antimacassar | 1-1.6 Linen m=c8b088 lace9*1.1 tassel=a @7,1,14 pack3-7 common | It gets behind one's head. One cannot say that it does any harm. One's hair is so very tidy.
Theatre Curtain | 2.6-3.8 Blood m=f0c850 damask6*.7 tassel=a tassel1.3 wrinkle12*.8 silk24 @21,7 rare bluff | It went up. It was me. I was on. I did the one about the bishop.
Flag of Convenience | 1.6-2.4 Cobalt m=f0d040 patch4*1.2 @14,0,9 bold pack1-3 | It has been eleven countries. It is saluting as I write, and I do not know for whom.
Duster | 1-1.6 Lemon m=c03020 stitch6*.9 @1,14,15 follow pack2-6 common | Shakes itself out of the window. The window is me.
Bed Curtain | 2.2-3.2 Moss m=e8d8b0 damask6*.8 mouth=a wrinkle12*.6 @6,14 hunt | There is somebody behind it. I pulled it back, and there was nobody behind it, and then I saw which side of it I was on.
Bath Towel, Good | 1.6-2.4 Rose m=ffffff stitch5*.5 fur.5 @9 sulk pack1-3 | It is for visitors. I have been here nine years.
Swaddling | 1.4-2 Pearl m=e8d8c8 wrinkle9*1.1 bag=a @6,8 follow pack1-2 | Goodness, she said, and handed him to me. There was nobody in there. He had a very firm grip.
Sail | 2.8-4.2 Bone m=a83020 stitch9*.6 patch5*.4 @9,14,24 rare high | It filled. There was no wind. The whole attic leant over a little, and I heard someone cast off.
Handkerchief, Conjuror's | 1.2-1.8 Flamingo m=40b0e0 dice5*1 silk30 @23,21,7 pack4-9 bold | There is another one tied to it. There is another one tied to that. We are at about four hundred, and there is a pigeon.
Altar Cloth | 2-3 Iris m=f0d060 rosette5*1 tassel=a lace6*.4 @8 still rare | Somebody spent her eyes on this. It looks out of them.
Bandage | 1.4-2.2 Linen m=c02828 wrinkle14*.9 @6,9,18 follow pack1-3 | I had scratched my thumb. I was let go at the elbow, on condition that I came back Thursday.
Blackout Curtain | 2-3 Tar m=2a2a34 rough.95 mouth=a @13,3,18 hunt pack1-2 | Put that light out. It did not wait for me to do it.
Net Curtain | 1.6-2.4 Pearl m=ffffff net10*.8 clear.7 film.4 @2,1 nosy pack2-5 | It twitches. It knows what time I got in.
Carpet, Magic, Used | 2.4-3.4 Brick m=3a5a9a damask5*1.1 tassel=a tassel1.4 @7,14,24 rare high | One careful owner. It has got a hole in it, about the size of a man sitting down.
Sampler | 1.4-2 Biscuit m=3a6a4a stitch12*1.1 @16,6 pack1-3 | HOME IS WHERE THE. She was nine, and she was called in to tea.
Winding Cloth of Frost | 1.8-2.6 Frost m=ffffff net7*.6 film.7 clear.5 @22,8 shy pack1-3 | It was over the window. It had drawn a fern, and a forest, and a rover, and a small man at the wheel, writing.
Barber's Sheet | 1.6-2.4 Ash m=ffffff barber9*.9 mouth=a @9,16,1 bluff | Something for the weekend? He had it round my neck before I could say that I did not have them.`),
};
