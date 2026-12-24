import type { Sheet } from '../census';
const L = (s: string) => s.trim().split('\n');
/** The Fairground's own. It was packed up in a hurry, and some of it would not get in the van */
export const FAIR: Sheet = {
  horse: L(`
Galloper | 2.4-3.6 Milk m=c22 n=fc6 patch6*.8 glaze*.4 crown=a crown1.4 *marks*.5 l=fc7 @24 pack6-12 parade common | Up and down, and up and down. The pole went years ago. Nobody has told it.
Dark Horse | 2.6-4 Tar m=fc6 e=f43 streak5*.4 glaze*.5 crown=a leaf=a *veins*.6 l=f43 @24,8 rare | Nobody backs it. It always wins.
Shetland, Sixpence | 1.1-1.6 Tweed m=eee freckle14*.6 crown=a crown1.7 g1.4 @24,17 pack3-7 | Bites. Included in the price.
`),
  perch: L(`
Goldfish in a Bag | .7-1.1 Marmalade m=fff scale30*.7 film.9 dorsal=c tail=d @24,0 shoal14-30 common | Won in 1931. All of these are descended from the one that did not go home.
Hook-a-Duck | 1.1-1.6 Lemon m=e42 glaze*.4 lure=a dorsal=b @24 pack4-9 parade | Every one a winner. Look underneath: there is a number. Look underneath: there are teeth.
Penny Slot | .9-1.4 Copper m=1a0f08 line3*1 glaze*.6 @24,9 shoal8-18 | Thin. Goes in anywhere and does not come out again.
`),
  hatchet: L(`
Shooting Gallery | .9-1.3 Pewter m=d22 ring4*1 stream=a *row8*1.2 l=fd8 @24 parade shoal8-16 | They go across in a line, turn round at the end, and come back. One of them has a dent.
Hall of Mirrors | 1.4-2.2 Frost glaze*.9 film1 clear.4 *rings6*.3 @24,20 pack3-7 | You are fatter in this one.
`),
  box: L(`
Fortune Teller | 1.4-2 Plum m=fd6 lace7*.8 quilt12*.7 horn=a pin=a *marks*.9 l=c9f @24 solo nosy | Crosses its own fin with silver. "You are going on a journey." We were already on one.
Prize Every Time | 1.2-1.8 Flamingo m=fff spot7*1 knit30*.8 handle=a @24 pack3-6 | Stuffed with sawdust, and about as clever.
Till | 1.6-2.2 Brass m=2a1a08 plate10*1 stud=a handle=a *row6*.7 l=ff9 @24 guard | Rings when it is cross.
`),
  angler: L(`
Roll Up | 2.6-4.2 Poppy m=fff barber7*1 wart14*.4 lure=a lure1.8 tooth=b *tips*2 l=fd8 @24 lure | "Roll up," says the light. "Roll up, roll up." It has a very good patter and no exit.
Coconut Shy | 1.8-2.6 Tobacco m=e8d8b8 wart24*1.4 horn=a tooth=a @24 | It is not shy. It has been hit by every ball ever thrown and is keeping them.
Mirror Ball | 1.6-2.4 Night m=fff bead22*1.4 glaze*.8 film1 lure=a *rings9*1.4 l=cdf @24 lure rare | Everyone slows down to look. That is the idea.
`),
  shark: L(`
Fairground Attraction | 7-10 Coral m=ffe n=26a barber4*.9 glaze*.3 tooth=b dorsal=b *row14*1 l=ffb060 @24 hunt rare | Forty bulbs a side. Three are out. You can hear it humming before you see the first of them.
Pickpocket | 2.4-3.4 Smoke m=111 gingham5*.5 shagreen50*.5 tail=e @24 thief | You will not feel a thing. Check your scrap.
`),
  eel: L(`
Helter Skelter Fred | 5-8 Poppy m=fff barber10*1 glaze*.4 dorsal=b tip=a *row16*.7 l=fe9 @24 | Goes round and round the tower all night. Has never once been to the bottom.
Candy Twist | 3-4.6 Rose m=fff barber14*1 glaze*.6 dorsal=a @24,4 pack2-5 | Sticky. Wash the boat.
Ghost Train | 9-13 Tar m=6f9 n=dfd streak4*.5 wrinkle30*.4 tooth=b lure=a pouch=a *rings12*1.4 l=7fb @24,23 giant hunt rare | Runs on the hour. A skeleton drops down. It is not on a string.
`),
  oar: L(`
Coronation Bunting | 4-7 Linen m=d32 n=26c patch9*1 crest=a tail=e @24,18 pack2-4 | All the flags of all the nations, and three we have not got yet.
String of Lights | 5-9 Navy m=ffd *row18*2 l=fd8 crest=b lamp=a @24 pack2-5 common | If one goes, they all go.
`),
  whale: L(`
Fat Lady | 14-19 Peach m=c25 quilt9*.5 patch4*.5 g1.35 pec=b mouth=b *belly*.6 l=fb9 @24 giant harmless rare | She sings last. When she does, the bulbs go out along the avenue, one by one, and you go home.
Bearded Whale | 9-13 Tweed m=321 marble3*.5 wrinkle26*.7 barn=a barn1.6 @24,8 harmless | Tuesdays to Saturdays. Pull it if you like. Everybody does.
`),
  neck: L(`
Giraffe-Necked Woman | 9-13 Custard m=7a3d12 net7*1 lamp=a dorsal=c horn=a @24 pairs | Looks over the big top to see how full it is.
`),
  octo: L(`
The Octopus | 7-10 Damson m=fd6 n=e36 ring8*.9 wart16*.5 arm1.3 skirt=a *tips*2 l=f7c @24 rare | The ride, not the animal. The animal. The ride. It goes round, and lifts, and a small light on every arm says who has got on.
Man with Seven Arms | 2.4-3.6 Salmon m=4a1a14 stitch7*1 horn=a ear=a @24 nosy | He had eight. It is a sad story and he tells it with the other seven.
Juggler | 2-3 Mint m=e33 n=fc4 patch5*1 *tips*1.2 l=fff @24 nosy | Three balls, a ladle and somebody's shoe.
`),
  squid: L(`
Firework, Sixpenny | 1.6-2.6 Night m=f63 streak9*.7 fin=b hook=a *stars14*2.2 l=fb5 @24 shoal8-16 parade | Stand well back. Goes up with a hiss, opens, and everything goes "ooh".
Sword Swallower | 3.4-5 Wine m=ecd streak4*.6 club=a club1.6 fin=a *lines*.4 @24 | It has not got one out yet.
`),
  cuttle: L(`
Three-Card Trick | 1.4-2.2 Magpie m=d22 patch3*1 fin=b @24 pack3 thief | Watch the middle one. Now it is the left one. Now it is behind you.
Painted Smile | 1.8-2.6 Milk m=e22 n=26c spot4*1 papilla=a fin=a @24 follow rare | Follows at exactly the distance at which you can only just see that it is smiling.
`),
  naut: L(`
Waltzer | 3-4.4 Cobalt m=fc4 n=e36 band*1 glaze*.4 shell=c sail=a *rings8*1.4 l=fd8 @24 pack3-6 | Spins faster if you scream.
Ticket Booth | 2.4-3.4 Parlour m=fd8 line6*.9 shell=b *hem*1 l=ffb @24 guard | One adult, one child, one submarine.
`),
  bell: L(`
Big Top | 7-11 Lace m=c22 stripe=a stripe1.3 crown=a bead=a line12*.3 *hem*1.6 l=fd9 film.5 @24 rare | There is something in the ring. It is very small and it is bowing.
Candy Floss | 2-3.4 Trifle m=fff marble9*.6 mouth=b mouth1.8 film.7 @24,18 pack4-9 common | Dissolves if you look at it hard. Gets in the intakes and they smell of it until June.
Toffee Apple | 1.6-2.4 Jam m=fe9 crown=a g1.3 glass1 film1 *belly*.8 l=f54 @24 pack3-6 | One bite in it. Always the same bite.
`),
  comb: L(`
Hall Lights | 1.8-3 Opal line8*.6 lobe=a run4.5,30,1.6 *lines*1.4 @24,14 pack4-9 common | Red, yellow, blue, red, yellow, blue. We have tried to catch it out.
`),
  chain: L(`
Forty Yards of Fairy Lights | 7-12 Lilac m=fd8 float=b unit=a *tips*2.2 l=ffc @24 rare | Untangling it is a two-man job. It eats two men.
`),
  angel: L(`
Trapeze Artist | 1.4-2.2 Flamingo m=fd6 wing=b skirt=a hook=a *row6*1 l=fbd @24 pairs | Lets go. Is always caught. Only once have we seen the other one look away.
`),
  crab: L(`
Dodgem | 2.2-3.2 Cobalt m=fff n=e33 patch2*1 glaze*.7 pad=a claw=b lamp=a *marks*1.2 l=ffd @24 pack4-8 bold common | One way round only. No bumping. They bump.
The Grabber | 3-4.4 Pewter m=fc6 plate12*.7 claw=c claw1.7 horn=a *marks*1 l=6f9 @24 thief | Comes down, closes on nothing, goes back up. Comes down. One day it will not be nothing.
`),
  spider: L(`
Spider Ride | 5-7.5 Tar m=d22 ring4*1 leg=a egg=a *tips*2 l=f55 @24 guard rare | Eight cars. You must be this tall. It is measuring.
`),
  scorp: L(`
Whip | 3-4.6 Rust m=fd8 band*.9 plate14*.8 tail=b lamp=a *row9*1 l=f94 @24 | Four rides a shilling. Hold your neck.
`),
  slug: L(`
Clown's Shoe | 1.6-2.4 Poppy m=fd4 n=26c patch2*1 stitch9*.7 hem=b back=a @24 pairs | There are two of them and they are looking for the rest of him.
Hot Dog with Onions | 1.2-1.8 Terracotta m=fd3 streak1*1 glaze*.6 back=d @24 pack2-6 | It is best not to ask.
`),
  star: L(`
Catherine | 1.6-2.4 Ember m=fc5 arm=b foot=b lace=a barber6*1 *tips*2 l=fb4 @24,19 pack2-5 | Nailed to a post once. Still goes round on Thursdays.
`),
  stool: L(`
Carousel Pig | 1.8-2.6 Rose m=fd6 n=2a6 patch4*.8 glaze*.5 skirt=a lamp=a @24 pack2-5 follow | Nobody chose the pig. It has come to see whether you would like to.
Lion Tamer's Stool | 1.4-2 Cobalt m=fd4 band*1 glaze*.3 leg=b seat=b @24 bold | Points its legs at you and backs you slowly into a corner.
`),
  kettle: L(`
Steam Organ | 3-4.4 Cobalt m=fd6 n=e33 china6*.7 glaze*.6 frill=a stud=a lamp=a *marks*1.2 l=fd8 @24 sings rare | Knows one tune. Knows that you know it.
Popcorn Machine | 1.2-1.8 Dairy m=d22 barber9*1 spout=b handle=b @24 pack2-5 | Do not stand over it.
`),
  book: L(`
Programme | 1.1-1.7 Biscuit m=c22 news12*.8 corner=a @24 shoal8-14 | "7.30: Her. 8.15: The Falling Man. 9.00: You."
`),
  brolly: L(`
Swing Boat | 2.6-4 Kingfisher m=fd8 gingham3*.7 silk=a frill=a lamp=a *hem*1 @24 pack2-4 | There and back. There and back. There
`),
  cloth: L(`
Strong Man's Leotard | 1.8-2.6 Honey m=321 tiger6*1 fringe=a g1.3 @24 | Very strong. Rather lonely.
Tent That Got Away | 4-6 Linen m=c22 barber8*1 tassel=a lamp=a *hem*.8 l=fc8 @24 rare | They are still looking for it on the other side of the Hedge.
`),
  tubes: L(`
Organ Pipes, Loose | 2-3.2 Brass m=c22 band*.8 pipe=b plume=c *tips*1.2 l=fd8 @24 pack2-5 common | All in A flat. The rest of the scale is in the river.
Popcorn Boxes | 1.2-1.9 Milk m=d22 barber8*1 pipe=a plume=b @24 pack3-6 common | Take one. No, take *one*.
`),
  anem: L(`
Paper Windmills | 1.4-2.2 Coral m=fd6 finger=c lace5*.7 frill=a *tips*1 l=fc8 @24 pack3-7 common | All turning. There is no wind down here. Something is blowing on them.
Pin the Tail | 1.6-2.4 Clay m=321 finger=a lamp=a @24 pack2-5 | Many tails. We have not found the donkey.
`),
  sponge: L(`
Sideshow Pumpkin | 1.6-2.6 Marmalade m=431 form=c lodger=a rib9*1 *veins*1 l=fb4 @24 pack2-4 | It was carved by someone who had only been told about faces.
`),
  urchin: L(`
Toffee Hammer Rack | 1.2-1.9 Jam m=ffd quill=c barber4*1 hat=a @24,4 pack2-5 | It does you a paper bag as well.
`),
};
