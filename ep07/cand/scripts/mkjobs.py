import json, os, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'; REF = H + '../ref/'
STYLE = open(REF + 'prompts/luye_fight.prompt.txt').read().split('\n')[0]
NOTEXT = ' Absolutely no text, no letters, no numbers, no logos, no watermark, no sound-effect lettering, no arrows or labels.'
WHO = ('\nThe attached image is a reference board. TOP LEFT, two drawings: LOGAN, blond, 178 cm, black short-sleeve rashguard with thin gold shoulder seams, navy shorts, barefoot, small black open-finger MMA gloves. '
       'TOP RIGHT, three drawings: LU YE, spiky silver-white hair, 168 cm, half a head SHORTER than Logan and leaner, bare chest, white shorts with mint trim, barefoot, small white open-finger MMA gloves. BOTTOM: the place, a bright white boxing ring '
       'canvas with a giant dark blank screen behind it. Both are ORIGINAL fictional characters. Draw ONE new full picture, not a board: same faces, same hair, same kit. Logan has NO GLASSES, a red nose, sweat, no blood.\n')
BG = (' Background: flat white canvas; behind them only the dark blank screen and a few soft out-of-focus glowing ring lights; NO ropes, NO corner posts, no other people.')
FOUR = ' Exactly two people: two heads, FOUR arms, FOUR legs, four bare feet, two black gloves, two white gloves, every limb attached to the right body.'
P = {}
P['bodylock_1'] = ('Image: a wrestling clinch, a textbook STANDING BODY LOCK with double underhooks, seen exactly from the SIDE at waist height, both whole bodies in frame, both men STANDING on their feet.\n'
 'LOGAN is on the LEFT of the picture, facing RIGHT. LU YE is on the RIGHT, facing LEFT, chest to chest with him, no gap between them.\n'
 'LOGAN\'S LEGS: knees deeply bent in a low squat-like wrestling stance, hips LOWER than Lu Ye\'s hips and pushed in tight under them, feet wide, flat, one on each OUTSIDE of Lu Ye\'s feet. He is sunk so low that the top of his head is only at the level of Lu Ye\'s mouth.\n'
 'LOGAN\'S ARMS: BOTH pass UNDER Lu Ye\'s armpits and round Lu Ye\'s waist. The near arm (his right) is seen crossing Lu Ye\'s bare side just above the white shorts, to the small of Lu Ye\'s back at the right, where the two black gloves meet, one palm gripping the other, fingers NOT interlaced.\n'
 'LOGAN\'S HEAD: turned to the camera, his ear and cheek pressed flat on Lu Ye\'s upper chest, directly UNDER Lu Ye\'s chin. Eyes squinting, jaw set.\n'
 'LU YE: upright, tipped slightly back, off balance, eyes wide. BOTH his arms are OUTSIDE and ABOVE Logan\'s arms: his elbows are up and his forearms rest on top of Logan\'s shoulders, white gloves hanging behind Logan\'s back. His feet are close together between Logan\'s feet.')
P['single_1'] = ('Image: wrestling, a textbook STANDING SINGLE-LEG TAKEDOWN with the head on the INSIDE, seen exactly from the SIDE at waist height, both whole bodies in frame.\n'
 'LOGAN is on the LEFT, facing RIGHT, STANDING TALL with a straight back, knees slightly bent, both bare feet flat on the canvas. LU YE is on the RIGHT, facing LEFT toward him.\n'
 'LU YE stands on ONE leg only: his LEFT leg, the one nearest the camera, straight, foot flat. His RIGHT leg, the far one, is lifted off the ground: its thigh is horizontal and points LEFT into Logan\'s chest, its knee bent over Logan\'s arms, and the shin and foot hang down in the air BETWEEN LOGAN\'S KNEES. His upper body is upright, tipping back, BOTH arms flung out sideways for balance, holding nothing. Alarmed face.\n'
 'LOGAN\'S ARMS: BOTH wrapped round that one lifted RIGHT thigh, just above the knee, hugging it tight against his own chest, black gloves locked together palm to palm. He holds only that leg.\n'
 'LOGAN\'S HEAD: on the INSIDE, in front of Lu Ye\'s body: his forehead and temple press against the middle of Lu Ye\'s bare chest, at the breastbone. His head is NOT out past Lu Ye\'s hip and NOT under an armpit.')
P['single_2'] = ('Image: wrestling, a textbook STANDING SINGLE-LEG TAKEDOWN with the head on the INSIDE, seen exactly from the SIDE at waist height, both whole bodies in frame.\n'
 'LU YE is on the LEFT, facing RIGHT. LOGAN is on the RIGHT, facing LEFT toward him, STANDING TALL with a straight back, knees slightly bent, both bare feet flat on the canvas.\n'
 'LU YE stands on ONE leg only: his LEFT leg, the far one, straight, foot flat. His RIGHT leg, the one NEAREST THE CAMERA, is lifted off the ground: its thigh is horizontal and points RIGHT into Logan\'s chest, its knee bent over Logan\'s arms, and the shin and bare foot hang down in the air BETWEEN LOGAN\'S KNEES. His upper body is upright, tipping back, BOTH arms flung out sideways for balance, holding nothing. Alarmed face.\n'
 'LOGAN\'S ARMS: BOTH wrapped round that one lifted thigh, just above the knee, hugging it tight against his own chest, black gloves locked together palm to palm. He holds only that leg.\n'
 'LOGAN\'S HEAD: on the INSIDE, on the far side of the lifted thigh: his forehead and temple press against the middle of Lu Ye\'s bare chest, at the breastbone. His head is NOT out past Lu Ye\'s hip and NOT under an armpit.')
P['kob_1'] = ('Image: Brazilian jiu-jitsu, a textbook KNEE ON BELLY, seen from the side at MAT LEVEL, both whole bodies in frame.\n'
 'LU YE lies FLAT ON HIS BACK along the bottom of the picture, straight from left to right: his HEAD at the RIGHT, his legs stretched to the LEFT, knees a little bent, feet at the far left. Face up, shocked. His arms lie bent at his sides, elbows on the canvas, holding nothing.\n'
 'LOGAN is BEHIND him, on the far side of his body, FACING THE CAMERA across him, chest tall, back straight, looking up and out with a huge glowing happy smile.\n'
 'LOGAN\'S RIGHT LEG (on the viewer\'s LEFT): folded; the SHIN lies ACROSS LU YE\'S BELLY from hip to hip, above the white shorts, carrying his weight; the knee comes over toward the camera, the foot is behind, toes off the canvas. That knee does NOT touch the canvas.\n'
 'LOGAN\'S LEFT LEG (on the viewer\'s RIGHT): stepped out WIDE to the right, up toward Lu Ye\'s head but not touching it, knee bent, bare foot FLAT on the canvas on the far side of Lu Ye\'s shoulder.\n'
 'LOGAN\'S ARMS: both reach down, both black gloves rest flat on Lu Ye\'s bare chest.')
P['standup_1'] = ('Image: ONE person only, LOGAN. The first position of the jiu-jitsu TECHNICAL STAND-UP, seen three-quarters from the FRONT at low height, whole body in frame.\n'
 'He SITS on the canvas on HIS RIGHT buttock and hip, chest turned to the camera, looking up past the camera to the RIGHT of the picture at a standing opponent who is out of frame.\n'
 'HIS RIGHT ARM (on the viewer\'s LEFT): locked STRAIGHT, the black-gloved RIGHT HAND planted flat on the canvas BEHIND his hip, fingers pointing away from him, holding him up.\n'
 'HIS LEFT LEG (on the viewer\'s RIGHT): bent, the KNEE UP high, the LEFT bare foot planted FLAT on the canvas close to him.\n'
 'HIS LEFT ARM (on the viewer\'s RIGHT): bent, the forearm raised upright across in front of his face as a guard, elbow above his left knee, gloved fist by his forehead; his eyes show over the forearm.\n'
 'HIS RIGHT LEG (on the viewer\'s LEFT): lies along the canvas, almost straight, stretched forward toward the camera and the left, heel on the canvas.\n'
 'So the planted hand and the planted foot are on OPPOSITE sides: right hand, left foot. Sweating, teeth set with pain. Exactly one person, two arms, two legs, five fingers on each hand, two bare feet.')
def job(name, key):
    p = H + f'prompts/{name}.txt'; one = key.startswith('standup')
    open(p, 'w').write(STYLE + WHO + P[key] + BG + ('' if one else FOUR) + NOTEXT)
    return dict(out=H + name + '.png', prompt='@' + p, size='1536x1024', quality='medium', refs=[H + 'refs/refs_fighters.png'], fidelity='high')
if __name__ == '__main__':
    J = [job(*a.split('=')) for a in sys.argv[2:]]
    json.dump(J, open(H + 'scripts/' + sys.argv[1], 'w'), indent=1); print(len(J))
