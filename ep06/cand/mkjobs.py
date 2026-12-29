import json, os
H = os.path.dirname(os.path.abspath(__file__)) + '/'; REF = H + '../ref/'
STYLE = open(REF + 'prompts/baishifu.prompt.txt').read().split('\n')[0]
NOTEXT = ' Absolutely no text, no letters, no numbers, no logos, no watermark, no sound-effect lettering.'
SPRAWL = '''
Two ORIGINAL fictional characters. MAN A is the blond young man of the FIRST image: short dirty-blond hair, NO GLASSES, squinting, tan-brown corduroy jacket with cream fleece collar worn open, black T-shirt, blue jeans, white sneakers, a round red lump in the centre of his forehead, a flat red slap print on HIS LEFT cheek (skin not broken). MAN B is the HEAVY man on the LEFT of the SECOND image: shaved head, black panda-ear headband, navy overalls, brown work boots. Do not draw the tall thin man. The THIRD image is the place: a stone stairway in misty cedar forest.
Image: a comic wrestling moment, a textbook freestyle wrestling SPRAWL that has just stopped a clumsy double-leg takedown. Low camera, exact SIDE VIEW, on FLAT grey stone paving at the foot of the stone steps; the first steps rise at the far RIGHT edge, giant cedars and mist behind. Both men are face down, stretched along the ground, heads pointing in OPPOSITE directions, overlapping only at the shoulders.
MAN B is UNDERNEATH: belly-down flat on the paving, his boots at the far LEFT, his head toward the RIGHT, cheek on the stone, both arms stretched out along the ground to the RIGHT with open empty hands. He grabbed for the legs and missed.
MAN A is ON TOP and points the other way: his head toward the LEFT, his feet at the far RIGHT. His CHEST lies heavily on the back of MAN B's shoulders. His HIPS are LOW, sunk almost to the ground, lower than his shoulders, back arched. BOTH LEGS are shot straight back behind him to the RIGHT, spread wide, knees off the ground, only the toes of the white sneakers on the stone, well beyond MAN B's hands. His LEFT arm, the one near the camera, is bent with the forearm across the back of MAN B's neck, pressing it down. His RIGHT arm goes down on the far side, palm flat on the stone. His head is up, looking LEFT, surprised, mouth closed.
Exactly two people, two heads, four arms, four legs, five fingers on each hand. Nobody grips or wraps a leg, a waist or a neck. NOT a push-up: the hips sag low. No blood. No other people, no animals. Both whole bodies fit inside the frame.'''
SWEEP = '''
The FIRST image shows an old man: his trousers are loose plain mid-grey with a black elastic knee brace, his shoes are plain WHITE canvas slip-ons. The SECOND image, LEFT figure, shows a heavy man: navy overalls and BROWN leather lace-up work boots. The THIRD image is the place: a stone temple terrace with a wooden noodle stall.
Image: an INSERT CLOSE-UP of FEET ONLY, camera almost on the ground, nothing visible above the knees. Grey stone paving, the wooden legs of a low stool at the LEFT, soft daylight, mist behind.
It shows a judo-style FOOT SWEEP at its exact instant. The heavy man strides in from the RIGHT, walking toward the LEFT. His leading leg in navy trousers reaches forward and its BROWN BOOT is just landing: only the HEEL touches the stone, the toes still point up, toward the LEFT. The old man sits on the stool at the LEFT; one leg in grey trousers reaches out low and nearly straight from the LEFT, and its WHITE CANVAS SHOE is hooked round BEHIND the brown boot: the SOLE and instep are cupped against the BACK of the boot's heel and ankle, on the RIGHT side of the boot, scooping it forward toward the LEFT, so the boot is about to slide out from under him. The old man's other white shoe is planted flat on the stone beside the stool leg.
Exactly TWO white canvas shoes and ONE brown boot in the picture. No hands, no faces, no other people, no animals.'''
def job(name, prompt, refs):
    p = H + f'prompts/{name}.txt'; open(p, 'w').write(STYLE + prompt + NOTEXT)
    return dict(out=H + name + '.png', prompt='@' + p, size='1536x1024', quality='medium', refs=[os.path.normpath(REF + r) for r in refs], fidelity='high')
J = [job(f'sprawl_{c}', SPRAWL, ['logan_ep06_noglasses.png', 'spies_ep05.png', 'set_steps.png']) for c in 'ABC']
J += [job(f'sweep_{c}', SWEEP, ['baishifu.png', 'spies_ep05.png', 'set_summit.png']) for c in 'AB']
json.dump(J, open(H + 'jobs.json', 'w'), indent=1)

# second try at the sweep: in A and B the boot pointed away from the old man
SWEEP2 = SWEEP.split('It shows a judo-style')[0] + '''It shows a judo-style FOOT SWEEP at its exact instant, seen exactly from the side.
THE BROWN BOOT is in the centre. Its ROUND TOE CAP points LEFT, TOWARD THE STOOL, because the heavy man is walking toward the old man. Its HEEL is on the RIGHT. Only the back edge of the heel touches the stone; the toe cap is tipped up in the air on the left. The navy trouser leg rises from the boot up and to the RIGHT, out of the frame.
THE SWEEPING LEG: the old man sits on the stool at the far LEFT. His grey-trousered leg stretches out low, almost straight and almost level with the ground, from the LEFT, passing IN FRONT of the brown boot (nearer the camera), and reaches PAST it. His WHITE CANVAS SHOE is on the RIGHT side of the boot, behind the boot's heel, turned inward so that the sole and instep are hooked around the BACK of the boot's heel, pulling it to the LEFT. Order from left to right: stool, planted white shoe, toe cap of the brown boot, heel of the brown boot, hooked white shoe.
The old man's other white shoe is planted flat on the stone beside the stool leg.
Exactly TWO white canvas shoes and ONE brown boot in the picture. No hands, no faces, no other people, no animals.'''
json.dump([job(f'sweep_{c}', SWEEP2, ['baishifu.png', 'spies_ep05.png', 'set_summit.png']) for c in 'CD'], open(H + 'jobs2.json', 'w'), indent=1)
