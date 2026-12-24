import type { Sheet } from '../census';
const L = (s: string) => s.trim().split('\n');
export const ARMOUR: Sheet = {
  crab: L(`
Alderman | 1.8-3 Brick m=fc8 freckle12*.7 bead18*.6 @1,2 | Sideways into every room.
Side Table | 2-3 Tobacco wood5*.7 leg1x1x1.5 claw=b horn=a glaze*.3 @9,13 | You put something down on it. That was a while ago.
Kitchen Garden | 2-3.4 Moss garden=a garden1.2 claw=c silt.4 barnacle10*1 @17,18,12 shy | Beans up one side.
Toll Collector | 2.6-4 Slate m=fff band3*.5 claw=a claw1.5 @5,10,2 guard | Sixpence, or a claw.
Pie Crust | 1.4-2.2 Biscuit rim=a rim1.5 wart20*.6 @0,3 pack2-5 common | Crimped by thumb.
Dressed Crab | 1.4-2 Coral m=fff lace5*.9 claw=b @18 bold | For dinner. As a guest.
Tank Trap | 3-4.6 Rust plate10*1.4 horn=a horn1.4 claw=c silt.3 @20,12 guard pack2-3 | Left over from a war with something larger than us.
Boxer Rebellion | 1.4-2.2 Poppy m=fd6 claw=c claw1.4 pad=a @18,21 bluff | Biff. Biff. Falls over.
Spider Crab Mrs. Lomax | 3-5 Terracotta leg1.4 g.8 bead16*1 garden=a @12,14 | Comes in at the skylight, one foot, another foot, another foot.
Upturned Bath | 3-4.6 Milk glaze*.4 rough.05 marble3*.2 claw=a claw.8 @7,22 asleep | Lion feet.
Lamp Table | 1.8-2.8 Mulberry lamp=a *marks6*.8 lace6*.5 @13,5,21 | Somebody was reading here.
Coal Scuttle | 2-3 Coal wart14*1.2 claw=a *veins*.5 @3,20 | Noise like a chute.
Porcelain Mr. Lim | 1-1.6 Dairy m=26a china6*1 glaze*.2 rough.05 claw=b @4,18 pairs | Do not dust him.
Blacksmith | 2.6-4 Anthracite plate14*1 claw=a claw1.7 *veins*.9 l=f82 @3,19 bold guard | One arm like a ham.
Queen Anne Leg | 2-3.4 Gravy leg1.5 glaze*.3 wood3*.8 claw=b @9,23 | We ran our hand down it and it was a leg.
Croupier | 1.4-2.4 Leaf m=fff line6*.6 claw=b claw1.4 @21,4 thief | The house wins.
Hermit's Neighbour | 1.2-2 Clay patch4*.6 claw=a @1,13 shy pack2-4 | Knocks on the wall when you hum.
Decorator Crab | 1.6-2.6 Linen m=8fd0b4 garden=a pad=a stitch5*.6 @18,9 thief | It would open this room right up if you took out that submarine.
Judge's Wig | 1.6-2.4 Moth wrinkle14*1.4 rough.8 claw=b claw.7 @2,8 asleep | Grey curls. Sentences while it sleeps.
Gong | 2.4-3.6 Brass ring6*.7 glaze*.3 rough.12 claw=c @10,8 sings | Dinner.
Zinc Bucket | 1.4-2.2 Pewter rib12*.8 claw=a @0,1 pack2-4 | Clanks over the Duckwalk before anyone is up.
Beach Towel | 1.6-2.6 Sky m=fff n=e54 band6*.9 rim=a claw=b @0,18,17 pack2-4 | Was here before you. Was here before anybody.
Death's Head | 1.4-2.2 Bone eyes2*1 *marks2*1 claw=c @8,16,13 follow | Alas.
Crown Court | 3.4-5 Wine m=fc6 horn=a horn1.6 rim=a claw=a rosette4*.6 @2,10,21 guard rare | All rise.
Glass Blower's Mistake | 1.4-2.2 Seaglass glass2 clear.9 silk14 film.7 claw=a claw1.5 @22,15 | Came out with legs.
Tin Roof | 2-3.2 Verdigris rib9*1.3 claw=a silt.2 @12,20,1 | You hear it before you see it. Everyone does.
Mr. Punch | 1.8-2.6 Poppy m=fe4 n=25c horn=a claw=c claw1.4 @21 bold hunt | That's the way to do it.
Millstone | 4-6.4 Rubble wrinkle12*1.3 rim=a claw=a claw1.3 silt.5 @11,10,6 trap rare | Round your neck.`).map(l => l.replace('Spider Crab Mrs. Lomax', 'Mrs. Lomax')),
  lobster: L(`
Colonel Boil | 2.6-4 Navy m=9ac marble5*.6 wart20*.6 @1,2 guard | He goes red when he is angry, and that is the end of him.
Nutcracker | 2.2-3.4 Poppy m=fc6 stitch7*.6 bead24*.5 claw=c thorn=a @9,18 | Christmas Eve, midnight, the mice.
Hotel Pianist | 2-3 Magpie line9*.7 claw=b claw1.3 fan=a @21,4,8 sings | Anything you like, as long as it is that one.
Mail Order | 1.6-2.6 Biscuit m=542 patch5*.6 claw=a @9,13 follow | Not as pictured.
Blue Murder | 2.6-4 Cobalt glaze*.3 rough.12 claw=a claw1.4 @5,12 hunt bold | They called it that. They were calling it when we found them.
Lamp Post Larry | 2.4-3.6 Soot lamp=a *row8*1.1 claw=a @13,2 | Lights one end of the street, then runs and lights the other.
Best China | 1.8-2.6 Dairy m=24a china6*1 glaze*.2 rough.05 claw=b fan=a @18 | In the cabinet, with the key turned, and still it gets out.
Bramble | 2-3 Nettle thorn=a thorn1.6 leaf1 claw=b @17,12 | Catches in everything. Good in a pie.
Squat Mrs. Pym | 1.4-2.2 Rose s.8 g1.3 claw=b spot7*.6 @1,13,20 pack2-5 | Lets rooms.
Bishop's Crook | 2.4-3.4 Hymnal m=fd6 claw=c claw1.2 rosette5*.5 @8,2 | We mean the staff. We think we mean the staff.
Langoustine Hussar | 1.2-2 Coral m=fff band7*.7 g.8 claw=b @0,6 shoal10-14 | A charge, a great deal of braid, a pot.
Cold Chisel | 3-4.4 Frost plate12*1.1 claw=a claw1.5 @22,7 | Taps along the seam and listens.
Rusty Spanner | 2.6-4 Rust claw=c claw1.4 wart14*1 silt.3 @3,20,12 | Fits nothing. Tries everything.
Furnace Man | 2.8-4.2 Ember *veins*1.1 thorn=a claw=a @3,19 guard pack2-3 | Black till he opens his hands.
Ghost Walk | 2-3 Milk clear.8 *belly*.5 claw=b fan=a @10,16,5 parade pack4-6 | Every night, through the same wall.
Two Left Hands | 2-3.2 Marmalade claw=b claw1.6 streak6*.5 @1,18 nosy | Means so well.
Fish Knife | 1.6-2.4 Pewter glaze*.2 rough.05 g.7 claw=b @18,9,7 bites | Correct, silver, third from the left.
Armadillo Hall | 3.4-5 Tweed plate9*1.4 claw=a fan=a fan1.4 @2,10 asleep rare | Four wings, nine chimneys, dry rot.
Sergeant Shoe | 2.4-3.4 Moss m=fd6 band4*.6 claw=a @12,6 bluff | You! You in the submarine!
Old Black Claw | 5-7.6 Tar m=c22 claw=c claw1.7 thorn=a wart12*1.2 *marks10*.6 @11,23,16 hunt bold rare | Under the bed there is one, and it is at just about ankle height.`),
  shrimp: L(`
Bowstring | 1-1.6 Poppy m=fff barber12*.8 clear.8 g.8 @0,18 pack3-6 | Twang.
Prizefighter | 1.4-2.4 Leaf m=f42 n=fb2 spot9*.6 fist=a slot.3 film.5 @1,18 guard | The gloves were never on.
Hussar | .9-1.4 Bluebell m=fd6 lace7*.6 fan=a film.4 @18,2 pack3-7 | Breaks hearts, then wind.
Pistol Pete | 1.2-2 Tobacco scissor=a scissor1.5 m=fc6 @20,1,3 bold guard | One shot. Cracks a window at eleven metres.
Barber's Boy | .8-1.3 Milk m=e33 band4*1 scissor=a feel1 clear.7 @18,4 nosy pack2-3 | Next, please. Something for the weekend, sir?
Crystal Set | .7-1.1 Arctic glass2 silk10 clear.9 film.6 @22,17 shoal14-34 | Picks up the Light Programme.
Old Hunch | 1.6-2.6 Peat hump=a wart16*1 @13,8 | Had a feeling you would come.
Peppermint Rock | .8-1.3 Flamingo m=fff barber14*1 @18,21 shoal12-24 | Has the name of a town all the way through. We cannot make out the town.
Sickle | 1.4-2.2 Rust m=fc6 s1.2 g.7 beak=a beak1.5 @6,17 pack2-5 | Follows the ears.
Night Shift | 1-1.6 Soot *row10*1.2 @3,13,16 shoal10-24 | Clocks on.
Tea Dance | .9-1.4 Trifle film.5 fan=a clear.7 @4,18 pairs | Slow, slow, quick quick.
Rapier | 1.4-2.2 Pewter beak=a beak2 g.7 glaze*.3 rough.1 @5,14 bites | Touché.
Stoker | 1.2-1.8 Ember *belly*1.2 @3 shoal14-30 | A shovelful at a time.
Skeleton Staff | 1.2-2 Bone glass1 clear.9 ring16*.8 g.6 @8,10,9 pack3-6 | One on nights. One off sick. One who only does the hoovering.
Mrs. Mantis | 2-3 Leaf fist=a eyes5*.6 slot.3 film.6 g.8 @17,18 hunt solo | Married nine times. Slim.
Cardinal Prawn | 1.6-2.6 Blood m=fff lace6*.4 hump=a fan=a @8,21 | There is smoke. White, or possibly that is ink.
Loose Change | .4-.7 Copper glaze*.3 rough.15 @3,9 shoal40-90 | Down the back.
Ventriloquist | 1.2-2 Magpie saddle*.7 scissor=a @21,2 bluff | It was the crab who said that.
Tickertape | 1-1.6 Linen m=246 news3*.9 g.8 @14,15 shoal12-30 | Shares fell again.
Quaver | .5-.9 Tar m=fff line4*.6 s1.2 hump=a @2,8,4 shoal20-46 sings | Half the length of a crotchet.
Glow Boy | 1-1.6 Mint *tips8*1 *belly*.6 glass1 clear.8 @15,16,5 shoal12-30 | They never told him what was in the paint.
Emperor's New Clothes | 2.4-3.6 Opal glass2 clear.9 film1 silk24 fist=a fan=a fan1.3 @22,4,18 rare bold | Look at the cut of it. Look at the train.`),
  trilo: L(`
Doorbell | .9-1.4 Brass m=432 ring*.5 bead22*.6 film.3 rough.2 @1,2 | Press it.
Tall Order | 1.4-2.2 Kingfisher line6*.5 eye=b trident=a spine=a *stars14*.8 @5,10 | With extra, and hold the.
Woodlouse Hall | 2-3.4 Slate plate10*1 silt.3 @1,12,9 pack3-6 common | Lift any stone.
Pushchair | 1-1.6 Navy m=fff line9*.4 hem=a @0,18 pairs | Folds up. No one has done it at the first attempt.
Steam Iron | 1.4-2.4 Pewter glaze*.3 rough.1 *hem*.9 @3,19 | Smooths the mud. Hisses at a crease.
Policeman's Helmet | 1.2-2 Navy m=ccd plate12*1 spine=a @2,21 guard | Now then.
Fossil Shop | 1.6-2.4 Bone maze5*.5 @8,10 asleep pack2-4 | Was in the window for sixty years. Then it moved, and so did they.
Harvester | 2.4-3.6 Honey trident=a trident1.4 cheek=a cheek1.3 streak9*.5 @6,17 parade pack3-5 | Three rows at a time.
Knuckleduster | 1.4-2 Anthracite spine=a spine1.4 bead12*1.4 @20,16 bluff | Rolls up into a fist.
Tartan Rug | 1.4-2.4 Blood m=2b5 n=fd4 gingham6*1 knit30*.4 @12,1 pack2-4 | In the car, for the picnic that did not happen.
Dustpan | 1.2-1.8 Poppy glaze*.3 rough.15 @9,23,13 | And no brush.
Jelly Baby | .5-.8 Rose clear.9 glass1 rough.08 @18,4 shoal12-26 | Head first or feet first?
Sleeping Policeman | 2.6-4 Tar m=fd4 band4*.8 silt.4 @12,6 asleep | Slows the traffic.
Compound Interest | 1.4-2 Leaf m=fd6 eye=b eye1.5 eyes7*.5 @2,21 nosy | It only looks as if it is doing nothing.
Hot Cross | .9-1.5 Biscuit m=fff gingham2*1 fade*.4 @3,8 pack4-8 | One a penny.
Horseshoe Nail | .6-1 Pewter spine=a g.8 @1,20 shoal12-26 | For want of it.
Gondola | 2-3.4 Ebony m=fc6 trident=a eye=b glaze*.3 rough.06 @4,21 | Sings, if you pay. Sings louder if you do not.
Radiator | 1.6-2.4 Milk rib8*1.4 hem=a *hem*.4 @3,9 pack2-4 | Knocks in the night.
Blue Light | 1.2-1.8 Night *marks2*1.6 l=59f run6,2,1 @15,16,5 pack2-4 | Somebody has been hurt. It goes the wrong way.
Grand Piano Lid | 2.6-4 Tar glaze*.2 rough.03 cheek=a @21,2,8 rare | Propped.
Ice Cube Tray | 1-1.6 Arctic glass2 silk8 clear.9 film.4 plate9*1 @22 shoal10-16 | Twist it and they all come out.
Old Trusty | 4-6 Gravy plate8*1.4 wrinkle16*.8 spine=a spine1.3 cheek=a *row14*.5 @11,10,23 rare follow | Walks at your heel all the way down. Will not walk up.`),
  spider: L(`
The Pianist | 2.4-4 Magpie leg1.3 fade*.6 @21,2,8 sings | Those hands.
Grandfather Longlegs | 3-5 Moth leg1.5 g.8 @13,9,12 shy pack2-3 | Say your prayers.
Washing Line | 3-4.6 Linen leg1.6 ring12*.7 hair=a @14,5 | Things pegged to it.
Hair Ball | 1.4-2.4 Tobacco hair=a hair1.5 rough.8 @13,20,23 follow | We had hoped it was one of ours.
Madam Loom | 2-3.2 Ink egg=a egg1.4 *marks7*.9 @5,16,13 guard | Something on every step.
Compasses | 2-3 Brass glaze*.3 rough.1 leg1.4 g.7 @10,2,9 | Draws one circle, goes to the middle, waits.
Red Back | 1-1.8 Tar m=f22 saddle*1 @20,3,13 hunt | On the seat.
Sugar Spinner | 1.2-2 Trifle glass1 film.8 clear.8 @18,4 pack2-4 | Pink, and then it is gone, and your hands are sticky.
Umbrella Frame | 2.4-3.6 Pewter leg1.4 horn=a @9,1,21 | After the wind.
Pale Boarder | 2.4-4 Bone clear.7 leg1.3 eyelit.8 @13,8,10 follow bold | It is two floors above you. It is one floor above you.
Night Gardener | 2-3.4 Leaf spot6*.7 egg=a palp1.5 @17,18 | Prunes by feel.
Crab Apple | .8-1.4 Absinthe leg.8 g1.3 glaze*.3 @17,4 pack3-6 | Sour.
Ceiling Rose | 1.8-2.8 Lace lace5*.9 leg1.2 roof @4,21 | Do look up. Slowly.
The Knitter | 2.2-3.4 Heather palp1.6 knit22*1 hair=a @1,23 | It is a bootee. It is a bootee for something with nineteen feet.
Tinker's Trivet | 1-1.6 Anthracite glaze*.4 leg.9 *belly*.7 @3,19 pack2-5 | Hot.
Mrs. Moffat | 1.8-2.8 Custard m=742 band5*.6 egg=a @9,18 nosy | Only wanted to sit beside you.
Eleventh Finger | 1.6-2.6 Peach leg1.4 wrinkle30*.5 g.7 @23,16,11 hunt | Drums on the hull, waiting for an answer.
Old Mother Tangle | 5-8 Coal hair=a leg1.6 leg_1 *marks12*.6 egg=a egg1.5 horn=a @11,23,5 trap rare | The threads you have been brushing past for the last forty metres are hers.`).map(l => l.replace(' leg_1 ', ' ')),
  scorp: L(`
Major Trouble | 3-4.6 Rust claw=a claw1.4 tail=b *marks6*.6 @1,20 guard | Coming this way, with papers.
Crane Driver | 4-6 Lemon m=111 band6*.6 claw=b tail=a tail1.3 @12,2 | Lifts one of our crates every night and puts it down somewhere worse.
Paper Clip | 1.2-2 Pewter glaze*.2 rough.1 g.6 claw=b @9,8 pack3-5 | Holds things together, until.
Lord Eurypter | 5-8 Petrol m=fd8 eyes4*.6 pad=a pad1.4 claw=a thorn=a @14,5,12 hunt bold | Four hundred million years old and still has your arm.
Bell Clapper | 2.6-4 Brass tail=c cage1 glaze*.3 @8,2 sings | Hits the wall with its tail, twice, and listens for how far down it goes.
Cage Bird | 2.4-3.6 Gorse cage=a cage1.4 *belly*.9 @13,3,5 | It carries something in there. The something carries a light.
Garden Fork | 2.2-3.4 Moss silt.4 claw=b claw1.3 @6,17 | Turns the bed.
Knife Grinder | 2.6-4 Slate claw=a tail=b glaze*.3 *hem*.4 @20,3,21 bluff | Any knives, any scissors, any toes?
Whip Hand | 2.4-3.6 Mulberry tail=a tail1.6 g.8 @21,16 hunt | And the other hand.
Lamplit Alley | 3-4.4 Night lamp=a *stars13*1 claw=a @13,16 trap | It is only a few yards.
Ivory Elephant | 2-3 Bone lace6*.6 claw=c1 rough.2 @8,9 | From a set. Do not ask what of.
Hedge Priest | 3-4.6 Peat m=9f6 thorn=a tail=c *veins*.6 @17,12,13 | Marries anybody.
Sunday Driver | 2-3.2 Sky m=fff glaze*.2 rough.06 claw=b @0,18 pairs | Eleven miles an hour, down the middle.
Bottle Opener | 1.6-2.4 Bottle clear.7 claw=a tail=a film.4 @19,5 pack2-4 | Psst.
The Clerk of Works | 3.4-5 Rubble plate10*1.3 claw=a silt.4 cage=a @10,6 guard | You should not be on this site without a hat.
Uncle Sting | 6-9 Tar m=c22 tail=b tail1.5 claw=a claw1.3 wart12*1 *row16*.8 @11,23,10 hunt rare | He always brings you something. Close your eyes and hold out your hand.`).map(l => l.replace('cage1 ', '').replace(' claw=c1', '')),
  pod: L(`
Flea Circus | .5-.9 Peach oar1.2 @0,18,21 shoal30-80 common | The great Alfredo, and eighty who say they are.
Hiccup | .8-1.4 Mint clear.8 glass1 film.5 @14,17 pack5-9 | And again.
Lantern Flea | .8-1.4 Night *tips6*1.3 l=8df @15,16,5 shoal20-50 | Little lamps, jerking, over nothing.
Ladies' Excuse Me | 1-1.6 Trifle fan=a fan1.4 film.7 @4,18 pairs | One hop, one curtsey.
Shot | .4-.6 Tar rough.05 glaze*.2 @16,3 shoal60-140 | As from a gun.
Mrs. Eggs | 1.2-2 Honey egg=a egg1.5 @17,18,0 | Two dozen, and she will not put them down.
Jack-in-the-Box | 1.4-2.2 Poppy m=fe4 gingham5*.7 oar=b oar1.4 @21 bluff | You wound the handle. You did.
Rain on the Window | .4-.7 Arctic glass2 clear.9 film.7 @22,14 shoal60-150 | Hold still and listen.
Drawing Pin | .5-.8 Brass glaze*.2 rough.05 g1.3 @9,1 shoal20-50 | Point up.
Hop, Skip | 1.2-2 Marmalade oar=a oar1.3 tail=a @0,6,17 pack3-6 | And.
Feather Duster | 1-1.6 Lilac fan=a fan1.7 tail=a tail1.5 film.4 @18,4 pack3-5 | Startles easily. Sneezes.
Popcorn | .5-.8 Candle g1.3 @3,19 shoal30-70 | It has begun.
Goblin Shoes | 1.4-2.2 Moss egg=a oar=b eye1.4 @13,17 nosy | Curled toes.
Telegram Boy | .9-1.4 Navy m=c22 saddle*.6 oar1.3 @14,2 shoal10-20 | No reply.
Cold Frame | 1.2-1.8 Seaglass glass2 silk16 egg=a clear.9 @22,18 pack3-6 | You can see the young ones growing in the back.
Little Drummer | .8-1.2 Blood m=fd6 stitch7*.8 @8,12,2 shoal10-24 sings | Pa rum.
Nit | .3-.5 Moth clear.8 @17,23 shoal80-160 | Everybody has them.
Bad Penny | 1.8-3 Copper *marks4*1 eye1.5 fan=a @20,16,11 follow bites | Turns up.`),
};
