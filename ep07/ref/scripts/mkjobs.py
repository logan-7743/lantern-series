# Ep07 shared reference sheets.  usage: mkjobs.py <key,key,...> -> jobs_<first>.json   (prompts written to ref/prompts/)
# Method and wording copied from ep06/ref/scripts/mkjobs.py. Only drawn sheets are attached; never a photo of a real person.
import sys, json
R = '/Users/loganbishop/Documents/Personal/lantern-series/'
REF = R + 'ep07/ref/'; P = REF + 'prompts/'
ns = {}
exec(open(R + 'ep06/ref/scripts/mkjobs.py').read().split("\nK = {}")[0], ns)
STYLE, NOTEXT, LOGAN, SHEETBG, COUNT, THREE, ANIME, ORIG = (ns[k] for k in 'STYLE NOTEXT LOGAN SHEETBG COUNT THREE ANIME ORIG'.split())
def j(out, prompt, refs=(), size='1536x1024', q='medium', fid='high'):
    open(P + out.replace('.png', '.prompt.txt'), 'w').write(prompt)
    d = {'out': REF + out, 'prompt': '@' + P + out.replace('.png', '.prompt.txt'), 'size': size, 'quality': q}
    if refs: d['refs'] = [REF + r for r in refs]; d['fidelity'] = fid
    return d
LUYE_KIT = ("FIGHT KIT (identical in every figure): BARE CHEST and bare arms, NO tattoos anywhere, no chain, no jacket, no shirt; plain WHITE fight SHORTS to "
            "mid-thigh with thin MINT-GREEN trim on the hem and side seams; BAREFOOT; small open-finger WHITE MMA GLOVES with plain white wrist straps, fingertips bare. "
            "No shin guards, no logos, no writing.")
LOGAN_KIT = ("TRAINING KIT (identical in every figure): a fitted plain BLACK SHORT-SLEEVE RASHGUARD with thin GOLD raglan shoulder seams; plain NAVY-BLUE shorts to just "
             "above the knee; BAREFOOT; small open-finger plain BLACK MMA GLOVES, fingertips bare. NO GLASSES. No logos, no writing, no mark on the gloves.")
HOODIE = ("RUNNING OUTFIT (identical in every figure): a plain BLACK pullover HOODIE, hood down, black drawstrings, one front kangaroo pocket; plain BLACK SWEATPANTS with the cuffs "
          "TUCKED INTO light-GREY crew SOCKS; plain WHITE running shoes. No cap, bare-headed.")
DESK = ("Character \"the front desk\": a Chinese woman of 22, the receptionist of a glossy fight gym that is really a video studio; relentlessly, professionally cheerful." + ORIG +
        " About 163 cm, slim, very upright. Hair: jet BLACK, a glossy high PONYTAIL and a perfectly straight, ruler-cut FRINGE just above the eyebrows. Round face, big bright dark eyes, "
        "rosy cheeks, a wide fixed customer-service SMILE that never changes and does not quite reach the eyes. A slim white telephone HEADSET with one small microphone on a stalk by her LEFT "
        "cheek. Clothes: a fitted MINT-GREEN short-sleeved POLO SHIRT with a white collar, buttoned to the top; white trousers; plain white trainers. No glasses, no name badge, no jewellery, no logos, no writing.")
K = {}
K['luye_fight'] = j('luye_fight.png', STYLE + "\nThe attached image is the character sheet of LU YE, a 24-year-old fictional fighter, 168 cm, lean, wiry and sharply defined. KEEP his face, his hair "
   "(short spiky silver-white, black roots, sides shaved to dark stubble), the shaved SLIT through the tail of HIS LEFT eyebrow (viewer's RIGHT in a front view) and the one small silver hoop in HIS LEFT ear, "
   "exactly as they are. CHANGE ONLY his clothes. " + LUYE_KIT + ANIME + "\nImage: " + SHEETBG + " " + THREE + " In the front view he stands relaxed, gloved hands loose at his sides. In the middle figure he is in a bouncy "
   "SOUTHPAW kickboxing stance, body turned toward camera-left: HIS RIGHT foot is the FRONT foot and his RIGHT glove the front hand; his LEFT foot is behind him, his LEFT glove by his chin; heels light. "
   "The close-up shows a serious face, bare shoulders, no grin." + COUNT + NOTEXT, ['luye.png'])
K['logan_fight'] = j('logan_fight.png', STYLE + "\n" + LOGAN + " " + LOGAN_KIT + "\nThe FIRST attached image is Logan's face, bare without glasses; the SECOND shows the training clothes. Same man, same face, same hair, same build. IGNORE the "
   "red lump, the red cheek marks and the brown jacket in the first image: his forehead and BOTH cheeks are smooth and clean." + ANIME + "\nImage: " + SHEETBG + " with THREE drawings of Logan side by side, well spaced. "
   "LEFT: full-body FRONT view, unhurt, standing square, hands loose, squinting because he cannot see. "
   "MIDDLE: full-body view facing the camera, later in the fight: feet a shoulder's width apart, slightly crooked, HIS RIGHT ELBOW (on the VIEWER'S LEFT) clamped tight down against HIS RIGHT lower ribs, that forearm folded across his front with the "
   "glove low; HIS LEFT glove (viewer's right) up at his cheek; sweating, nose red, in pain but standing. "
   "RIGHT: a large HEAD-AND-SHOULDERS CLOSE-UP, front view, NO glasses, squinting grey-blue eyes, sweat, the tip and bridge of the nose RED and a little swollen, black rashguard collar with the gold seams. "
   "NO blood anywhere, no cuts, no bruises, no lump, no tape." + COUNT + NOTEXT, ['logan_ep06_noglasses.png', 'logan_training_ep01.png'])
K['logan_hoodie'] = j('logan_hoodie.png', STYLE + "\n" + LOGAN + " " + HOODIE + "\nThe attached image is Logan's character sheet. REDRAW THE SAME SHEET with the same three drawings, face, hair, build and the SAME thin dark-grey rectangular GLASSES, "
   "with ONE small ribbed matte-GOLD barrel on the outside of HIS RIGHT temple arm just behind the hinge (the VIEWER'S LEFT in a front view) and nothing on the left arm. CHANGE ONLY the clothes, to the running outfit. "
   "Clean face: no bruise, no tape, no marks." + ANIME + "\nImage: " + SHEETBG + " " + THREE + COUNT + NOTEXT, ['logan_ep05.png', 'lantern_glasses.png'])
K['frontdesk'] = j('frontdesk.png', STYLE + "\n" + DESK + ANIME + "\nImage: " + SHEETBG + " " + THREE + " In the front view she stands with both hands folded at her waist, smiling. In the three-quarter view she holds a plain "
   "white clipboard and a pen, about to write, smiling exactly the same smile. The smile, the fringe and the headset are the same in all three." + COUNT + NOTEXT)
GYM = ("a new, very bright, very expensive fight gym that is mostly a VIDEO STUDIO. White walls with broad flat MINT-GREEN panels, pale polished floor, white ceiling with cool even light. At the far end stands a raised "
       "BOXING RING: a square platform about a metre high with a plain WHITE skirt, a WHITE canvas, four corner posts with mint-green pads and FOUR straight white ropes. The whole wall BEHIND the ring is ONE GIANT "
       "VIDEO SCREEN, floor to ceiling, switched OFF: a single flat, empty, dark charcoal rectangle with a thin frame. ")
K['set_gym'] = j('set_gym.png', STYLE + "\nSetting: " + GYM + "\nImage: ONE WIDE ESTABLISHING VIEW of the EMPTY gym, NO people at all, camera at standing eye height just inside the entrance, looking straight down the room at the ring. LAYOUT (exactly this): "
   "on the LEFT in the foreground, a long plain WHITE RECEPTION COUNTER, chest high, with a small blank white ticket machine on it. On the RIGHT in the foreground, a low mint-green SOFA against the wall. In the CENTRE at the far end, the ring with the "
   "giant dark screen behind it. Between them, an open floor crowded with RING LIGHTS on thin black tripods, about fifteen of them, glowing white, standing singly and in rows down both sides, each with a phone clamp in the middle. Two white punching bags "
   "hang unused at the right. No swimming pool, no posters, no banners. " + NOTEXT)
K['set_ring'] = j('set_ring.png', STYLE + "\nThe attached image is the gym. Same room, same ring, same materials and light.\nImage: ONE VIEW of the EMPTY RING, NO people at all, camera ON the canvas, low, knee height, looking straight across the ring at the giant "
   "screen wall. LAYOUT (exactly this): a broad flat plain WHITE CANVAS floor fills the lower half of the picture, completely empty and unmarked. At the far edge of the canvas the four straight white ropes run level across the picture between two corner posts with "
   "mint-green pads, one near each side. Behind the ropes the GIANT SCREEN fills nearly the whole width, switched OFF: one flat, empty, dark charcoal rectangle. At the far LEFT and far RIGHT beside the screen, a few glowing ring lights on black tripods, softly "
   "out of focus. Bright cool light from above. " + NOTEXT, ['set_gym.png'])
K['set_corridor'] = j('set_corridor.png', STYLE + "\nSetting: the shabby CORRIDOR outside a cheap apartment in an old city tower block, close to midnight.\nImage: ONE WIDE ESTABLISHING VIEW of the EMPTY corridor, NO people at all, camera at standing eye height. LAYOUT (exactly this): "
   "bare GREY CONCRETE walls and floor. In the CENTRE-LEFT of the picture, set in the wall that faces us, ONE plain GREY-painted steel apartment DOOR, shut, seen nearly straight on, with a lever HANDLE on its RIGHT side and a bright brand-new shiny steel LOCK just above the handle. "
   "Lined up on the floor against the wall to the right of the door: one dark-blue hard SUITCASE, one plain black BACKPACK and one black metal FOLDING CHAIR, unfolded (copy the chair in the attached image). At the far RIGHT the corridor ends in a concrete STAIRCASE with a plain steel "
   "handrail, the steps clearly going UP to the right into darkness. ONE bare light BULB hangs from the ceiling on a wire and is the only light: a warm yellowish pool round the door, deep shadow elsewhere. The door is blank: no number, no notice, nothing on the handle. No windows, no other lamps. "
   + NOTEXT, ['chair_ep04.png'])
if __name__ == '__main__':
    keys = sys.argv[1].split(',')
    json.dump([K[k] for k in keys], open(REF + 'scripts/jobs_' + keys[0] + '.json', 'w'), indent=1, ensure_ascii=False)
    print('jobs_' + keys[0] + '.json', len(keys))
