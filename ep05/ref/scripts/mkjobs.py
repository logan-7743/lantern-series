# Ep05 shared reference sheets.  usage: mkjobs.py <key,key,...> -> jobs_<first>.json   (prompts written to ref/prompts/)
# Method copied from ep04/ref/scripts/mkjobs.py. Only drawn sheets are attached as references; never a photo of a real person.
import sys, json
R = '/Users/loganbishop/Documents/Personal/lantern-series/'
REF = R + 'ep05/ref/'; P = REF + 'prompts/'
ns = {}
exec(open(R + 'ep01/scripts/mkjobs.py').read().split('\nb = sys.argv[1]')[0], ns)
STYLE, NOTEXT, LOGAN, DUO = ns['STYLE'], ns['NOTEXT'], ns['LOGAN'], ns['DUO']
L4 = R + 'ep04/ref/logan_ep04.png'
SPIES = R + 'ep01/gen/sheet_spies.png'
ORIG = " An ORIGINAL fictional cartoon character, not based on and not resembling any real person."
GL_ON = (" GLASSES (ON in every figure): simple modern thin-rimmed glasses with slim DARK-GREY rectangular frames with slightly rounded corners, "
         "not oversized, clear lenses, thin straight dark-grey temple arms.")
EVERYDAY = (" EVERYDAY OUTFIT (identical in every figure): a tan-BROWN CORDUROY trucker JACKET with a CREAM sherpa-FLEECE COLLAR, worn open, two chest "
            "pockets with plain flaps and plain dark buttons, sleeves to the wrists; a plain BLACK crew-neck T-SHIRT; a plain brown leather BELT; "
            "mid-BLUE straight JEANS; plain WHITE low-top SNEAKERS with no stripes and no logos. No cap, no hat: bare-headed. No bag, no jewellery.")
CLEAN = (" HIS FACE IS NOW COMPLETELY HEALED AND CLEAN: NO tape on his nose, NO plaster, NO handprints or pink marks on his cheeks, NO scab on his lip, "
         "NO bruise or yellow mark near either eye, NO blood, NO stubble (clean-shaven). Plain healthy fair skin. Both shoulders at the same normal height.")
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

LUYE = ("Character \"Lu Ye\": a Chinese man of 24, a flashy young professional bantamweight fighter and video star, cocky and quick." + ORIG +
        " SMALL and light: about 168 cm, lean, wiry and sharply defined, narrow waist, long legs for his height (a kickboxer's build, not bulky). "
        "Hair: bleached SILVER-WHITE, short, with BLACK roots showing and the sides shaved to dark stubble; the top is spiky and pushed up and back. "
        "ONE shaved SLIT through the tail of his LEFT eyebrow. Sharp dark eyes, thin dark eyebrows, high cheekbones, a narrow chin, a lopsided "
        "cocky half-grin. One small plain silver hoop EARRING in his LEFT ear. Clothes: a glossy WHITE zip TRACK JACKET with MINT-GREEN shoulder "
        "panels, worn OPEN over a plain fitted BLACK sleeveless training top; matching MINT-GREEN track trousers with one plain white side stripe, "
        "tapered at the ankle; chunky plain WHITE trainers; a thin plain silver chain at his neck. NO tattoos anywhere, no gloves, no cap, no "
        "logos, no writing on the clothes.")
KEEPER = ("Character \"Sister Tan\": a Chinese woman of about 45, a senior giant-panda keeper who has no patience for tourists." + ORIG +
          " About 158 cm, sturdy and strong, broad shoulders, thick forearms, sun-browned skin. Hair: black, in a short blunt practical BOB tucked "
          "behind her ears, with a plain OLIVE-GREEN cloth sun hat with a narrow brim. Face: square, flat unimpressed stare, strong eyebrows, a "
          "mouth turned down at one corner. Clothes: a plain dark FOREST-GREEN short-sleeved work SHIRT with two chest pockets, tucked into plain "
          "KHAKI cargo work trousers, the trousers tucked into tall BLACK RUBBER BOOTS; thick grey work GLOVES; a small WHITE hand-held MEGAPHONE "
          "hanging at her hip from a strap across her body. No badge, no name tag, no logos, no writing.")
BOSS = ("Character \"Boss Jiang\": a Chinese man of about 55 who owns a loud Sichuan hotpot restaurant, a cheerful shark." + ORIG + " TALL and THIN, "
        "about 182 cm, all elbows and long neck, a small pot belly. Hair: dyed JET-BLACK, slicked into a thin shiny COMB-OVER. CLEAN-SHAVEN, no "
        "moustache, no beard. Long narrow face, big ears, small sharp eyes that crinkle, a huge delighted grin, a toothpick at the corner of his "
        "mouth. Clothes: a loud short-sleeved SHIRT printed with big RED FLOWERS on dark blue, under a plain bright-RED BIB APRON with a front "
        "pocket (blank, no writing); plain black trousers; plain brown plastic slide sandals; a string of brown wooden BEADS on his left wrist. "
        "No hat, no glasses, no logos.")
ATTENDANT = ("Character \"the train attendant\": a Chinese woman of about 40 who sells snacks from a trolley on a slow overnight train and has "
             "said the same sentence ten thousand times." + ORIG + " About 162 cm, solid. Hair: black, scraped into a tight round BUN at the back. "
             "Face: round, bored half-closed eyes, flat mouth. Clothes: a plain NAVY-BLUE uniform jacket with plain silver buttons, a plain "
             "navy knee-length skirt, a small RED neck scarf tied at the collar, a plain navy brimless uniform cap, flat black shoes. No badge, "
             "no name tag, no logos, no writing.")
PANDA = ("Animal character \"Gungun\": ONE adult GIANT PANDA at a panda base, drawn as a real animal, NOT a cute mascot. Big, heavy and saggy, about "
         "110 kg. The white fur is GRUBBY: yellowish-cream with grass stains and dust, not clean white. Black ears, black eye patches, black "
         "shoulders, arms and legs. Small dark eyes, HALF-CLOSED and completely bored, a flat unimpressed mouth. One bamboo LEAF stuck on top of "
         "its head between the ears. The TIP OF ITS LEFT EAR has a small notch missing. No clothes, no collar, no tag.")

K = {}
K['logan_ep05'] = j('logan_ep05.png', STYLE + "\n" + LOGAN + GL_ON + EVERYDAY + CLEAN + "\n"
   "The attached image is Logan's character sheet from last week, when his face was hurt. REDRAW THE SAME SHEET: the same three drawings, the "
   "same layout, the same face, hair, build, glasses and exactly the same clothes (brown corduroy jacket with cream fleece collar, black t-shirt, "
   "brown belt, blue jeans, white sneakers). CHANGES, and only these: REMOVE the white tape from his nose; REMOVE the pink handprint marks from "
   "both cheeks; REMOVE the scab from his lower lip; REMOVE the yellow mark by his eye; his skin is clean and even; both shoulders are level and "
   "he stands upright, rested, with a calm slightly wary expression, mouth closed.\n"
   "Image: " + SHEETBG + " with THREE drawings of Logan side by side, well spaced. LEFT: a full-body FRONT view facing the camera, head to shoes "
   "inside the frame, arms hanging at his sides with the hands visible and empty. MIDDLE: a full-body THREE-QUARTER view, his body and nose "
   "turned toward camera-left, arms at his sides. RIGHT: a large HEAD-AND-SHOULDERS CLOSE-UP, front view facing the camera, filling the right "
   "third of the sheet: glasses ON, clean healed face, clean-shaven, bright grey-blue eyes, the cream fleece collar at his neck." + COUNT + NOTEXT, [L4])
K['spies_ep05'] = j('spies_ep05.png', STYLE + "\n" + DUO + "\n"
   "The attached image is the model sheet of these two men: keep both faces, builds, hair, Thin Bro's big round wire glasses and Fat Bro's thin "
   "moustache exactly. NEW TOURIST DISGUISE for this episode (they are following someone round a panda park and think they blend in). BOTH wear "
   "the same navy-blue overalls over grey t-shirts and work boots as before, with NO headsets now, and on top: each wears a fluffy PANDA-EAR "
   "HEADBAND (a thin black band with two round black plush ears) and has a plain black CAMERA with a long lens hanging on a neck strap. FAT BRO "
   "also has a small white PLASTER strip across the bridge of his nose and holds a steamed bun shaped like a panda's face with one bite taken out. "
   "THIN BRO holds a pen and a clipboard notebook.\n"
   "Image: " + SHEETBG + " with THREE drawings, well spaced. LEFT: Fat Bro, full body, front view, head to boots inside the frame. MIDDLE: Thin "
   "Bro, full body, front view, head to boots inside the frame, clearly a head taller and much thinner. RIGHT: both men crouched side by side "
   "peering out between green BAMBOO stalks, seen from the chest up, panda ears above the leaves, Fat Bro on the left, Thin Bro on the right, "
   "both deadly serious." + COUNT + NOTEXT, [SPIES])
for key, desc, extra in [
   ('luye', LUYE, "In the front view he stands with his weight on one leg, thumbs hooked in his jacket pockets, chin up. In the three-quarter view he is in a light, bouncy kickboxing stance, both open hands raised loosely in front of his chest. The silver-white hair with black roots, the eyebrow slit and the single earring are the same in all three."),
   ('keeper', KEEPER, "In the front view she stands with a bundle of long green BAMBOO stalks balanced on her right shoulder, held with her right gloved hand, the megaphone hanging at her left hip. In the three-quarter view she holds the white megaphone up to her mouth with one hand and points at the ground with the other. The olive sun hat is on in all three."),
   ('boss', BOSS, "In the front view he holds a long-handled steel LADLE upright in one hand like a staff, the other hand on his hip. In the three-quarter view he holds a plain white enamel BOWL heaped with dried RED CHILLIES in both hands, about to tip it."),
   ('attendant', ATTENDANT, "In the front view her arms hang at her sides. In the three-quarter view she pushes a narrow stainless-steel SNACK TROLLEY with two shelves piled with plain unlabelled packets, cans, bottles of water and paper cups of instant noodles, both hands on its handle."),
]:
    K[key] = j(key + '.png', STYLE + "\n" + desc + ANIME + "\nImage: " + SHEETBG + " " + THREE + " " + extra + COUNT + NOTEXT)
K['panda'] = j('panda.png', STYLE + "\n" + PANDA + "\n"
   "Image: an ANIMAL REFERENCE SHEET on a plain flat light-grey background with soft contact shadows, with FOUR drawings of the SAME panda, well "
   "spaced, the same size and markings in each. (1) LEFT: lying flat on its BACK fast asleep, belly up, all four legs flopped open, mouth "
   "slightly open, seen from the side and slightly above. (2) CENTRE-LEFT: SITTING upright on its rump facing the camera like a fat man on a "
   "sofa, back legs stuck out in front, holding ONE thick green bamboo stalk in both front paws, the stalk snapped in two at its mouth, chewing, "
   "staring straight at the viewer with bored half-closed eyes. (3) CENTRE-RIGHT: seen from directly BEHIND, walking away on all fours: a big "
   "round rump with a short stubby cream tail, black back legs. (4) RIGHT: a large HEAD close-up, front view, bored half-closed eyes, the bamboo "
   "leaf on its head, the notch in its LEFT ear tip (the ear on the VIEWER'S RIGHT). Exactly one head, four legs, a real bear's proportions. " + NOTEXT)
K['set_train'] = j('set_train.png', STYLE + "\n"
   "Setting: the inside of a HARD-SEAT carriage on an old slow Chinese overnight train, at NIGHT. Hard greenish-white fluorescent strip lights, "
   "black windows with a few passing lights, everything a little worn.\n"
   "Image: ONE WIDE ESTABLISHING VIEW down the length of the EMPTY carriage, NO people at all, camera at standing eye height in the centre "
   "AISLE looking toward the far end. LAYOUT (exactly this): a narrow aisle down the middle. On the LEFT of the aisle, rows of high straight-"
   "backed bench SEATS for THREE people, upholstered in dark BLUE cloth with plain WHITE cloth head covers, arranged in facing pairs with a "
   "small fixed TABLE at the window between each pair. On the RIGHT of the aisle, the same facing bench seats but for TWO people, each pair "
   "with its small window table. Steel LUGGAGE RACKS run above the windows on both sides, loaded with bags, striped woven sacks and cardboard "
   "boxes. Short blue curtains pushed back at each window. On the nearest left-hand table: two paper cups of instant noodles and a steel "
   "thermos. Small blank plates above the seats where seat numbers would be (leave them blank). At the FAR END of the aisle, a sliding DOOR "
   "with a square glass window, closed, leading to the next carriage. Pale cream walls, speckled grey floor. No signs, no notices, no "
   "writing anywhere. " + NOTEXT)
K['set_hotpot'] = j('set_hotpot.png', STYLE + "\n"
   "Setting: a loud old neighbourhood HOTPOT restaurant in Chengdu, Sichuan, at NIGHT, open to the street at the front. Everything is red and "
   "brass: red paper lanterns in rows under the ceiling, dark wooden beams, a haze of chilli steam, warm yellow bulbs.\n"
   "Image: ONE WIDE ESTABLISHING VIEW of the EMPTY restaurant, NO people at all, camera at seated eye height. LAYOUT (exactly this): in the "
   "CENTRE FOREGROUND, the hero table: a square dark WOODEN TABLE with a round hole in the middle holding a wide BRASS hotpot POT over a gas "
   "burner, the pot full of dark-red oily BROTH, bubbling, thickly covered with whole dried red chillies and peppercorns, steam rising; round "
   "the pot, small plates of raw food (thin meat slices, leafy greens, tofu, mushrooms), two small dipping bowls, two pairs of chopsticks; a "
   "long wooden BENCH on the LEFT side of the table and another on the RIGHT side, both empty. Behind it, more identical tables with pots, "
   "empty. On the BACK WALL, a serving hatch to a steamy kitchen on the left and a tall glass-door FRIDGE full of plain unlabelled bottles and "
   "cartons on the right. On the RIGHT, the open shop front with a dark wet street and coloured lights outside. Plain blank red banners hang "
   "on the walls (completely blank, no writing). Warm red-gold palette. " + NOTEXT)
K['set_panda'] = j('set_panda.png', STYLE + "\n"
   "Setting: an outdoor giant-panda ENCLOSURE at a panda breeding base in Chengdu, Sichuan, on a cool misty MORNING. Tall green bamboo "
   "everywhere, soft grey-green light.\n"
   "Image: ONE WIDE ESTABLISHING VIEW, NO people and NO animals at all, camera at standing eye height on the visitor path. LAYOUT (exactly "
   "this): across the BOTTOM of the picture, the visitor PATH of grey stone paving, and along its far edge a waist-high RAILING of round wooden "
   "logs running the full width of the picture from left to right. Beyond the railing, a dry grassy MOAT about two metres wide, then the "
   "panda's YARD: a sloping lawn; in the CENTRE of the yard a low wide WOODEN PLATFORM built of thick logs, about one metre high, like a big "
   "table with a log ramp up to it, empty; to the LEFT of the platform a heap of cut green BAMBOO stalks on the grass; to the RIGHT a tree "
   "with a tyre swing. Behind the yard, a dense wall of tall bamboo and misty trees. On the path at the far LEFT stands one plain wooden "
   "signpost with a completely BLANK board. No writing anywhere. " + NOTEXT)
K['set_clearing'] = j('set_clearing.png', STYLE + "\n"
   "Setting: a small paved CLEARING inside a panda base in Chengdu, Sichuan, on a bright cool MORNING, walled in on all sides by very tall "
   "dense green BAMBOO. Sunlight comes down through the leaves in soft shafts.\n"
   "Image: ONE WIDE ESTABLISHING VIEW of the EMPTY clearing, NO people and NO animals at all, camera at standing eye height. LAYOUT (exactly "
   "this): the ground is round grey stone paving about eight metres across. On the LEFT edge, the bamboo is a thick unbroken wall of stalks "
   "and leaves (someone will burst out of it later). In the CENTRE BACKGROUND, a big smooth pale BOULDER as tall as a person, with bamboo "
   "behind it. On the RIGHT, a paved PATH leaves the clearing and runs back about thirty metres to a small single-storey PUBLIC TOILET "
   "building with white walls, a grey tiled roof and two plain doorways side by side, half hidden by bamboo; a small plain blank sign plate "
   "beside each doorway (blank, no symbols, no writing). One plain wooden BENCH in the right foreground. No lights, no equipment, no litter, "
   "no signs with writing. " + NOTEXT)
K['props'] = j('props.png', STYLE + "\n"
   "Image: a PROP REFERENCE SHEET on a plain flat light-grey background with soft contact shadows, NO hands and NO people, FIVE separate "
   "objects, well spaced in a row, each drawn clean and simple. (1) A video RING LIGHT: a white circular LED ring about 45 cm across, glowing "
   "soft white, mounted on top of a thin black three-legged light STAND about as tall as a person, a small empty phone clip in the middle of "
   "the ring; standing upright, intact. (2) THE SAME ring light BROKEN, lying on its side on the ground: the stand bent, the white ring "
   "CRACKED right through in one place with a dark gap, switched off and dull grey. (3) A tour guide's FLAG: a small plain bright-YELLOW "
   "TRIANGULAR pennant on a thin silver telescopic POLE about one metre long, completely blank, no writing. (4) A plain bright-YELLOW "
   "baseball CAP, blank, no writing, the kind a tour group wears. (5) A small WHITE hand-held MEGAPHONE with a grey grip and a wrist strap, "
   "blank. " + NOTEXT)
keys = sys.argv[1].split(',')
json.dump([K[k] for k in keys], open(REF + 'scripts/jobs_' + keys[0] + '.json', 'w'), indent=1, ensure_ascii=False)
print('jobs_' + keys[0] + '.json', len(keys))
