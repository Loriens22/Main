import type { Sheet } from '../census';
const L = (s: string) => s.trim().split('\n');
/* 0 Duckwalk 1 Stonerows 2 Stalls 3 Kettle Row 4 Hayloft 5 Long Drop 6 Threshing Floor 7 Cold Pantry 8 Rib 9 Lost Property 10 Stair 11 Well 12 slope 13 Undercroft 14 blue 15 dusk 16 dark 17 Long Grass 18 Allotments 19 Candle Works 20 Tannery 21 Dovecote 22 Ice House 23 Under the Bed */
export const FISH: Sheet = {
  perch: L(`
Sunday Perch | .5-1.1 Brick band6*.8 scale30 dorsal=a @0,1,18 shoal40-110 common | Dresses up. Goes nowhere.
Gold Top | .6-1 Gorse m=fff n=c31 streak9*.7 scale34*.8 tail=a dorsal=d film.4 @0,17 shoal60-140 common | Delivered daily, in quantity.
Pew End | 1.6-2.6 Tobacco wood4*.9 plate18*.7 dorsal=c tail=b @1,2 | Carved, polished, and faces the front.
Second Best Suit | 1.4-2.2 Hymnal line8*.7 knit34*.5 dorsal=b @1,12,20 pairs | Worn at the elbows. Kept for funerals.
Collection Plate | 1-1.8 Brass net9*.5 glaze*.4 rough.18 g.6,.8 t1.6 l1.6 @0,2 pack4-8 | Passes along the row. Everyone looks away.
Gingham Wife | 1.2-2 Dairy gingham7*.9 grain30*.4 dorsal=b tail=c @0,18 nosy | Will be with you when the jam has set.
Jam Tomorrow | .5-.9 Jam m=ffd spot10*.8 scale40 tail=b @18,17 shoal50-120 common | Never today.
Widow Pike | 3-5 Soot line5*.8 saddle*.6 s.8,1.3,1.5 g.7,.9 tooth=b *row16*.6 @5,8,12 hunt | She has buried nine.
Magistrate | 2.4-3.6 Wine m=f7efe0 saddle*.7 fade*.6 t1.3,1.5,1.4 lure=a dorsal=a @2,9 guard | Finds against you.
Under-Gardener | 1.1-1.7 Leaf m=742 mackerel8*.8 wart22*.7 @18,17 | Answers to nobody he can name.
Tin Whistle | .4-.8 Pewter m=e33 ring7*.6 glaze*.3 rough.12 s1.4 g.7 @0,1,14 shoal50-130 | Six holes and one tune.
Glazier's Boy | 1-1.6 Seaglass net6*.6 glass1 clear.6 film.6 @14,22 pack3-6 | One has to look for the edges.
Coal Hole Sulk | 1.8-2.8 Coal wart16*1 u.6,3 *marks8*.8 dorsal=c @3,13,20 sulk | Resents a lamp. Resents you.
Threadbare | 1.3-2 Tweed stitch7*.7 knit26*.9 tail=e @1,9 | Mended so often there is none of the first fish left.
Bishop's Move | 1.5-2.5 Magpie gingham4*1 scale36 dorsal=d @2,8,21 | Diagonally, or not at all.
Pepper Pot | .7-1.1 Linen m=222 freckle14*1 bead30*.6 t1.5 l1.5 @0,1,18 pack4-9 | Shakes itself when excited.
Lord Mayor | 3.2-4.8 Blood m=fc4 n=fff rosette5*.9 scale20*1 beard=a dorsal=a tail=d @2,18 bold rare | Eleven courses and a chain of office.
Night Nurse | 1.6-2.4 Night m=fff line4*.5 *belly*.7 tail=c @13,7,15 nosy | Comes round at three with a light to ask if you are asleep.
The Lodger | 1.2-1.9 Clay patch5*.7 wart24*.6 @9,1,13 shy | Rent on Fridays. Nobody has seen its room.
Old Penny | .4-.7 Copper m=2f8f7f marble6*.8 glaze*.3 rough.2 t1.5 l1.5 g.6 @0,1,3 shoal40-120 | Worth more than its face.
Mothball | .3-.6 Lace m=9bf spot12*.5 glass1 g1.5 t1.4 l1.4 @9,13 shoal70-160 | Smells of cupboards. I am told.
Second Footman | 1.8-2.7 Bottle m=fc4 lace7*.8 plate22*.6 horn=a @2,8 parade pack4-7 | One does not speak to the first footman.
Blotting Paper | 1.4-2 Rose m=246 marble3*.9 grain24*.8 @1,9,19 | Has taken on something of everyone it has met.
Marmalade Cat | 1.5-2.3 Marmalade tiger8*1 scale40*.6 beard=a dorsal=b @17,18 bold | Sits on the thing you were reading.
Plain Clothes | 1.4-2 Rubble fade*.5 wrinkle30*.5 @1,2,12 follow solo | You were not meant to notice.
Tax Collector | 2.2-3.4 Storm m=fff news3*.5 plate16*.9 tooth=b @8,12,20 thief | Regrets the intrusion.
Aunt Beetroot | 1.7-2.6 Beetroot m=fde ring9*.6 wrinkle22*.9 g1.4 @18,20 | Stains.
Honeymooner | 1-1.5 Trifle eyes7*.8 tail=e dorsal=d film.5 @0,18 pairs | Always two. Do not get between them.
Shoe Black | .8-1.3 Ebony m=fd8 fade*.8 glaze*.4 rough.08 @2,20,21 pack3-7 | You can see your lamp in him. He charges for that.
Four O'Clock | .5-.8 Peach m=c33 tiger10*.6 @0,4,18 shoal30-80 | Turns up at four. Nobody has told it about days.
Coroner | 3.4-5.2 Frost m=223 veins=a line3*.7 wrinkle20*.8 s1,1.3 *lines6*.7 tooth=b @7,10,16 hunt | Has some questions. They are all about you.
Last Orders | 1.6-2.4 Ember m=ffd marble4*.8 wart20*.7 *stars16*.9 @3,16,13 | Lit from the inside, like a pub.
The Understudy | 1.2-2 Dove saddle*.6 mackerel6*.5 tail=a @4,21 | Knows every other fish's part by heart.
Bride of the Floor | 2-3 Lace m=f5efe0 lace5*1 silk9 film.7 tail=e dorsal=d tail1.6 dorsal1.5 @6,7 rare | Ten metres of train and nobody behind it.`).map(l => l.replace(' veins=a', '')),
  hatchet: L(`
Threepenny Bit | .4-.8 Pewter m=fe9 freckle9*.5 scale26*.6 *row14*1 film.8 @14,15,5 shoal60-150 common | Edge on, it is not there.
Tiddly Penny | .3-.6 Copper *row12*.8 film.6 @15,4 shoal80-170 common | Small change of the deep.
Razor Friday | .8-1.4 Frost line9*.4 g.5 *row18*1 tail=b @15,16 shoal30-70 | Shaves the dark very fine.
Pocket Mirror | .5-.9 Pearl glaze*.2 rough.05 film1 t1.3 l1.3 @14,9 shoal40-90 | Show it a lamp and it shows it to all its friends.
Choirboy | .7-1.1 Navy m=fff saddle*.8 *belly*.9 tail=e @2,8,15 pack5-9 sings | Angelic until the collection.
Coin in the Well | 1-1.6 Brass m=2f8f7f rosette5*.7 t1.4 l1.4 @11,10 | Somebody wished on it. It did not help.
Axe Minister | 2.4-3.6 Slate m=a21 streak4*.7 plate18*.9 t1.5 l1.7 horn=a tooth=a @5,10,16 hunt | Has cuts to announce.
Ribbon Clerk | .6-1 Lilac barber9*.8 stream=a stream1.6 @15,17 shoal30-60 | Measures you with his eye.
Cheval Glass | 1.4-2.2 Opal glaze*.2 rough.04 film1 t1.6 l1.6 g.4 @22,9 pack3-6 | You look tired in it.
Blackout | .9-1.5 Tar *row10*1.2 @16,11,13 shoal40-90 | Lights out, except the row it needs.
Quarter Moon | 1-1.7 Night m=ffd fade*.9 *belly*1 glaze*.3 @15,16 pack4-8 | Rises on its side.
Butter Knife | .7-1.2 Lemon g.5 s1.4 glaze*.3 rough.1 @17,0,14 shoal40-100 | Good for spreading panic.
Hat Pin Lil | 1.1-1.8 Plum m=fc9 spot14*.8 stream=a horn=a @13,21 bites solo | She keeps it in her hat.
Tea Tray | 1.8-2.6 Dairy china6*1 glaze*.2 rough.08 t1.5 l1.4 @18,9 pack3-5 | Brings itself in.
Nine of Diamonds | .8-1.3 Linen m=c21 rosette9*.9 grain40*.4 @4,21 shoal20-50 | The curse of Scotland, about forty of them.
Dentist's Friend | 1.6-2.4 Mint tooth1.8 tooth=a wrinkle26*.6 *row9*.8 @16,20 hunt pack2-4 | Opens wide first.
Footlights | .5-.9 Wine m=fd8 *row16*1.4 @15,21,4 shoal50-120 | Everyone looks better above them.
Slice of Lemon | .4-.7 Lemon m=fff ring6*.8 glass1 film.5 t1.6 l1.6 @14,18 shoal50-130 | In the blue, going round and round.
Silver Lining | 1.2-2 Pearl m=fff mackerel7*.4 film1 *hem*.7 tail=c @15,7 pack5-9 | There is one. It bites.
Cut Glass | .9-1.4 Arctic net4*.8 glass2 silk30 film.9 clear.9 @22,15 shoal30-70 | Used for best.`),
  box: L(`
Hat Box | 1.2-2 Rose m=fff barber10*.9 grain30*.5 @0,18 nosy | There is something in it. It will not say.
Tea Caddy | 1.4-2.2 Bottle m=fc6 china6*1 glaze*.25 rough.1 handle=a @1,18 | One spoon each and one for the depth.
Strong Box | 2.6-4 Anthracite plate10*1.2 stud=a u.3,2 @9,2,8 guard | Combination lost with the last man who asked.
Sewing Box | 1.3-2 Linen patch4*.9 pin=a @9,1 nosy | Pins. Mind the pins.
Toolbox Tom | 1.8-2.8 Brick m=222 patch6*.6 plate12*1 handle=a @2,12 bold | Knows what that noise is and does not like it.
Gift Horse | 1.4-2.1 Poppy m=fff n=fd4 barber6*.9 glaze*.3 tail=d @18,0 pairs | Do not look at the teeth.
Music Box | 1-1.6 Lilac m=fd8 lace6*.9 *stars10*.6 handle=a @4,21 sings | Slower than it used to be.
Loaf | 1.6-2.6 Biscuit fade*.7 wart18*.7 g1.2 @3,0 pack2-5 | Warm. Rises.
Ballot Box | 1.7-2.4 Tar m=fff news3*.6 plate14*.7 @2,20 guard solo | Counts you twice.
Pandora's Aunt | 2-3 Iris m=f6d rosette5*.9 horn=b *veins*.8 @13,11 bluff | Opened it once herself. Everyone forgets that.
Lunch | 1.1-1.7 Tweed gingham6*.8 knit30*.6 handle=a @1,12 pack2-4 | Half past twelve, same wall, nobody speaks.
Hive | 1.5-2.4 Honey net10*.9 plate20*.9 u.5,3 *marks16*.8 @17,18 sings | Hums. Do not knock.
Cash Register | 1.8-2.6 Brass wood5*.6 stud=a horn=a @9,2 | Rings when it sees you.
Coffin Maker | 2.8-4.4 Ebony m=b85 wood3*.9 g.8 s.8,1.2,1.2 t.8 l.8 @13,10,8 follow | Has you measured before you turn round.
Dice | .8-1.3 Milk m=111 spot5*1 rough.12 glaze*.3 @21,0,4 pack2-6 | Comes in twos. Lands how it likes.
Brown Paper Parcel | 1.2-2 Biscuit m=542 stitch5*.6 wrinkle14*1 @9,12 shy | Return to sender. Sender not known.
Biscuit Tin | 1.4-2.2 Cobalt m=f5d rosette7*.8 glaze*.3 rough.12 @18,0 | Full of buttons. It was always buttons.
Tantalus | 1.5-2.3 Marmalade glass1 clear.7 film.5 rough.08 handle=a @5,19 | You can see it. You cannot have it.
Lamp Room | 1.6-2.5 Coal m=ffb *windows6*1.3 plate12*1 @3,13,16 nosy | Somebody is home. Several of them.
Reliquary | 1.4-2 Brass m=a12 n=2a8 rosette6*1 bead20*1 horn=b pin=a @8,10 rare | A finger, they say. Whose, they do not.
Jack | 1.2-1.9 Poppy m=fe4 n=25c gingham4*.9 tail=b horn=a @21,4 bluff | Goes round, goes round, goes round, and then.
Post Office Red | 1.8-2.8 Poppy m=111 fade*.4 glaze*.4 plate10*.6 t1.5 @1,12 | Last collection 1740 hours. Never emptied.
Deed Box | 2-3.2 Peat m=c94 news3*.4 plate16*.8 @9,8 sulk | Yours, all of it, if you could find the key.
Ice Box | 1.6-2.4 Arctic marble5*.4 glaze*.4 rough.08 film.5 @22,7 pack2-4 | The light goes off when it shuts. We think.`),
  coel: L(`
Old Neptune | 3-4.6 Navy m=9bd spot7*.6 scale18*1.4 u.3,2 dorsal=a @5,12,10 | Was here before the water. Says so.
Grandfather Clause | 3.4-5 Slate patch6*.5 scale16*1.4 beard=a helm=a @2,8 bold | Exempt.
Great-Uncle Mortimer | 2.8-4.2 Gravy marble4*.7 scale20*1.2 g1.4 @1,12,2 | Tells it again from the beginning.
Rear Admiral | 3.2-4.6 Cobalt m=fc4 line4*.8 plate16*1 helm=a sail1.5 @14,15 pack2-3 | Never seen the front of anything.
The Antiquary | 2.2-3.4 Verdigris m=742 rosette5*.5 scale22*1.3 silt.5 @9,8 thief | Would like to know what period you are.
Helmet of the Wye | 3-4.4 Rust plate12*1.4 helm=a tooth=a u.4,2 @12,10 guard | Armour in front. Second thoughts behind.
Mrs. Patience | 2.4-3.6 Damson spot9*.7 scale24*1 sail1.6 dorsal=b @5,13 | Has been waiting since the Devonian for you to finish.
Trilby | 2-3 Tweed fade*.8 helm=a grain30*.7 @20,12 follow | One notices the hat.
Fossil Bill | 3.4-5 Bone maze6*.8 scale14*1.5 u.5,2 silt.4 @8,6 asleep | Not extinct. Resting.
Ploughman's | 2.4-3.4 Sage m=742 mackerel5*.7 scale20*1.1 @6,1 parade pack3-6 | Walks behind what is not there any more.
Vestry Clerk | 1.8-2.8 Hymnal line9*.6 *lines8*.5 @2,8 | Minutes of the last meeting, taken as read, are not.
King Log | 4.5-7 Moss wood3*1 wrinkle12*1.4 silt.3 s1.2 dorsal=b @6,17 asleep | Does nothing. Has been the best of our governments.
Snuffbox | 1.4-2 Tobacco m=fc6 china5*.8 glaze*.4 tail=b @9,4 pack2-4 | Sneezes, and the mud goes everywhere.
Cold Harbour | 3-4.4 Frost m=357 saddle*.8 scale22*1 *row14*.8 lure=a @7,22,16 lure | A light in a window, on a coast with no houses.
Dredger | 3.8-5.6 Rubble plate10*1.4 l1.6 beard=a beard1.6 silt.5 @11,6 | Brings up things we had agreed to leave.
Sir Loin | 2.6-4 Jam m=fdc streak4*.8 wart18*.7 g1.4 @20,18 bluff | Knighted at table.
Tidewaiter | 2.2-3.2 Petrol m=f5c eyes5*.8 scale24*.9 dorsal=b tail=f @15,5 nosy | Gentlemen, nothing to declare?
The Remainder | 3-4.4 Cinder m=e53 freckle10*.7 scale18*1.2 *marks10*.9 @16,3,23 hunt | What was left when everything had been divided.
Copperplate | 2-3.2 Copper m=2a8 maze9*.6 scale28*1.1 @19,21 | Beautiful hand. Nothing legible.
Ur | 6-9 Peat m=fa5 rosette3*.6 scale12*1.6 u.6,1.5 helm=a tooth=b *veins*.6 @11,23 hunt rare | The first one. All the others are copies, and it is disappointed in them.`),
  flat: L(`
Doormat | 2-3.2 Biscuit m=542 knit18*1.2 rim=b @0,1,9 low | Welcome, it says. It does not mean it.
Threepenny Rug | 2.4-3.6 Wine m=fc6 n=246 rosette5*1 knit30*.8 rim=b tail=b @0,18 low | Was a Turkey carpet. Was a turkey, possibly.
Wet Leaf | 1.4-2.2 Leaf m=ff9 streak6*.7 wrinkle20*.6 leaf=a @17,18 pack3-7 | October, all year.
Flat Iron | 1.8-2.8 Anthracite fade*.5 glaze*.4 rough.15 g.8 s1.2,1 *belly*.8 @3,19 | Hot underneath. We found out.
Unmade Bed | 3.4-5.2 Lace m=9ac wrinkle10*1.4 rim=b g1.3 @23,13 asleep | Still warm.
Bailiff's Notice | 1.6-2.4 Milk m=111 news3*1 grain40*.4 @20,1,2 follow | Served.
Pancake Tuesday | 1.2-2 Biscuit marble6*.7 wart26*.5 g1.3 @0,3 shoal12-30 | Tossed by the tide, on both sides.
Playing Card | 1.1-1.6 Linen m=c12 eyes4*1 g.7 s1.3 rim=a @21,4 shoal15-40 | Fifty-one of them. Nobody will say.
Trap Door | 3-4.6 Rubble wood4*.7 plate8*1.2 silt.7 tooth1.4 @8,10,13 trap | A piece of floor with opinions.
Blanket Bog | 5-8 Moss m=b83 marble3*.9 wrinkle14*1 silt.6 crest=a @6,17 | You could land on it. One of us did.
Under Felt | 3-5 Ash grain24*1 silt.5 rim=b *hem*.5 @23,13 thief | What was under the carpet, under the carpet.
Handkerchief | 1-1.5 Dairy m=c33 gingham5*.7 hem.1 rim=b film.3 @14,18 pack3-7 | Dropped on purpose.
Weather Map | 2.4-3.6 Sky m=fff n=c33 maze4*.8 *lines5*.5 @2,15 | Rain later.
Pressed Flower | 1.6-2.4 Heather eyes5*.7 leaf=a glass1 @4,18 shy | From a summer nobody owns up to.
Black Spot | 2-3 Tar m=f33 eyes3*1 *marks4*1 @16,11,13 hunt | It has been passed to you.
Skimmed Milk | 2-3 Pearl glass1 film.6 clear.7 @22,14 pack4-8 | Thin, blue, and good for you.
Stage Trap | 2.6-4 Ebony m=fc6 stitch4*.8 thorn=a rim=b @21,8 trap | Through it went the ghost of Hamlet's father and two of our cameras.
Grave Cloth | 4-6.5 Moth wrinkle16*1.2 hem.12 rim=b tail=b *rings4*.6 @7,23 bold | Lays itself over things. Gently. For good.`),
};
