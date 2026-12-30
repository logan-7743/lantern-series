# second round: wording changed after looking at A and B (see README.md)
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from mkjobs import *
P['bodylock_2'] = (P['bodylock_1'].split("LOGAN'S LEGS:")[0].replace('no gap between them', 'NO gap anywhere: chest on chest, belly on belly, hip bone against thigh')
 + "LOGAN'S LEGS AND HIPS: his HIPS ARE DRIVEN FORWARD: the front of his navy shorts is pressed hard against the front of Lu Ye's white shorts, a little lower than them. His back is almost VERTICAL, very slightly arched, his backside is NOT stuck out behind. He gets low by bending his knees, "
 "the knees point forward past Lu Ye's knees, feet flat and wide, one on each OUTSIDE of Lu Ye's feet.\n" + "LOGAN'S ARMS:" + P['bodylock_1'].split("LOGAN'S ARMS:")[1]
 + " Lu Ye wears WHITE gloves on BOTH hands; Logan wears BLACK gloves on both hands. Lu Ye is lifted onto the balls of his feet.")
TALL = ("LOGAN'S BACK IS STRAIGHT AND NEARLY VERTICAL, chest up and forward, hips under him: he is standing up with the leg, NOT bent over it, NOT looking at the floor. ")
P['single_3'] = P['single_2'].replace("LOGAN'S ARMS:", TALL + "\nLOGAN'S ARMS:").replace('his forehead and temple press', 'his head is up, eyes open, and the side of his forehead presses') + " Lu Ye's lifted knee is as high as Logan's ribs."
P['single_4'] = (P['single_1'].replace("LOGAN'S ARMS:", TALL + "\nLOGAN'S ARMS:").replace('his forehead and temple press', 'his head is up, eyes open, and the side of his forehead presses')
 + " DEPTH ORDER from the camera: nearest, Lu Ye's straight standing LEFT leg on the right of the picture and Logan's right arm; furthest, the lifted RIGHT thigh, partly HIDDEN behind Logan's near forearm, its knee showing beyond Logan's chest. The lifted leg grows from the FAR hip, behind the standing leg.")
P['kob_2'] = ("Image: Brazilian jiu-jitsu, a textbook KNEE ON BELLY, seen from the side at MAT LEVEL, both whole bodies in frame.\n"
 "LU YE lies FLAT ON HIS BACK along the bottom of the picture, from left to right: his HEAD at the RIGHT, his feet at the far LEFT, knees slightly bent, legs side by side, not crossed. Face up, shocked. His near (left) arm lies bent on the canvas in front, white glove open. His far (right) arm is ALSO VISIBLE: bent, "
 "its white glove pushing uselessly against the outside of Logan's knee.\n"
 "LOGAN is BEHIND him, on the far side, FACING THE CAMERA across him, UPRIGHT, chest tall, hips high off his own heel, eyes OPEN, looking up and out with a huge glowing happy smile.\n"
 "LOGAN'S RIGHT LEG (viewer's LEFT): the KNEE comes FORWARD OVER LU YE'S BARE STOMACH, right at the navel, ABOVE the waistband of the white shorts, and points toward the camera; the shin lies across the stomach under him, foreshortened, pressing down into it, his right foot tucked behind on the far side, off the canvas. "
 "The stomach dents under the shin. The knee is NOT on the hip, NOT on the shorts and NOT on the canvas; he is NOT sitting cross-legged and NOT straddling: both his feet are on the far side of Lu Ye.\n"
 "LOGAN'S LEFT LEG (viewer's RIGHT): stepped out WIDE to the right, knee bent high, bare foot FLAT on the canvas just beyond the top of Lu Ye's head.\n"
 "LOGAN'S ARMS: both black gloves rest flat on Lu Ye's bare chest, arms nearly straight.")
P['standup_2'] = (P['standup_1'].split('HIS LEFT ARM')[0] +
 "HIS LEFT ARM (on the viewer's RIGHT): held OUT in front of him as a frame, bent about ninety degrees, the forearm crossing the air a clear hand's width IN FRONT of his face, black glove open, palm outward toward the opponent. The glove does NOT touch his head, the elbow does NOT rest on the knee: he is guarding, not resting. "
 "His eyes look out just over the forearm, alert.\n"
 "HIS RIGHT LEG (on the viewer's LEFT): lies along the canvas almost straight, stretched to the LEFT of the picture and slightly forward, the whole foot inside the frame, not enlarged by perspective.\n"
 "HIS WEIGHT is already on the planted right hand and the planted left foot, leaning in, about to lift his hips. The planted hand and the planted foot are on OPPOSITE sides: right hand, left foot. Sweating, teeth set with pain. Exactly one person, two arms, two legs, five fingers on each hand, two bare feet.")
J = [job(*a.split('=')) for a in ['bodylock_C=bodylock_2', 'bodylock_D=bodylock_2', 'single_C=single_3', 'single_D=single_4', 'kob_C=kob_2', 'kob_D=kob_2', 'standup_C=standup_2', 'standup_D=standup_2']]
json.dump(J, open(H + 'scripts/jobs2.json', 'w'), indent=1)
