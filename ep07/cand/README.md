# Fight positions, Episode 7: four poses, four candidates each

## CHOSEN by Logan, Dec 30: body lock C, single leg D, knee on belly **D**, stand-up C

These win over "my pick" anywhere below. Logan also confirmed the single-leg finish (the attacker's right foot hooks behind the other man's standing heel).
Repairs, by small masked edits that leave the pose alone:
- Knee on belly D: the glove behind Logan's knee has no arm. Hide it, or give it a clear forearm. Do not move the knee, the posted foot or the faces: Logan chose this drawing as it is.
- Stand-up C: give it D's guarding left forearm, in front of the face (one edit, about US$0.07). If it fails twice, use C unchanged.

Logan chooses. One labelled sheet per pose: `bodylock.jpg`, `single.jpg`, `kob.jpg`, `standup.jpg` (A to D). Full-size drawings: `POSE_A.png` to `POSE_D.png`. The orders sent are in `prompts/`. 16 image calls, US$1.18 (`spend.log`). Each drawing was looked at whole at full size, and arms and legs counted. I judged them against the script's table, not from mat experience.

| Pose | My pick | In one line |
|---|---|---|
| Body lock, 5.10 | **C** | the only one with his hips in AND both of 陆野's arms drawn right |
| Standing single, 5.19 | **D** | right leg, hands locked, head inside; drawn from the other side of the ring |
| Knee on belly, 6.1 | **C** | the knee is on the belly and the foot is posted wide; the shin is hard to see |
| Technical stand-up, 6.8 | **C** | clearest straight arm; the guarding hand is beside the face, not in front |

None of the four picks matches the table completely. The misses are listed below.

## Body lock (5.10)
Asked: chest to chest, both of Logan's arms under, palm to palm at the small of the back, hips low and close, feet outside 陆野's, ear tight under the chin.

- **A.** Arms right on both men. Hips far back with his backside out, a gap at the waist: a weak lock, easy to sprawl on. Not tight.
- **B.** Same hips problem. **Wrong glove:** a black glove appears on the hand at Logan's near shoulder, where 陆野's white one should be.
- **C (pick).** Hips in, chest to chest, both underhooks, hands joined behind, two white gloves behind Logan's shoulders. 4 arms, 4 legs. Weak points: Logan's feet are staggered front and back, not outside 陆野's; 陆野 is up on the balls of his feet; his near forearm hides Logan's mouth; the head is at the shoulder and upper chest, and you cannot see the ear pressed to it. The grip is in black gloves and small, so palm to palm is not really readable.
- **D.** Logan's face is clear and the hips are close, but **陆野's near forearm disappears** behind Logan's shoulder. It reads as a missing arm.

## Standing single leg (5.19)
Asked: 陆野's RIGHT leg, both arms round it just above the knee, hugged to the chest, head INSIDE on the breastbone, back straight, his lower leg between Logan's knees.

- **A. Wrong leg** (his LEFT). Logan is bent at the waist and one hand reaches toward the standing leg.
- **B.** Right leg, but Logan is bent about 45 degrees and looks at the floor. The second hand can hardly be seen.
- **C.** Right leg, head inside. Still bent forward, only one of Logan's hands visible, and the foot hangs in front of his knee, not between them.
- **D (pick).** Right leg, hands locked, head inside on the breastbone, the shin between his knees, both of Logan's feet flat, 陆野 on one foot. Weak points: his back leans in and is not upright as the table asks; 陆野's far arm is almost entirely hidden, so only one arm reads at first look; Logan is on the viewer's RIGHT here, while in the rest of the fight he is on the left. **I mirrored this drawing in code:** the model drew the left leg (`rejected/single_D_unmirrored_left_leg.png`). Nothing in it reads backwards.

## Knee on belly (6.1)
Asked: Logan on 陆野's right side facing us, RIGHT shin across the belly, LEFT foot posted wide toward the head, both gloves on the chest, chest tall, 陆野's head to the right.

- **A.** The knee is on the hip and shorts, not the belly. Logan looks down with eyes shut. 陆野's right arm cannot be seen.
- **B.** Logan is nearly sitting cross-legged, the shin along the body, legs crossed oddly. 陆野's right arm is missing.
- **C (pick).** Knee on the bare stomach above the waistband, left foot posted wide beyond the head, both gloves on the chest, tall, both of 陆野's arms visible. Weak points: the shin points at us and is hidden, so it reads as a knee and not a shin across the belly; the foot of that leg cannot be seen; Logan looks too big for a 10 cm difference; eyes shut from laughing; 陆野's near fingertips are cut by the bottom edge.
- **D.** Eyes open, but the knee is on the belt line, 陆野's right arm ends in a stub behind Logan's knee, and the posted foot is tucked under his head.

## Technical stand-up (6.8)
Asked: on his RIGHT hip, RIGHT hand planted behind with a straight arm, LEFT foot flat, knee up, LEFT forearm in front of the face, right leg out.

All four have the planted hand and the planted foot on opposite sides, as they must be.

- **A.** Sides right. The left glove leans on his temple with the elbow on the knee, like a man thinking. He sits flat.
- **B.** The same problem, and the frame cuts his right foot.
- **C (pick).** Straight right arm fully visible, left foot flat, knee up, right leg out. Weak points: the left hand is up and open but beside his face, so it does not really protect it; the hips already hover, so he is not sitting on his right hip (closer to the next beat, 6.14); the planted hand is out to the side as much as behind; no elbow-in guard on the rib side, which is what the scene is about.
- **D.** The best guarding forearm, but the planted hand is almost hidden behind the thigh, and that arm is the target in 6.9 to 6.13.
- If Logan likes D's guard: C's planted arm with D's left arm is one edit of C, about US$0.07.

## For the builders, after he has chosen
- The drawings are 3:2 and use the full height. **Never crop them to 16:9**: heads or feet go. `POSE_PICK_wide.png` (1820x1024) shows the full height with the sides extended. It is a layout proof: at full brightness a soft step can be seen at the old side edges. Blend it, or cover it with the lights and the push-in.
- `scripts/sheets.py` rebuilds the sheets and the wide versions. If another letter is chosen, change `PICK` there first.
- Knee on belly C: paint out the small squiggle on the waistband; it looks like a logo.
- Body lock C cannot carry Logan's whisper in 5.13 or 5.14, because his mouth is covered. Those rows need a close shot over 陆野's shoulder.
- Closer framings of the same moment are edits of the chosen drawing, so the pose carries over.
