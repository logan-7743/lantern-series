# Ep06 shared reference sheets.  usage: mkjobs.py <key,key,...> -> jobs_<first>.json   (prompts written to ref/prompts/)
# Method copied from ep05/ref/scripts/mkjobs.py. Only drawn sheets are attached as references; never a photo of a real person.
import sys, json
R = '/Users/loganbishop/Documents/Personal/lantern-series/'
REF = R + 'ep06/ref/'; P = REF + 'prompts/'
ns = {}
exec(open(R + 'ep01/scripts/mkjobs.py').read().split('\nb = sys.argv[1]')[0], ns)
STYLE, NOTEXT, LOGAN = ns['STYLE'], ns['NOTEXT'], ns['LOGAN']
L5 = REF + 'logan_ep05.png'
GLASSES = REF + 'lantern_glasses.png'
ORIG = " An ORIGINAL fictional cartoon character, not based on and not resembling any real person."
EVERYDAY = (" EVERYDAY OUTFIT (identical in every figure): a tan-BROWN CORDUROY trucker JACKET with a CREAM sherpa-FLEECE COLLAR, worn open, two chest "
            "pockets with plain flaps and plain dark buttons, sleeves to the wrists; a plain BLACK crew-neck T-SHIRT; a plain brown leather BELT; "
            "mid-BLUE straight JEANS; plain WHITE low-top SNEAKERS with no stripes and no logos. No cap, no hat: bare-headed. No bag, no jewellery.")
SHEETBG = "a CHARACTER REFERENCE SHEET on a plain flat light-grey background with soft contact shadows under the feet"
COUNT = " Each full-body figure has exactly two arms and two legs and five fingers on each hand. "
THREE = ("with THREE drawings of the same character side by side, well spaced. LEFT: a full-body FRONT view facing the camera, head to shoes inside the "
         "frame. MIDDLE: a full-body THREE-QUARTER view, body turned toward camera-left, head to shoes inside the frame, the same height as the left "
         "figure. RIGHT: a large HEAD-AND-SHOULDERS CLOSE-UP, front view, filling the right third of the sheet, mouth closed. The face, hair, clothes "
         "and colours are identical in all three.")
ANIME = " Drawn with the same clean anime line and flat cel shading as the rest of the series: a simple clean face, not realistic, no heavy wrinkles or skin texture."
def j(out, prompt, refs=(), size='1536x1024', q='medium', fid='high'):
    open(P + out.replace('.png', '.prompt.txt'), 'w').write(prompt)
    d = {'out': REF + out, 'prompt': '@' + P + out.replace('.png', '.prompt.txt'), 'size': size, 'quality': q}
    if refs: d['refs'] = list(refs); d['fidelity'] = fid
    return d

BAI = ("Character \"Master Bai\": a Chinese man of 68, a retired 1980s kung-fu film star who did every one of his own stunts and now lives on a "
       "mountain; proud, grumpy, dry, very fit for his age." + ORIG + " About 170 cm, lean and wiry, straight-backed like an old dancer, big "
       "knuckled hands. Hair: iron-GREY, long, pulled up into ONE small tight TOPKNOT bun on the crown of his head with ONE plain wooden "
       "CHOPSTICK pushed through it sideways. Thick, bushy, jet-BLACK eyebrows (obviously dyed) that slant up at the outer ends. A short neat "
       "GREY CHIN BEARD (a small tuft on the chin only), NO moustache. Deep sun-tanned skin, narrow amused dark eyes, a thin flat unimpressed "
       "mouth. Clothes: a faded INDIGO-BLUE padded cotton Chinese JACKET with a stand collar and cloth knot buttons down the front, sleeves "
       "rolled to mid-forearm; loose plain mid-GREY jogging trousers; a plain BLACK elastic KNEE BRACE worn over the trousers on EACH knee; old "
       "flat WHITE canvas shoes with thin brown rubber soles; a small dented steel THERMOS flask hanging at his LEFT hip from a thin cord that "
       "crosses his chest. No glasses, no hat, no weapons, no logos, no writing.")
TIELAN = ("Character \"Tie Lan, the Iron Orchid\": a Chinese woman of 29, a world-champion strawweight cage fighter at an altitude training "
          "camp; calm, deadpan and frightening." + ORIG + " SMALL and compact: about 160 cm and 52 kg, strong shoulders, defined arms, "
          "powerful legs, an athlete's build, neither skinny nor bulky. Hair: black, pulled back hard from the forehead into ONE thick tight "
          "BRAID that hangs to the middle of her back, no fringe, a few short loose hairs at the temples. Face: round with a strong jaw, calm "
          "heavy-lidded dark eyes, straight thick eyebrows, a small flat nose, a level mouth that does not smile. Clothes: a fitted CHARCOAL-GREY "
          "long-sleeved high-neck training top; over it a plain BLACK WEIGHTED VEST with two rows of small rectangular weight pockets on the "
          "chest; plain DARK-RED (maroon) training SHORTS over BLACK full-length leggings; plain grey trail-running shoes; BOTH hands and wrists "
          "wrapped in ORCHID-PURPLE cloth HAND WRAPS with the fingers free. No gloves, no jewellery, no tattoos, no logos, no writing.")
MACAQUE = ("a TIBETAN MACAQUE, the stocky wild mountain monkey of Mount Emei in Sichuan, drawn as a REAL WILD ANIMAL: mean, bold and clever, "
           "NOT cute, NOT a mascot, NOT a chimpanzee, no big sparkling eyes, no smile. Heavy and thickset with broad shoulders and a deep "
           "chest; thick long shaggy GREY-BROWN fur; a paler grey-buff BEARD and cheek ruff framing the face; a BARE PINKISH-RED wrinkled "
           "face with a heavy brow ridge and a short muzzle; small close-set amber-brown eyes with a hard flat stare; a very SHORT STUBBY "
           "tail, almost none; dark grey hands and feet. No clothes, no collar, no tag.")
LAOLIU = ("Animal character \"Number Six\": ONE big adult MALE, the boss of the troop, about 25 kg: " + MACAQUE + " Marks that are the same "
          "in every drawing: ONE pale diagonal SCAR across the bridge of its nose, and a ragged BALD PATCH on top of its head between the ears.")
GRANNY = ("Character \"the stick granny\": a tiny Chinese woman of about 75 who sells bamboo monkey-sticks and corn at a mountain gate and has "
          "seen every kind of tourist." + ORIG + " About 148 cm, bent, wiry, a deeply tanned face, small bright eyes, a wide gap-toothed mouth. "
          "Hair: white, in a small low bun under a faded FLOWERED headscarf tied under the chin. Clothes: a thick dark-PURPLE quilted padded "
          "jacket, a dark-blue apron with one big front pocket (blank), black padded trousers, black CLOTH slip-on SHOES. No glasses, no "
          "badge, no logos, no writing.")
WARDEN = ("Character \"Warden Zhou\": a Chinese man of about 58, a monkey warden on a tourist mountain who has been robbed by monkeys every "
          "working day for thirty years." + ORIG + " About 165 cm, stocky, short-legged, a round weathered red-brown face, a wide flat nose, "
          "a grey stubble chin, tired patient eyes, one front tooth missing. A wide conical woven-bamboo STRAW HAT. Clothes: a sleeveless "
          "green-and-brown CAMOUFLAGE utility VEST with many pockets over a plain mustard-yellow long-sleeved shirt; dark-green work trousers; "
          "green rubber-soled canvas army shoes; a wooden Y-shaped SLINGSHOT hanging round his neck on a cord; a long plain BAMBOO POLE, taller "
          "than he is, held upright in one hand. No badge, no armband, no logos, no writing.")

K = {}
for key, desc, extra in [
   ('baishifu', BAI, "In the front view he stands straight with both hands clasped behind his back, chin slightly up, looking down his nose at the viewer. In the three-quarter view he is in a low, wide classical kung-fu READY STANCE: knees bent, his front arm extended with an open palm facing forward, his rear hand a fist at his hip. The topknot with the chopstick, the dyed black eyebrows, the grey chin tuft, the two knee braces and the thermos are the same in all three."),
   ('tielan', TIELAN, "In the front view she stands relaxed and square with her arms at her sides, wrapped hands loose, looking straight at the viewer with no expression. In the three-quarter view she is in a compact boxing stance throwing a straight jab with her lead hand, rear hand at her cheek, weight on the balls of her feet. The braid, the black weighted vest and the orchid-purple hand wraps are the same in all three."),
]:
    K[key] = j(key + '.png', STYLE + "\n" + desc + ANIME + "\nImage: " + SHEETBG + " " + THREE + " " + extra + COUNT + NOTEXT)
K['laoliu'] = j('laoliu.png', STYLE + "\n" + LAOLIU + "\n"
   "The attached image is ONLY a reference for a pair of GLASSES: thin DARK-GREY rectangular frames with ONE small ribbed matte-GOLD barrel on "
   "the outside of the wearer's RIGHT temple arm just behind the hinge. Do NOT draw the blond man or any human; copy only the glasses.\n"
   "Image: an ANIMAL REFERENCE SHEET on a plain flat light-grey background with soft contact shadows, with FOUR drawings of the SAME monkey, "
   "well spaced, the same size, fur and marks in each, cel-shaded with flat colours and a clean anime line. (1) LEFT: sitting hunched on its "
   "haunches, side-on three-quarter view, forearms on its knees, staring hard at the viewer, mouth shut. (2) CENTRE-LEFT: sitting upright, FRONT "
   "view, WEARING THE GLASSES on its face like a person (the dark-grey frames sit on its muzzle, the small gold barrel on ITS RIGHT temple, "
   "which is the VIEWER'S LEFT), looking smug. (3) CENTRE-RIGHT: mid-LEAP in profile, body stretched out, travelling to the right, holding "
   "the folded glasses in ONE fist. (4) RIGHT: a large HEAD close-up, front view, mouth wide open in a threat, showing long yellow canine "
   "teeth, the scar across its nose and the bald patch on its head clearly visible. Exactly one head, two arms, two legs and a stub of a "
   "tail in each drawing; a real macaque's proportions. " + NOTEXT, [GLASSES])
K['troop'] = j('troop.png', STYLE + "\n"
   "Animal characters: the TROOP. Each one is " + MACAQUE + "\n"
   "Image: an ANIMAL REFERENCE SHEET on a plain flat light-grey background with soft contact shadows, with SIX different monkeys of this "
   "same species in a row, well spaced, cel-shaded with flat colours and a clean anime line, all clearly smaller than a big male. (1) An "
   "adult FEMALE sitting on her haunches with her arms folded over her knees, bored. (2) A lean young male on all fours, head low, about to "
   "charge. (3) A juvenile, half adult size, standing upright on two legs with both hands out, begging and scheming. (4) An old fat female "
   "sitting like a sack with her belly out, scratching her ribs. (5) A mother walking on all fours with a small dark-furred infant clinging "
   "under her belly. (6) A young male seen from BEHIND, sitting, looking back over its shoulder with a sneer: a round rump, a stub of a tail. "
   "None has a scar on its nose and none has a bald patch. No two look the same. " + NOTEXT)
K['minors'] = j('minors.png', STYLE + "\n" + GRANNY + "\n" + WARDEN + ANIME + "\n"
   "Image: " + SHEETBG + " with FOUR drawings, well spaced. FAR LEFT: the stick granny, full body, front view, sitting on a tiny low wooden "
   "stool, holding up ONE thin green bamboo stick about a metre long in her right hand; beside her on the ground a bundle of the same sticks "
   "tied with string and a flat basket of yellow corn cobs. CENTRE-LEFT: Warden Zhou, full body, front view, standing, the bamboo pole "
   "upright in his right hand, the slingshot on his chest, straw hat on; he is clearly taller and much broader than the granny. CENTRE-RIGHT: "
   "a HEAD-AND-SHOULDERS close-up of the granny, front view, mouth closed, flowered headscarf. FAR RIGHT: a HEAD-AND-SHOULDERS close-up of "
   "Warden Zhou, front view, mouth closed, straw hat pushed back so the whole face shows." + COUNT + NOTEXT)
K['logan_ep06_noglasses'] = j('logan_ep06_noglasses.png', STYLE + "\n" + LOGAN + EVERYDAY + "\n"
   "The attached image is Logan's character sheet. REDRAW THE SAME SHEET: the same three drawings, the same layout, the same face, hair, build "
   "and exactly the same clothes (brown corduroy jacket with cream fleece collar, black t-shirt, brown belt, blue jeans, white sneakers). "
   "CHANGES, and only these: (a) he is NOT WEARING GLASSES in any of the three drawings: REMOVE the glasses completely, bare face, both eyes "
   "and both eyebrows fully visible, no frames, no lenses, nothing on his nose or ears, and no glasses in his hands or pockets. (b) He is "
   "short-sighted and SQUINTING: eyes narrowed, brow pinched, head pushed slightly forward, trying to see. (c) ONE small red SLAP MARK on HIS "
   "LEFT CHEEK (the cheek on the VIEWER'S RIGHT in a front view): four short thin finger streaks from a small monkey's hand, about half the "
   "size of a human handprint. (d) ONE round red swollen LUMP, the size of a walnut, in the CENTRE of his forehead just below the hairline. "
   "Nothing else on his face: no tape, no blood, clean-shaven.\n"
   "Image: " + SHEETBG + " with THREE drawings of Logan side by side, well spaced. LEFT: a full-body FRONT view facing the camera, head to shoes "
   "inside the frame, both arms held a little out in front of him with open empty hands, feeling his way. MIDDLE: a full-body THREE-QUARTER "
   "view, his body and nose turned toward camera-left, arms at his sides, squinting. RIGHT: a large HEAD-AND-SHOULDERS CLOSE-UP, front view "
   "facing the camera, filling the right third of the sheet: NO glasses, squinting grey-blue eyes, the slap mark on the cheek on the viewer's "
   "right, the lump in the centre of the forehead, the cream fleece collar at his neck." + COUNT + NOTEXT, [L5])
K['props'] = j('props.png', STYLE + "\n"
   "Image: a PROP REFERENCE SHEET on a plain flat light-grey background with soft contact shadows, NO hands and NO people, SIX separate "
   "objects, well spaced in two rows of three, each drawn clean and simple. (1) A long-handled LANDING NET: a round hoop about 50 cm across "
   "with a deep bag of dark-GREEN mesh, on a plain silver telescopic aluminium pole about two metres long with a black rubber grip. (2) A "
   "plain green BAMBOO STICK about one metre long and as thick as a thumb, with the knots of the bamboo showing. (3) ONE cooked CORN COB, "
   "bright yellow kernels, with a short stub of stalk as a handle and two pale husk leaves folded back. (4) A big white porcelain BOWL of "
   "Sichuan beef NOODLES in dark red chilli-oil soup with green coriander on top, and a pair of plain pale WOODEN CHOPSTICKS resting across "
   "the rim. (5) ONE plain white steamed BUN (mantou), round and smooth. (6) A simple wooden Y-shaped SLINGSHOT with a brown rubber band and "
   "a small leather pouch. " + NOTEXT)
K['set_gate'] = j('set_gate.png', STYLE + "\n"
   "Setting: the ENTRANCE to the wild-monkey zone at the foot of a great forested mountain in Sichuan (Mount Emei), on a cool misty MORNING. "
   "Tall dark-green cedar and fir trees, hanging mist, wet stone.\n"
   "Image: ONE WIDE ESTABLISHING VIEW, NO people and NO animals at all, camera at standing eye height. LAYOUT (exactly this): a wide flat "
   "forecourt of wet grey stone paving across the foreground. In the CENTRE, a traditional Chinese wooden GATE ARCH with two thick dark-red "
   "posts and a grey-tiled double roof with upturned corners; the name board under the roof is completely BLANK. Through the arch, a stone "
   "path leads back toward a narrow SUSPENSION BRIDGE, small in the distance, and steep green forest. On the LEFT of the forecourt, a low "
   "rough stone WALL about knee height running to the left edge, with forest behind it. On the RIGHT, a small wooden vendor's STALL: a "
   "plank table under a faded blue cloth awning, with a bundle of bamboo sticks leaning on it and a flat basket of yellow corn cobs on "
   "the table. Just RIGHT of the gate post stands a wooden NOTICEBOARD on two legs with a completely BLANK cream board. No writing "
   "anywhere. " + NOTEXT)
K['set_bridge'] = j('set_bridge.png', STYLE + "\n"
   "Setting: a pedestrian SUSPENSION BRIDGE across a deep forested gorge in the wild-monkey zone of a mountain in Sichuan (Mount Emei), on a "
   "cool bright misty morning. A rushing green stream over boulders far below.\n"
   "Image: ONE WIDE ESTABLISHING VIEW of the EMPTY bridge, NO people and NO animals at all, camera standing ON the bridge deck at eye "
   "height, about one third of the way along, looking straight down its length to the far end. LAYOUT (exactly this): the deck is made of "
   "worn wooden PLANKS about two metres wide, running away from the camera in strong one-point perspective. On BOTH sides, a waist-high "
   "RAILING made of two heavy rusty iron CHAINS strung between short iron posts, with wire mesh below the lower chain. Two thick steel "
   "suspension CABLES sweep up from the railings to a pair of tall grey stone bridge TOWERS at the far end. Beyond the far towers, a flight "
   "of steep stone STEPS climbs up into dark forest. On both sides, the gorge: mossy cliffs, leaning trees with thick bare branches that "
   "reach in over the railings, mist. No signs, no flags, no writing. " + NOTEXT)
K['set_steps'] = j('set_steps.png', STYLE + "\n"
   "Setting: an old pilgrim STAIRWAY climbing a steep forested mountainside in Sichuan (Mount Emei), in the morning. Huge dark cedar "
   "trees, moss, ferns, shafts of misty light.\n"
   "Image: ONE WIDE ESTABLISHING VIEW, NO people and NO animals at all, camera at the bottom looking UP the stairway. LAYOUT (exactly this): a "
   "straight flight of TWELVE wide worn grey stone STEPS, about three metres wide, with a low mossy stone kerb on each side, fills the lower "
   "half of the picture. At the TOP of the twelve steps, a flat stone LANDING, and standing on it a small old wooden mountain GATE: two plain "
   "dark-red posts and a little grey-tiled roof, with ONE thick dark wooden CROSS-BEAM between the posts set LOW, at the height of a tall "
   "man's forehead, so that anyone walking through must duck. Beyond the gate, more steps climb away and curve out of sight to the right "
   "among the trees. On the RIGHT side of the landing, a wide flat ledge of paving beside the path, like a small viewing platform. On the "
   "LEFT, one big tree with a long bare horizontal branch reaching over the steps. The name board on the gate is BLANK. No signs, no "
   "writing. " + NOTEXT)
K['set_gondola'] = j('set_gondola.png', STYLE + "\n"
   "Setting: the INSIDE of a small modern six-seat CABLE-CAR GONDOLA cabin climbing a forested mountain in Sichuan (Mount Emei), late "
   "morning, mist and treetops far below.\n"
   "Image: ONE WIDE INTERIOR VIEW of the EMPTY cabin, NO people and NO animals at all, camera at seated eye height at one side of the cabin "
   "looking across it. LAYOUT (exactly this): the cabin is a small box about two metres square with big clear glass WINDOWS on all four "
   "sides from knee height to the roof. Two plain grey moulded plastic BENCH seats for three people face each other: one along the LEFT "
   "wall and one along the RIGHT wall, with a bare grey ribbed floor between them. In the FAR wall, between the benches, the uphill "
   "end WINDOW, and through it the thick steel haul cable rising steeply and ONE other gondola cabin of the same kind, white with a "
   "grey roof, about twenty metres ahead and higher up. On the CEILING, a small round speaker grille and next to it a small black dome "
   "CAMERA. On the wall beside the far window, a round RED push BUTTON on a small plain steel plate (blank, no label). White cabin frame, "
   "grey roof. No stickers, no maps, no notices, no writing. " + NOTEXT)
K['set_summit'] = j('set_summit.png', STYLE + "\n"
   "Setting: a stone TERRACE at the summit of a high mountain in Sichuan (Mount Emei), 3,000 metres up, in clear cold afternoon light, "
   "ABOVE a flat white SEA OF CLOUDS that stretches to the horizon under a deep blue sky.\n"
   "Image: ONE WIDE ESTABLISHING VIEW of the EMPTY terrace, NO people and NO animals at all, camera at standing eye height at the top of the "
   "steps that arrive at the front edge of the terrace. LAYOUT (exactly this): a broad flat terrace of pale grey stone slabs. Along the BACK "
   "edge, a waist-high carved stone BALUSTRADE with square posts, and beyond it nothing but the drop and the sea of clouds. On the LEFT, the "
   "end wall and corner of an old TEMPLE HALL: a dark-red plastered wall about three metres high, a heavy grey-tiled roof with an upturned "
   "EAVE CORNER that juts out over the balustrade and the drop, a ridge along the top. In front of the temple wall, a big round bronze "
   "INCENSE BURNER on three legs, waist high, with a little grey ash in it. On the RIGHT, a small open-air NOODLE STALL: a low wooden "
   "table with four low wooden STOOLS under a faded BLUE canvas awning on bamboo poles, a steaming steel pot on a coal stove behind it, a "
   "stack of white bowls. The middle of the terrace is open and empty. No flags with writing, no signs, no writing anywhere. " + NOTEXT)
keys = sys.argv[1].split(',')
json.dump([K[k] for k in keys], open(REF + 'scripts/jobs_' + keys[0] + '.json', 'w'), indent=1, ensure_ascii=False)
print('jobs_' + keys[0] + '.json', len(keys))
