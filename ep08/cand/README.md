# Episode 8: fight candidates

Four positions. The owner picks from the four sheets: `hook_body.jpg`, `counter.jpg`, `hook_rib.jpg`, `fall.jpg`. Yellow letter = my pick. **Chosen by the owner on January 1, 2027: hook_body A, counter A, hook_rib A, and fall B, C, D for rows 1, 2, 3.** 21 image calls, US$1.64.

**What the image model does wrong, every time:** it turns chests to the camera, and then the wrong arm punches; and it draws a hook as a straight arm. Two rounds went into finding a camera that prevents the first: 石脸 on the viewer's LEFT. The second is only partly cured.

## The technique, in words (written before drawing)

| | 1 Hook to 陆野's body (6.4) | 2 The counter (6.10) | 3 Hook to the taped rib (6.13) | 4 The fall (7.1 to 7.3) |
|---|---|---|---|---|
| Feet | 石脸 LEFT in front, 陆野 RIGHT in front | 石脸 LEFT in front, Logan RIGHT in front, his LEFT heel up behind | 石脸 LEFT in front, Logan RIGHT in front | 石脸 LEFT in front; 白师父 one foot, then none |
| The arm that hits | 石脸's LEFT, elbow bent about 90 degrees, level with the fist, palm in | Logan's LEFT, straight, shoulder up by his jaw | as 1 | as 1, at the head |
| Where | RIGHT flank, under the elbow, bottom ribs: the liver | the chin | HIS RIGHT ribs, on the white tape | 1 cm short of the jaw |
| His other hand | 石脸's RIGHT glove at his chin | Logan's RIGHT close to the ribs, 石脸's RIGHT at his chin | RIGHT glove at his chin | RIGHT glove at his chin |
| The man who is hit | RIGHT jab arm still out, LEFT fist at the jaw, body folding to his right | 石脸's LEFT jab still out, past Logan's head; his head turned an inch | RIGHT elbow far too high, LEFT hand by the face, glasses flying | chin turning AWAY with the punch, arms thrown open |
| Weight | on 石脸's left hip, turning | from Logan's back foot into the front | as 1 | back, then the air, then a star |

## Judgement

**hook_body. Pick A.** The fist is on the right flank under his arm, the body bends round it, shirt pulled, mouth open: the only one where he looks hit. Weak: the punching arm is bent only a little, so on a long hold it reads as a straight punch; his jab hand disappears behind 石脸's head; 石脸's skin is browner than elsewhere. Use it for less than half a second and push in on the fist. B: cleaner drawing, but the arm is straight and the fist lands at the belt, and 陆野 does not react. C: more bend, but it lands on the front of the belly and he looks annoyed, not hurt.

**counter. Pick A.** Logan's left, straight and clean on the chin; right foot in front; the jab visible beside his head. Weak: the jab hand is open, and passes on the inside line, not outside as the script says; the fist is nearer the corner of the jaw than the point of the chin. The model had given the jab hand a black glove: recoloured grey in code. B: the same picture before the feet were corrected, and the jab hand is hidden. C: the jab arm hangs down, so there is no counter, only a punch.

**hook_rib. Pick A.** The best of all the drawings: a real bent hook on the tape, the elbow far too high, the glasses in the air. Weak: glove and tape are nearly the same colour, so darken the glove a little in code; the flying glasses are a rough shape, cover them with the real `lantern_glasses` drawing or keep them small. B: the same pose, but the glove looks like a bandage. Only two here: three others had the wrong arm or a fist pointing backwards.

**fall. Pick B, C, D, one for each row.** B (row 1): side-on, correct arm and stance, head going away with the punch, and the gap is there if you pause. Weak: the arm is nearly straight, and the glove is behind the jaw rather than at the cheek. C (row 2): both feet off the ground, seen past 石脸's shoulder. Weak: he flies to the viewer's LEFT here and to the right in B, and two dummies stand at the right edge although he is about to go through one. Frame them out or paint them out. The picture was mirrored in code so that the punching arm is his LEFT; the thermos strap is mirrored with it. D (row 3): from above, a star in broken balsa and flying sheets. No fault found. A (row 1): dramatic, but there is a hand's width of air, which gives the trick away.

## For the builders
- The chosen drawing is the reference for every closer framing of the same moment. Attach it.
- The drawings are 3:2. Widen the sides for 16:9; do not crop feet or heads.
- Skin and light differ a little between drawings: match them to `hook_rib_A.png` in code.
- `refs/` holds the boards that were attached (陆野 without his jacket, Logan with tape and band, 白师父).
- `rejected/` holds the wrong ones, with their first names: `hook_body_A_round`, `B_round` (陆野's left arm jabs, fist on the wrong side), `E_round` (guard down); `counter_A_round` (石脸's right arm, glove on Logan's face), `B_round` (Logan's right arm); `hook_rib_A_round`, `B_round` (right straight), `C_round` (the elbow lands); `fall_E_round` (boxing gloves, large gap).
- Prompts are in `prompts/` under the first names. First name to final letter: `scripts/finalize.py`, `KEEP`.
