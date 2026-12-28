# Ep02 scene 2 ("Ten gyms, one day + the noodle shop again") key drawings + mouth edits.
# usage: mkjobs.py <batch | key,key | patchkey,patchkey> [quality]   -> jobs_<name>.json
import sys, json
E1 = '/Users/loganbishop/Documents/Personal/lantern-series/ep01/'
E2 = '/Users/loganbishop/Documents/Personal/lantern-series/ep02/'
S = E2 + 'scene2/'
G0 = E1 + 'gen/'; G1 = E1 + 'scene1/gen/'; N1 = E1 + 'scene2/gen/'; G3 = E1 + 'scene3/gen/'; G4 = E1 + 'scene4/gen/'; G = S + 'gen/'; P = S + 'prompts/'
ns = {}
exec(open(E1 + 'scripts/mkjobs.py').read().split('\nb = sys.argv[1]')[0], ns)
STYLE, NOTEXT, LOGAN, SIYU, DEVICE = (ns[k] for k in ('STYLE', 'NOTEXT', 'LOGAN', 'SIYU', 'DEVICE'))
EYE = (" FIGHT DAMAGE (must be clearly visible): a BLACK EYE on his LEFT eye (the eye on the VIEWER'S RIGHT when he faces the camera): a dark purple-blue "
       "bruise ring around that eye socket, visible around and under the left lens; a small adhesive bandage strip on his LEFT cheekbone just below the "
       "bruise (viewer's right). His RIGHT eye and RIGHT cheek (viewer's left) are completely normal: no bruise, no bandage.")
FIT = (" EPISODE 2 OUTFIT (identical in every image): a plain BLACK pullover HOODIE (hood down, no logo, no print, no zip, black drawstrings), plain BLACK "
       "SWEATPANTS whose cuffs are TUCKED INTO his light-grey crew socks like a wrestler; plain WHITE running shoes with NO stripes and NO logos; a plain "
       "mid-GREY baseball CAP worn forward (curved brim, no logo, no writing), his short dark-blond hair showing at the sides. His thin dark rectangular "
       "GLASSES are ON under the cap brim. No bag, no headphones, no jewellery.")
L2 = LOGAN + EYE + FIT
LSHEET = E2 + 'ref/logan_ep02_outfit.png'
LREF = (" The FIRST attached image is a character sheet showing Logan's exact Episode 2 look (face, grey cap, glasses, black eye, bandage, black hoodie, "
        "black sweatpants tucked into grey socks, plain white shoes): keep all of it identical. Both of his eyes are clearly visible under the cap brim.")
OWNER = ("Character \"the noodle-shop owner\": a fictional Chinese man about 50, big and broad with a round belly and thick strong forearms, a round "
         "face with ruddy cheeks, a thick black moustache, a short black buzz cut going grey at the temples, small bright eyes and bushy "
         "eyebrows. Outfit: a faded white sleeveless undershirt under a dark-navy canvas work apron, a white towel draped around his neck, bare arms.")
OREF = " Use the attached image of the owner as the exact reference for him (same man, same face, moustache, outfit) and for the shop."
NIGHT = ("Setting: NIGHT on a sidewalk in a gleaming high-tech Chinese city, the SAME tiny family noodle shop as in the attached shop reference image: an "
         "open front with a warm yellow-lit kitchen counter and a big steaming soup pot, a glowing red sign board that is completely blank (no "
         "characters), round red paper lanterns. Out front on the wet pavement: small square folding tables with scuffed dark-wood tops and blue plastic "
         "stools. Behind and above: enormous glass skyscrapers with cool blue and magenta neon light strips (no lettering), a parked e-scooter. Warm "
         "tungsten light from the shop against the cool neon night. Match the reference's set, palette and lighting exactly.")
SREF = (" Use the attached image of Siyu at this same noodle-shop table as the exact reference for her face, hair, camel coat over the cream cardigan, and "
        "for the shop background behind her.")
GROUND = ("Everything is grounded: stool legs on the pavement, bowls flat on the table, hands wrapping what they hold, nothing floating. Correct anatomy, "
          "five fingers on every hand, exactly two arms per person.")
BOWL = "a big white ceramic bowl of beef noodle soup (wide noodles, sliced beef, green scallions, a slick of red chili oil)"
FORK = "a plain stainless-steel dinner FORK"
PHONE_PROP = ("Her smartphone stands on the table near its centre, on her LEFT side (viewer's right), LEANING upright against a small dark glass VINEGAR "
              "BOTTLE, its camera lenses facing us.")
PHONE_HAND = "She holds her smartphone in her LEFT hand (viewer's right side of the frame); there is NO phone standing on the table any more."
GYM = ("Setting: inside a modern Chinese MMA gym (one branch of a chain): polished concrete and dark wood, rows of black hanging heavy bags on chains, "
       "red and black floor mats, a rack of gloves, bright daylight from tall windows. Wall posters and signs are BLANK coloured panels with no writing.")
SIYU_GYM = " At work today she wears the cream chunky knit cardigan over the white t-shirt and light-blue jeans (no coat)."
W1 = N1 + 'n_wide_empty.png'; OW = N1 + 'n_owner.png'; SN = N1 + 'n_siyu.png'; LT = N1 + 'n_tired.png'; SR1 = G1 + 'siyu_ring.png'
LSET = (" The SECOND attached image shows this exact noodle-shop table, background and camera angle from an earlier night: copy the SET only and IGNORE "
        "the clothes he wears in it (tonight he wears the black hoodie and grey cap from the character sheet).")
LSAME = (" The THIRD attached image shows Logan at this same table a moment earlier tonight (same cap, hoodie, black eye, bowl, fork, background): keep "
         "everything identical, but draw the NEW pose and expression described below.")

def j(out, prompt, refs=(), size='1536x1024', q='medium', fid='high'):
    open(P + out.replace('.png', '.txt'), 'w').write(prompt)
    d = {'out': G + out, 'prompt': '@' + P + out.replace('.png', '.txt'), 'size': size, 'quality': q}
    if refs: d['refs'] = list(refs); d['fidelity'] = fid
    return d
K = {}
# ------------------------------------------------------------------ montage (line 1)
K['m_first'] = j('m_first.png', STYLE + "\n" + L2 + LREF + "\nProp: " + DEVICE + " The SECOND attached image is the product reference for the device.\n" + GYM + "\n"
   "Image: a medium shot, morning: Logan, FRESH and energetic, stands at a bare section of dark-wood gym wall and is MOUNTING the small gold Lantern device "
   "onto a little black wall bracket at head height: both hands hold the device, pressing it onto the bracket. He is turned three-quarters toward the "
   "camera, looking at the device with a bright, confident closed-mouth smile. He stands on the LEFT half of the frame; the RIGHT third of the frame is "
   "calm wall and heavy bags in soft focus. Logan has exactly two arms. " + GROUND + " " + NOTEXT, [LSHEET, G0 + 'prop_lantern.png'])
K['m_fifth'] = j('m_fifth.png', STYLE + "\n" + L2 + LREF + "\n" + SIYU + SIYU_GYM + " The SECOND attached image is the reference for Siyu's face and hair.\n" + GYM + " Afternoon light.\n"
   "Image: a medium-wide shot. In the centre, three ordinary gym members in plain training clothes (two men, one woman, generic faces) stand on the mats "
   "and STARE, amazed, each at a life-size glowing GOLD WIREFRAME hologram of a human figure in a fighting stance that stands facing them like a mirror "
   "image (three gold wireframe figures made of thin glowing lines, see-through, clearly holograms). On the RIGHT, Siyu films them with her smartphone "
   "held up in both hands, calm and pleased. On the LEFT edge, Logan stands with a huge tired YAWN, eyes squeezed shut, one hand covering his open "
   "mouth, shoulders sagging. The top-left corner of the frame is calm wall. Everyone has exactly two arms. " + GROUND + " " + NOTEXT, [LSHEET, SR1])
K['m_tenth'] = j('m_tenth.png', STYLE + "\n" + L2 + LREF + "\n" + SIYU + SIYU_GYM + " The SECOND attached image is the reference for Siyu's face and hair.\n" + GYM + " EVENING: the windows are dark blue, warm ceiling lamps on.\n"
   "Image: a medium shot. On the LEFT, Logan has fallen ASLEEP STANDING UP: he leans his whole body against a big black hanging heavy bag, hugging it "
   "with both arms, his cheek squashed against it, eyes closed, mouth slightly open, cap pushed crooked, knees sagging. On the RIGHT, in the foreground, "
   "Siyu takes a selfie-style video: she holds her smartphone up in her LEFT hand at arm's length (we see the back of the phone) and gives a cheerful "
   "THUMBS-UP to it with her RIGHT hand, a small satisfied closed-mouth smile, Logan asleep visible behind her shoulder. The top-centre of the frame is "
   "calm. Each person has exactly two arms. " + GROUND + " " + NOTEXT, [LSHEET, SR1])
# ------------------------------------------------------------------ noodle shop
K['arrive'] = j('arrive.png', STYLE + "\n" + L2 + LREF + "\n" + SIYU + "\n" + NIGHT + " The SECOND attached image is the shop reference: the same wide camera angle, the same "
   "table, the same seats (Logan on the LEFT stool, Siyu on the RIGHT stool).\n"
   "Image: a WIDE establishing shot of the noodle shop at night from across the sidewalk, slightly elevated. At the folding table in the "
   "foreground-centre, Logan is just DROPPING heavily onto the tiny blue plastic stool on the LEFT side of the table, exhausted: knees bent, backside "
   "landing on the stool, shoulders slumped, arms hanging, head tipped back a little with eyes half shut. He wears the grey cap and black hoodie. On "
   "the RIGHT side of the table sits Siyu, upright and composed in her camel coat, leaning forward to PROP her smartphone upright against a small dark "
   "glass vinegar bottle standing in the middle of the table (her right hand on the phone). The table top has NO bowls and no food yet: only the "
   "vinegar bottle, the phone, a small steel tin of paper napkins and a little jar of chili oil. The figures are medium-small in frame; the city towers "
   "and neon fill the top half; the top-left sky area above the shop is calm. " + GROUND + " " + NOTEXT, [LSHEET, W1], fid='high')
K['o_fork'] = j('o_fork.png', STYLE + "\n" + OWNER + OREF + "\n" + NIGHT.replace('the attached shop reference image', 'the attached image') + "\n"
   "Image: a medium shot from the customer's seat at the folding table. The owner stands at the far side of the table, leaning forward over it. Two "
   + BOWL.replace('a big white ceramic bowl', 'big white ceramic bowls') + " already sit flat on the table, steaming, with NO chopsticks anywhere. His "
   "RIGHT hand (on the viewer's left) is SETTING DOWN " + FORK + " flat on the table beside the nearer bowl, his fingers still on its handle. His left "
   "hand rests on the table edge. He does not smile: a completely FLAT, deadpan face, mouth closed under the moustache, eyebrows level, his eyes locked "
   "straight on the camera in unbroken, knowing eye contact. Steam curls up. " + GROUND + " " + NOTEXT, [OW])
K['o_flat'] = j('o_flat.png', STYLE + "\n" + OWNER + OREF + "\n" + NIGHT.replace('the attached shop reference image', 'the attached image') + "\n"
   "Image: a medium close-up (chest up) of the owner standing beside the folding table, already half TURNED AWAY toward the shop on the left, looking "
   "back over his shoulder at the camera with a completely FLAT, deadpan face: eyelids half lowered, eyebrows level, mouth CLOSED in a straight line "
   "under the moustache. Both hands are empty; one hand holds the end of the white towel on his neck. His face is on the LEFT-centre of the frame; the "
   "RIGHT half of the frame is calm dark night background (soft neon towers). His mouth is fully visible. " + GROUND + " " + NOTEXT, [OW])
K['l_trophy'] = j('l_trophy.png', STYLE + "\n" + L2 + LREF + LSET + "\n" + NIGHT.replace('the attached shop reference image', 'the second attached image') + "\n"
   "Image: a medium close-up (chest up) of Logan sitting at the folding table, facing the camera. He is deeply TOUCHED: eyes shining and a little teary "
   "behind his glasses, eyebrows raised and tilted, a grateful closed-mouth smile. His RIGHT hand (on the viewer's left) holds " + FORK + " straight UP "
   "beside his head like a little trophy, fingers wrapped round its handle, tines up. His left forearm rests on the table. In front of him on the table "
   "sits " + BOWL + ", steaming, with NO chopsticks. He wears the grey cap and black hoodie. The fork and hand do not cover his face. Logan has exactly "
   "two arms. " + GROUND + " " + NOTEXT, [LSHEET, LT])
K['s_clink'] = j('s_clink.png', STYLE + "\n" + SIYU + SREF + "\n" + NIGHT.replace('the attached shop reference image', 'the attached image') + "\n"
   "Image: a medium close-up (chest up) of Siyu sitting at the folding table at night, camera across the table from her. A small proud smile, mouth "
   "CLOSED, eyes bright. With her RIGHT hand (viewer's left) she reaches forward over the table holding a white Chinese ceramic SOUP SPOON and CLINKS "
   "it, like a toast, against " + FORK + " that is held up from the bottom-left corner of the frame by a man's hand in a plain BLACK hoodie sleeve "
   "(only his hand and black cuff are in the frame): the spoon and the fork touch in the lower-left of the frame. " + PHONE_PROP + " In front of her "
   "sits " + BOWL + ", steaming. Her mouth is fully visible. Siyu has exactly two arms. " + GROUND + " " + NOTEXT, [SN])
K['s_talk'] = j('s_talk.png', STYLE + "\n" + SIYU + SREF + "\n" + NIGHT.replace('the attached shop reference image', 'the attached image') + "\n"
   "Image: a medium close-up (chest up) of Siyu sitting at the folding table at night, camera across the table from her, placed on the LEFT-centre of "
   "the frame. She is pleased and businesslike, explaining good news: a small satisfied smile with her mouth CLOSED, eyebrows relaxed. Her RIGHT hand "
   "(viewer's left) is raised beside her shoulder holding up TWO fingers (index and middle, a 'two'), her left hand rests on the table beside her bowl, "
   "where a white ceramic soup spoon rests in the soup. " + PHONE_PROP + " In front of her sits " + BOWL + ". The upper RIGHT of the frame is calm "
   "night background. Her mouth is fully visible. Siyu has exactly two arms. " + GROUND + " " + NOTEXT, [SN])
K['s_eat'] = j('s_eat.png', STYLE + "\n" + SIYU + SREF + "\n" + NIGHT.replace('the attached shop reference image', 'the attached image') + "\n"
   "Image: a medium close-up (chest up) of Siyu sitting at the folding table at night, camera across the table from her. She is busy EATING and does NOT "
   "look up: her head is tilted down toward her bowl, eyes lowered on the food, a calm deadpan face, mouth CLOSED. Her RIGHT hand (viewer's left) holds "
   "wooden chopsticks lifting a few noodles a little way out of the bowl; her left hand steadies the bowl's rim. " + PHONE_PROP + " Although her head is "
   "tilted down, her whole mouth is clearly visible and is not covered by the hand, chopsticks or noodles. Siyu has exactly two arms. " + GROUND + " " + NOTEXT, [SN])
K['s_choke'] = j('s_choke.png', STYLE + "\n" + SIYU + SREF + "\n" + NIGHT.replace('the attached shop reference image', 'the attached image') + "\n"
   "Image: a comedic medium close-up of Siyu at the folding table at night, camera across the table from her: she has just CHOKED on a noodle in total "
   "shock. Her eyes are huge and round, eyebrows shot up, cheeks puffed, one single noodle hanging from her pursed lips, her LEFT fist thumping her own "
   "chest. Her RIGHT hand (viewer's left) still holds wooden chopsticks, frozen in mid-air above her bowl. " + PHONE_PROP + " Siyu has exactly two "
   "arms. " + GROUND + " " + NOTEXT, [SN])
K['s_grab'] = j('s_grab.png', STYLE + "\n" + SIYU + SREF + "\n" + NIGHT.replace('the attached shop reference image', 'the attached image') + "\n"
   "Image: a medium close-up (chest up) of Siyu at the folding table at night, camera across the table from her. She has half risen from her stool and "
   "LEANS far forward over the table toward the camera, INCREDULOUS and urgent: eyes wide, eyebrows high, mouth CLOSED in a tight disbelieving line. "
   + PHONE_HAND + " She has just snatched it up and grips it at chest height, its back to us. Her RIGHT hand (viewer's left) is planted flat on the "
   "table top. Her bowl of noodles sits in front of her with chopsticks resting across the rim. Her mouth is fully visible. Siyu has exactly two arms. "
   + GROUND + " " + NOTEXT, [SN])
K['s_point'] = j('s_point.png', STYLE + "\n" + SIYU + SREF + "\n" + NIGHT.replace('the attached shop reference image', 'the attached image') + "\n"
   "Image: a dynamic medium close-up of Siyu at the folding table at night, seen from the seat across from her: she leans over the table and POINTS her "
   "RIGHT index finger straight at the camera (the fingertip large in the foreground on the viewer's left-centre, slightly foreshortened), giving a "
   "strict order like a teacher: stern eyes, eyebrows lowered, mouth CLOSED firmly. " + PHONE_HAND + " She holds it lowered at chest height. Her face "
   "is on the right-centre of the frame, not covered by the pointing hand; her mouth is fully visible. Siyu has exactly two arms. " + GROUND + " " + NOTEXT, [SN])
K['s_film'] = j('s_film.png', STYLE + "\n" + SIYU + SREF + "\n" + NIGHT.replace('the attached shop reference image', 'the attached image') + "\n"
   "Image: a medium close-up (chest up) of Siyu sitting back down at the folding table at night, camera across the table from her. Completely calm and "
   "DEADPAN, eyelids half lowered, mouth CLOSED in a small flat line. " + PHONE_HAND + " She holds it up at shoulder height, casually FILMING something "
   "low in front of her (we see the back of the phone with its lenses), while her RIGHT hand (viewer's left) holds wooden chopsticks resting in her "
   "bowl of noodles. She glances sideways toward the upper LEFT of the frame (at someone standing off-frame). Her mouth is fully visible. Siyu has "
   "exactly two arms. " + GROUND + " " + NOTEXT, [SN])
LK = G + 'l_trophy.png'
def LJ(name, body, extra=()):
    K[name] = j(name + '.png', STYLE + "\n" + L2 + LREF + LSET + LSAME + "\n" + NIGHT.replace('the attached shop reference image', 'the second attached image') + "\n" + body
                + " He wears the grey cap and black hoodie. Logan has exactly two arms. " + GROUND + " " + NOTEXT, [LSHEET, LT, LK] + list(extra))
LJ('l_slump', "Image: a medium shot of Logan sitting at the folding table, facing the camera, utterly WORN OUT and sore: shoulders slumped, head hanging a "
   "little to one side, eyes half shut behind his glasses, mouth CLOSED in a miserable flat line. His RIGHT hand (viewer's left) holds " + FORK + " with "
   "a thick twirl of noodles wound round it, lifted halfway between the bowl and his mouth; his LEFT elbow is on the table with his left cheek NOT "
   "touched (the left hand hangs limp off the table edge). In front of him sits " + BOWL + ", steaming, no chopsticks. His mouth is fully visible.")
LJ('l_rich', "Image: a medium close-up (chest up) of Logan at the folding table, facing the camera, totally DEADPAN with his MOUTH FULL: both cheeks "
   "bulging round with noodles like a hamster, lips closed, one short noodle end sticking out of the corner of his mouth, eyes flat and half-lidded "
   "looking straight at the camera. His RIGHT hand (viewer's left) holds " + FORK + " upright beside the bowl, a few noodles hanging from it. His left "
   "forearm rests on the table. In front of him sits " + BOWL + ". His mouth is fully visible.")
LJ('l_rect', "Image: a medium close-up (chest up) of Logan at the folding table, facing the camera, SEARCHING for a word he does not know: eyes rolled up "
   "to the upper left, eyebrows knotted, mouth CLOSED and pulled to one side, thinking hard. IMPORTANT, which hand: the fork is in his RIGHT hand, the "
   "hand on the VIEWER'S LEFT side of the frame (the same hand that holds the fork in the third attached image). That hand holds " + FORK + " raised "
   "at head height on the LEFT side of the frame, held like a pencil, tines pointing up, as if drawing a shape in the air with it. His other hand, his "
   "LEFT hand on the VIEWER'S RIGHT side of the frame, is EMPTY and rests flat on the table: it holds nothing. There is exactly ONE fork in the image. "
   "In front of him sits " + BOWL + ". The fork does not cover his face; his mouth is fully visible.")
LJ('l_yes', "Image: a medium close-up (chest up) of Logan at the folding table, facing the camera, suddenly bright and relieved, 'YES, that word!': eyes "
   "wide and happy, eyebrows up, a big closed-mouth smile, leaning forward. His RIGHT hand (viewer's left) POINTS " + FORK + " forward toward the camera "
   "like a pointing finger (fork low in the frame at chest height, slightly foreshortened). His left hand is flat on the table. In front of him sits "
   + BOWL + ". The fork does not cover his face; his mouth is fully visible.")
LJ('l_small', "Image: a medium shot of Logan at the folding table, facing the camera, looking SMALL and sheepish: shoulders hunched up to his ears, chin "
   "tucked down, the cap brim pulled low, eyes peeking up guiltily from under the brim, mouth CLOSED in a tiny worried line. Both hands are lowered on "
   "the table in front of the bowl, his RIGHT hand (viewer's left) still loosely holding " + FORK + " lying against the table. He is drawn a little "
   "smaller in the frame with empty dark space around him, especially at the upper LEFT. In front of him sits " + BOWL + ". His mouth is fully visible.")
LJ('l_nod', "Image: a medium close-up (chest up) of Logan at the folding table, facing the camera, FALLING ASLEEP sitting up: his eyelids are almost "
   "closed, eyebrows slack, head tipping forward and to one side over the bowl, mouth CLOSED and slack, the cap sliding forward. His RIGHT hand "
   "(viewer's left) droops on the table, " + FORK + " slipping from his loose fingers but still in his hand. His left arm hangs limp. In front of him, "
   "directly below his chin, sits " + BOWL + ", steaming. His mouth is fully visible.")
LJ('l_plant', "Image: a comedic medium shot from the front: Logan has fallen asleep FACE-DOWN in his bowl of beef noodles on the folding table. The front "
   "of his face is in the noodles; we see the TOP of his GREY baseball CAP (still on his head, its brim dipped into the soup), the back of his neck and "
   "his black hoodie shoulders. A few noodles are draped over the cap. Both arms lie limp on the table either side of the bowl; his RIGHT hand "
   "(viewer's left) still loosely holds " + FORK + " lying flat on the table. The bowl sits flat on the table. Steam rises. Peaceful, ridiculous. His "
   "face is hidden.", [N1 + 'n_faceplant.png'])
K['l_plant']['prompt_note'] = 'fourth ref = ep01 faceplant composition'
K['s_yell'] = j('s_yell.png', STYLE + "\n" + SIYU + "\n" + NIGHT.replace('the attached shop reference image', 'the first attached image') + " The FIRST attached image is the reference for "
   "Siyu (face, hair, camel coat) and the shop. The SECOND attached image shows Logan asleep face-down in his bowl tonight (grey cap, black hoodie, fork "
   "in his right hand): keep him identical.\n"
   "Image: a medium two-shot across the folding table. In the foreground on the LEFT, seen from the side, Logan is slumped asleep FACE-DOWN in his bowl "
   "of noodles: the top of his grey baseball cap, black hoodie shoulders and limp arms on the table, his face hidden in the bowl, a noodle on the cap. "
   "On the RIGHT, Siyu has jumped to her feet on the far side of the table and stands over him, EXASPERATED: eyebrows up in disbelief, eyes wide, mouth "
   "CLOSED in a tight line, her RIGHT arm thrust out with an open palm gesturing down at him ('look at this!'). " + PHONE_HAND + " It hangs at her "
   "side. The upper-LEFT area of the frame above Logan is calm dark night background. Her mouth is fully visible. Each person has exactly two arms. "
   + GROUND + " " + NOTEXT, [SN, G + 'l_plant.png'])
K['o_towel'] = j('o_towel.png', STYLE + "\n" + OWNER + "\n" + L2 + "\n" + NIGHT.replace('the attached shop reference image', 'the first attached image') + " The FIRST attached image is the reference for "
   "the owner (same man, same outfit) and the shop. The SECOND attached image shows Logan asleep face-down at this table tonight (grey cap, black "
   "hoodie): same Logan, same table. The THIRD attached image is Logan's character sheet (dark-BLOND hair, grey cap, black hoodie).\n"
   "Image: a gentle medium shot at the folding table. The owner bends over the table from behind it and, with both big hands, tenderly SLIDES a small "
   "folded WHITE TOWEL under Logan's head. Logan is fast asleep, slumped forward over the table with his head resting sideways on the folded towel "
   "beside his bowl; his face is turned AWAY from the camera, toward the shop, so his face is NOT visible at all: we see only the BACK of his head: the "
   "mid-GREY baseball cap (still on, crooked, one noodle stuck on it) and his short dark-BLOND hair and neck below the cap, his black hoodie shoulders "
   "and hood, both arms limp on the table, " + FORK + " lying flat on the table by his right hand. One of the owner's hands holds the towel's edge, the "
   "other gently lifts Logan's head by the cap. The owner looks down at him with a flat, matter-of-fact face and a small nod, mouth closed. The bowl "
   "sits flat on the table beside Logan's head. Each person has exactly two arms. " + GROUND + " " + NOTEXT, [OW, G + 'l_plant.png', LSHEET])
# ------------------------------------------------------------------ v3 pass (Dec 27): script rows 5a and 21a
LJ('l_xia', "Image: a medium close-up (chest up) of Logan at the folding table, facing the camera, DELIGHTED after his first mouthful of noodles (he has "
   "already swallowed it: his cheeks are NOT bulging and there is NO noodle on his lips): he leans forward a little over the bowl, chin lifted, eyebrows "
   "up, eyes bright and happy, glancing off toward the upper LEFT of the frame as if calling out to someone who is walking away, with a big warm CLOSED-mouth "
   "smile. IMPORTANT, which hand: the fork is in his RIGHT hand, the hand on the VIEWER'S LEFT side of the frame (the same hand that holds the fork in the "
   "third attached image). That hand holds " + FORK + " raised at shoulder height on the LEFT side of the frame, tines up, with a thick twirl of noodles "
   "wound round the tines. His other hand, his LEFT hand on the VIEWER'S RIGHT side of the frame, is EMPTY and rests flat on the table beside the bowl. "
   "There is exactly ONE fork in the image and no chopsticks. In front of him sits " + BOWL + ", steaming. The fork and the noodles do not cover his face; "
   "his mouth is fully visible, with clear skin around it.")
K['p_live'] = j('p_live.png', STYLE + "\n" + L2 + "\n" + NIGHT.replace('the attached shop reference image', 'the first attached image') + "\n"
   "The FIRST attached image shows this exact table, the set, the lighting and Logan asleep on it a moment ago: copy the set, the table, the bowl, the "
   "towel and Logan from it. The SECOND attached image shows the smartphone and the small dark glass vinegar bottle that stand on this table: copy those "
   "two props.\n"
   "Image: a low INSERT close-up at table-top height, seen from the same side of the table as the camera in the first attached image. FOREGROUND, sharp, "
   "right of centre: a modern smartphone in a plain dark case standing upright in PORTRAIT orientation on the dark-wood table top, leaning back slightly "
   "against a small dark glass VINEGAR BOTTLE that stands directly behind it; the bottle's shoulders, neck and cap rise above the top edge of the phone. "
   "We see the FRONT of the phone: its SCREEN faces the camera and is a completely BLANK, flat, plain BLACK glass rectangle with thin even bezels: no "
   "icons, no picture, no text, no reflection, no glare, no notch (the screen content is added later). The whole phone with all four corners of its "
   "screen is inside the frame and nothing covers it; the phone is large, about half of the frame height, and almost upright (only a slight lean). "
   "BACKGROUND, on the LEFT half of the frame behind the phone, in slightly soft focus: Logan fast asleep at the far side of the same table, exactly as "
   "in the first attached image: FACE-DOWN with his cheek on a small folded white towel on the table, so we see the top and back of his plain mid-GREY "
   "baseball cap (still on, crooked, one noodle stuck on it), his short dark-BLOND hair below the cap, his black hoodie shoulders and hood, and both "
   "arms limp on the table; the big white noodle bowl stands on the table beside his head and " + FORK + " lies flat on the table near his right hand. "
   "His face is hidden. There are NO other people at the table: the owner has walked away, and nobody's hands are in the frame. Logan has exactly two "
   "arms. " + GROUND + " " + NOTEXT, [G + 'o_towel.png', G + 's_eat.png'])
for k in K: K[k].pop('prompt_note', None)
BATCH = {'a': ['m_first', 'm_fifth', 'm_tenth', 'arrive', 'o_fork', 'o_flat', 'l_trophy', 's_clink', 's_talk', 's_eat', 's_choke', 's_grab', 's_point', 's_film'],
         'b': ['l_slump', 'l_rich', 'l_rect', 'l_yes', 'l_small', 'l_nod', 'l_plant'],
         'c': ['s_yell', 'o_towel']}
EDIT = ("Edit ONLY the transparent masked area of the attached image. Everything outside the mask must stay pixel-identical. Same character, same line "
        "art, colours, lighting and skin tone. ")
SYM = (" IMPORTANT: the open mouth spans the FULL width of the original closed mouth line, from the left corner all the way to the right corner; both "
       "corners stay exactly where the closed mouth's corners are; the opening is symmetrical, not shifted to one side. The whole open mouth, including "
       "the full lower-lip outline, sits well inside the editable area with clear skin below it.")
MOUTH = {}
def patch_jobs(keys, q='medium'):
    out = []
    for k in keys:
        txt = STYLE + "\n" + EDIT + "Change only the mouth: " + MOUTH[k] + "." + SYM + " Same head position, same size. No text."
        open(P + k + '.txt', 'w').write(txt)
        out.append({'out': G + f'crops/{k}.png', 'prompt': '@' + P + k + '.txt', 'size': '1024x1024', 'quality': q,
                    'refs': [G + f'crops/{k}_base.png'], 'mask': G + f'crops/{k}_mask.png', 'fidelity': 'high'})
    return out
if __name__ == '__main__':
    b = sys.argv[1]; q = sys.argv[2] if len(sys.argv) > 2 else 'medium'
    if b in BATCH: jobs = [K[k] for k in BATCH[b]]; name = b
    elif all(k in K for k in b.split(',')):
        jobs = [dict(K[k], quality=q) for k in b.split(',')]; name = 'redo'
    else:
        exec(open(S + 'scripts/mouths.py').read()); jobs = patch_jobs(b.split(','), q); name = 'patches'
    if len(sys.argv) > 3: name = sys.argv[3]        # v3: explicit job-file name, so older job files are not overwritten
    json.dump(jobs, open(S + f'scripts/jobs_{name}.json', 'w'), indent=1, ensure_ascii=False)
    print(name, len(jobs))
