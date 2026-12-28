# Episode 3 《星期五》: shared references and continuity

For all five scene agents. Read this whole file before drawing. Voices are in `cast.json`. Paths below are relative to `lantern-series/` unless they start with `ep03/ref/`.

## Reference drawings

### New for this episode (in `ep03/ref/`)

| File | What it is | How to use it |
|---|---|---|
| `logan_ep03.png` | Logan, clean look: front, three-quarter, profile. Black hoodie, black sweatpants tucked into grey socks, white shoes, glasses ON, NO cap, faded yellow-green bruise by HIS left eye. | Attach to every drawing of Logan in scene 1 and scene 2 up to row 10, and in scene 5 from row 3 for the glasses (together with the hurt sheet). |
| `logan_ep03_hurt.png` | Logan, hurt look: front, three-quarter, big face close-up. Glasses OFF, nosebleed, a red handprint on EACH cheek, faded bruise, right shoulder low. | Attach to every drawing of Logan from scene 3 row 9 to the end. For scene 3 rows 2 to 8 attach it and say "only ONE handprint, on his LEFT cheek; his RIGHT cheek is clean". |
| `dashan.png` | 大山: front (palms out, chalk showing), three-quarter, back. | Attach to every drawing of 大山. |
| `dashan_size.png` | Logan, 大山 and a car on one ground line. | Attach as a second reference to any shot with 大山 and Logan, or 大山 and a car, to hold the scale. |
| `agun.png` | 阿棍: front (pipe on shoulder) and three-quarter (pipe tapping his palm). | Attach to every drawing of 阿棍. |
| `garage.png` | The garage, wide, empty, undamaged, no hazard light. | Attach to every wide or medium shot for layout and palette. It is the master layout: see "The garage" below. |
| `prompts/*.prompt.txt` | The exact prompt for each sheet. | Copy character wording from here. |
| `rejected/logan_ep03_try1_no_bruise.png` | First try of the Logan sheet; the faded bruise did not show. | Do not use. |

### Existing

| File | What it is | How to use it |
|---|---|---|
| `ep02/ref/logan_ep02_outfit.png` | Logan's Episode 2 sheet (grey cap, purple black eye, bandage). | Do NOT use for Logan in this episode. Use only as the reference for the plain grey CAP as a prop in scene 1 (in his hand, in Rex's lap) and scene 5 row 9 (on the car seat). |
| `ep01/gen/sheet_logan2.png` | Logan's original sheet. | Not needed; the ep03 sheets replace it. |
| `ep01/gen/sheet_spies.png` | 胖哥 and 瘦哥: full bodies and faces, navy overalls, headsets. | Attach to every drawing of either spy. Wording: `DUO` in `ep01/scripts/mkjobs.py`. |
| `ep02/scene3/gen/spies.png` | The spies at night in dark cool light (ep02). | Second reference for how they look in low light. |
| `ep01/scene6/gen/rex_face.png` | Rex close-up: bald, small black sunglasses, grin, dark suit. | Attach to every drawing of Rex. Wording: `REX` and `RREF` in `ep02/scene3/scripts/mkjobs3.py`. |
| `ep02/scene3/gen/rex_arms.png`, `ep02/scene3/gen/rex_sit.png` | Rex half-body and seated (ep02). | Second reference for his build, suit and gold ring (right ring finger). `rex_cold.png` in the same folder is him without the grin (scene 1 rows 9 to 11). |
| `ep01/scene1/gen/siyu_ring.png`, `ep01/scene4/gen/siyu_cage.png` | 丝雨 face, hair, camel coat over cream cardigan. | Attach to every drawing of 丝雨. Wording: `SIYU` in `ep01/scripts/mkjobs.py`. |
| `ep01/scene6/gen/siyu_phone.png`, `ep01/scene6/gen/siyu_smile.png` | 丝雨 close-ups. | Second reference for her face on the phone screen and at her desk. |
| `ep01/gen/prop_lantern.png` | The Lantern puck: palm-sized ribbed gold paper-lantern shape, glowing. | Attach to every drawing with the puck. |
| `ep02/scene3/gen/puck_set.png` | The puck set down on a surface with a hand (ep02). | Second reference for its size next to a hand. |

Never send a photo of a real person to the image service. Use these drawings only.

## Characters

**Logan (安守仁).** Wording: `LOGAN` from `ep01/scripts/mkjobs.py` plus `EYE3`, `OUTFIT3`, `GL_ON` / `GL_OFF` and `HURT` in `ep03/ref/scripts/mkjobs.py`. Plain black pullover hoodie, hood down. Plain black sweatpants tucked into light-grey crew socks. Plain white running shoes, no stripes. NO cap on his head at any point in this episode. No bandage. The old black eye on HIS LEFT eye is now a yellow-green patch under the eye and at its outer corner. Glasses: thin dark-grey rectangular frames.

**大山 Dà Shān (new).** About 35, about 211 cm, enormously broad barrel build, neck as wide as his head. Black buzz cut, low heavy brow, small calm sleepy eyes, broad flat nose, heavy jaw, no beard. Plain MAROON zip tracksuit, jacket zipped to the collarbone, short stand collar, white t-shirt at the neck, elastic cuffs, no stripes, no logos. Flat black canvas slip-on shoes with thin white soles. Hands nearly as big as his own face; both palms and the insides of the fingers white with chalk. Scale: the top of Logan's head reaches 大山's collarbone; a car roof reaches 大山's waist to chest; each hand is bigger than Logan's face. He never hurries and never looks angry.

**阿棍 Ā Gùn (new).** About 23, about 175 cm, lean and wiry. Undercut: both sides shaved to the skin, a strip of short spiky black hair on top pushed forward. Narrow face, thin angled brows, one-sided sneer. Plain OLIVE-GREEN bomber jacket worn open with the sleeves pushed to the elbows, plain white t-shirt, slim black jeans, black high-top canvas sneakers with white soles. One short steel pipe: plain dull-grey tube about 60 cm, broom-handle thick. He holds it in his RIGHT hand.

**胖哥 and 瘦哥.** As in ep01 and ep02: identical navy-blue worker overalls over grey t-shirts, brown work boots, black headsets with a boom mic. 胖哥: short, very chubby, buzz cut, thin moustache; carries a plain white bathroom scale (its display is drawn in code: 112.5 kg in scene 2 row 5). 瘦哥: tall, very thin, floppy black hair, his OWN big round wire glasses on his face; carries a clipboard and a pen. No sunflower seeds in this episode.

**Rex.** As in ep02: bald, small black sunglasses, navy-black suit, open black shirt, gold signet ring on his right ring finger. He never leaves the back seat of the long black car (no badge, blank plate).

**丝雨.** At her desk (scenes 1 to 3): cream chunky cardigan over a white t-shirt, no coat, laptop open, phone on a small stand. In person (scene 5): the camel coat open over the same cardigan, light-blue jeans, white sneakers, a plain scooter helmet worn crooked, no logo.

## The garage (match `garage.png`)

Camera in `garage.png` stands near the front-left corner and looks at the back wall. Screen positions in that view, left to right:

1. **Pillar P1**: the big free-standing square pillar in the LEFT FOREGROUND, yellow-and-black band at its base. This is the pillar 大山 slams Logan into in scene 4 row 5. The crack and dust appear on the face of P1 that looks toward the open floor (its right-hand face in the master view) and stay there through scene 5.
2. **Car A**: small WHITE hatchback, far left of the back row, the car farthest from the ramp. 阿棍 lands on its hood in scene 2 row 14: its windscreen is cracked in a web from then on, its hazard lights blink orange from then until scene 3 row 20, and 阿棍 lies on his back across its hood until the end of the episode.
3. **Car B**: DARK-BLUE four-door sedan, immediately to the right of car A. The Lantern puck sits on the middle of its hood. Logan's phone leans against its front tyre on the side AWAY from car A (the tyre nearest pillar P2). Car B is never damaged.
4. **Pillar P2**: a pillar standing in the back row between car B and car C, band at its base.
5. **Car C**: BEIGE-TAN older boxy sedan, right of P2, the car nearest the ramp. Logan lands on its bonnet in scene 3 row 2: its windscreen is webbed from then on. It has no alarm and no hazard lights. In scene 5 row 1 Logan sits on the floor against its front wheel.
6. **The ramp**: far RIGHT, rising away to the street, steel handrail, warm orange streetlight at the top. Everyone enters and leaves by it: Logan walks down it in scene 1, Rex's car leaves up it, the spies run up it and 丝雨 rides down it in scene 5, Logan and 丝雨 walk up it at the end.
7. **The open floor**: the centre of the frame, between P1 and the cars, under the one working tube. Rex's car idles here in scene 1, side-on, nose toward the ramp. The four goons stand here when it leaves. 胖哥's scale is set down here and 胖哥 falls face-down just past it; the scale does not move again until scene 5 row 5. The pipe ends up on this floor in front of car A. 大山 goes to sleep face-down here, between P1 and car B.

Light: night, cold blue-green tube light, half the tubes dead, deep blue shadows, a little warm orange only at the ramp top. Blinking ORANGE hazard light (from car A, so from screen left of the cars) is on from scene 2 row 14 to scene 3 row 20 only. Scenes 1, 4 and 5 have no orange blink. Draw keys with the hazard lights in one fixed state and do the blink in code.

The model drew a small plain round emblem on each car's grille and blank plates. They are not real marks. Say "no badge, no brand shape, completely blank number plate" in every prompt with a car, and check.

## Injuries, in the order they happen

All sides are Logan's own left and right. Work out which way he faces in every drawing and check.

| From | Injury | Side | Notes |
|---|---|---|---|
| before the episode | Old black eye, faded to yellow-green | HIS LEFT eye | No bandage. In a front view it is on the viewer's right. |
| scene 2 row 11 | Shoulder hit by the pipe | HIS RIGHT shoulder | Carried lower than the left from here to the end. He does not raise his right arm above the shoulder for show. In a front view the low shoulder is on the viewer's left. |
| scene 3 row 2 | Nosebleed and split lip | centre | Blood from both nostrils over the upper lip to the chin, a cut on the lower lip. The hurt sheet shows the nosebleed clearly and the lip cut only faintly: name the split lower lip in every prompt. |
| scene 3 row 2 | First red handprint | HIS LEFT cheek | Same side as the faded bruise. Rows 2 to 8: this is the only handprint. |
| scene 3 row 9 | Second red handprint | HIS RIGHT cheek | From here on both cheeks, a matching pair. |
| scene 4 row 1 | He wipes his mouth | n/a | The blood smears but stays. From scene 4 row 5 there is blood on his teeth. In scene 5 the blood is dried and darker. |

Others: 胖哥 is unhurt (he tripped). 阿棍 is out cold on car A from scene 2 row 14 with no visible wound. 大山 is unhurt and asleep from scene 4 row 9. Fights hurt, but no gore: blood on the face only.

Three-quarter and profile views: the sheets show Logan's nose pointing to the viewer's LEFT, which shows HIS LEFT cheek (bruise, first handprint). If a shot shows his nose pointing to the viewer's right, we see his RIGHT cheek: no bruise, and a handprint only from scene 3 row 9.

## Props, scene by scene

| | Phone | Lantern puck | Glasses | Grey cap | Other |
|---|---|---|---|---|---|
| **Scene 1** | In Logan's LEFT hand, held up, video call with 丝雨. It stays in his left hand all scene. | In his hoodie pocket, not seen. | On Logan until row 15. Row 15: he folds them and holds them out to his RIGHT side with his RIGHT hand. Row 16: 瘦哥 takes them in both hands (insert with the glasses and both of 瘦哥's hands). | In Logan's RIGHT hand rows 1 to 8; in Rex's lap from row 9; gone with the car. | Plain black backpack over his RIGHT shoulder only (ep02 rule). He lets it slide off at the foot of the ramp before row 15; it lies there for the rest of the episode. 胖哥: scale. 瘦哥: clipboard. 阿棍: pipe. |
| **Scene 2** | On the floor, leaning against car B's front tyre (the tyre nearest P2), screen facing the open floor. | On the middle of car B's hood, hologram on. | 瘦哥 holds them, folded, in his LEFT hand, in every shot he is in (he writes with his right). | Gone. | Scale on the open floor. Pipe in 阿棍's right hand until row 14, then on the floor in front of car A. |
| **Scene 3** | Same place until row 20, when 大山's heel cracks it. Dead from then on; it stays on the floor by car B's tyre. | On car B's hood until row 18. 大山 crushes it between finger and thumb; the flat gold disc is in his palm in row 19. No hologram, gold wireframe or HUD after row 18, in any scene. | 瘦哥, left hand. | Gone. | Scale, pipe and 阿棍 as before. |
| **Scene 4** | Cracked, dark, on the floor by car B. | The flat disc: 大山 drops it on the open floor at the start of the scene; it is on the floor in the row 10 wide. | 瘦哥, left hand, if he is seen at the edge of a wide. Logan's face is bare. | Gone. | Row 10 wide shows: 大山 asleep on the open floor, 阿棍 on car A, the pipe in front of car A, the scale, the flat puck. |
| **Scene 5** | Logan's own phone is dead. Rows 6 to 9: he holds 大山's phone (plain black, taken from 大山's tracksuit pocket) in his LEFT hand, his good side. 丝雨 holds her own phone in her RIGHT hand. | Logan picks the flat disc up; it is in his open LEFT palm in rows 13 and 17. | Row 2: 瘦哥 hands them back in both hands. Row 3: Logan puts them on. Row 17: he takes them off and holds them in his RIGHT hand, low, because that shoulder is hurt. From row 18 they are back on. | On the seat beside Rex in row 9. | Row 5: 胖哥 takes the scale; the clipboard goes with 瘦哥. Row 18: 丝雨 is under Logan's LEFT arm (his good arm), so she stands on his left. |

On-screen numbers: ¥9,999 (Rex's cheque); 112.5 kg (scale); 目标：4; 98%; 0.8秒; 0.6秒; 假装听懂: 3 then 真的听懂: 1. All drawn in code.

## Notes from checking the sheets

Each sheet was looked at whole and at zoom (faces, every hand, car fronts).

- `logan_ep03.png`: second try. The first try had no visible bruise at all (kept in `rejected/`). In the second the yellow-green patch is on his left eye in all three figures (viewer's right in the front view; on the visible side in the three-quarter and profile views, where his nose points to the viewer's left). Five fingers on every visible hand, no cap, no bandage, no text. The bruise tints the inside of the lens a little; say "the bruise is on the skin, the lens is clear" in close-ups.
- `logan_ep03_hurt.png`: first try, passed. Glasses off, handprints on both cheeks, nosebleed, bruise on his left eye. The right shoulder (viewer's left in the front view) is only slightly low; push it in each prompt. The split lip is faint.
- `dashan.png`: first try, passed. Five fingers on every hand, chalk on both palms, plain back, no stripes or marks.
- `dashan_size.png`: first try, passed. The car roof comes out at 大山's waist, lower than asked, so he reads even bigger; hold Logan's head at 大山's collarbone as the fixed measure. Logan is too small in it to show the bruise; never use it as a face reference.
- `agun.png`: first try, passed. One pipe per figure, right hand, fingers wrapped; shaved side clear in the three-quarter view. A small zip pocket on the upper left sleeve; keep or drop, but be consistent inside a scene.
- `garage.png`: first try, passed. No signs, no numbers, blank plates. Small round grille emblems as noted above.

## Voices

See `cast.json`. New: 大山 = `zh-CN-YunyeNeural`, calm, rate -24%, pitch -10%; 阿棍 = `zh-CN-YunjieNeural`, rate +8%. Both return word timings and visemes; test lines are in `voice_test/`. They were chosen by pitch measurement, not by ear, so list them for the owner to listen to. `voice_test/alternates/` holds the first audition takes of the same two voices at other rates.

## Spend

`spend.log`: 7 image calls, medium quality, US$0.50 of the US$1.50 allowed.
