# Episode 3, Scene 4: "Just wrestling" — build review

Files (all under `ep03/scene4/`):

- `scene4.mp4`: captions burned in. 1920x1080, 24 fps, 49.1 s.
- `scene4.clean.mp4`: same picture and sound, no captions.
- `scene4.subs.json`: caption cues and gold words.
- `audio/scene4.wav` (full mix), `audio/scene4.sfx_dialogue.wav` (music-free stem), `audio/scene4.music.wav`, `audio/scene4.report.json`.
- `gen/` drawings, `gen/rejected/` tries that were not used, `gen/layers/` the one mouth patch, `gen/spend.log`.
- `prompts/` every prompt as sent. `scripts/` the pipeline. `poseref/` the Blender mannequins. `qc/` contact sheets and the render log.

## What is in it

| t (s) | Script row | Shot | Drawing |
|---|---|---|---|
| 0.0 | 1 "No lamp." | Insert: the flattened puck on the concrete | `disc` |
| 2.1 | 1 "No Siyu." | Insert: the smashed phone by car B's tyre | `phone` |
| 3.6 | 1 "No glasses. …Okay." | Logan wipes his mouth with the back of his left hand | `wipe` |
| 6.6 | 1 "Just wrestling, then." | He stands: knees bent, hands open and low | `stance` |
| 9.4 | 2 | 大山 winds up, right arm all the way back; chalk motes, slow wind | `windup` |
| 12.3 | 2 | Logan's eyes watching the arm (close on the stance drawing; the wind-up sits between the two uses) | `stance` |
| 13.8 | 2 | The palm, pushing in, focus lines | `windup` |
| 14.9 | 3 | Arm drag, entry frame; whoosh, "miss" ticks at the palm | `arm_drag` |
| 17.5 | 4 | Back take: seatbelt, hooks in. Card 拿背 ná bèi / Back Take (3.3 s). From 20.2 he runs backwards: four footfalls, the frame pounds | `back_take` |
| 21.2 | 5 | Two-frame black-and-white impact frame, then Logan against the cracked pillar, still attached, blood on his teeth; chips and dust in code | `pillar` |
| 24.5 | 6 | Rear naked choke, locked. The camera tilts from the hooks up to the choke. Card 裸绞 luǒjiǎo / Rear Naked Choke (3.4 s) | `rnc` |
| 28.3 | 7 | 大山's face going purple, eyes rolling: 我……不……认…… | `dashan_face` |
| 31.9 | 8 | Logan behind 大山's ear, calm: 认输？这次我听懂了。Counter 假装听懂: 3, then 真的听懂: 1 pops in under it. Music returns on 这次 | `logan_close` + mouth patch |
| 35.8 | 8/9 | The squeeze: the choke drawing again, close on the two heads (大山's face graded purple in code) | `rnc` |
| 38.1 | 9 | 大山 on his knees, eyes shut, Logan still on his back | `knees` |
| 41.0 | 9 | Two-frame impact, then from above: 大山 face-down asleep, Logan on his back beside him. The frame breathes a little | `down` |
| 44.9 | 10 | Wide: 大山 asleep, 阿棍 on car A's bonnet, the pipe, the scale, the flattened puck, the cracked pillar; 胖哥 and 瘦哥 small on the ramp. Zs, snoring, music box. Hard cut at 49.1 | `wide` |

Voices (Azure, free tier): Logan `en-US-BrianMultilingualNeural` (English line at −6%, Chinese line at the usual −7%); 大山 `zh-CN-YunyeNeural`, calm, pitch −10%, rate −35% with 0.9 s breaks between the three syllables. Line 1 is treated as an inner voice (low-passed, a short echo); the two spoken lines get the garage slap-back.

No Lantern, no gold light, no HUD, no hazard lights, no glasses on Logan in any drawing. No music from 0.0 to 33.2 s: only room tone, breathing, cloth, feet and impacts.

## The three grappling drawings, limb by limb

Sides are each man's own left and right. 大山 faces the camera in all three, so his right is on the viewer's left.

### Row 3, arm drag (`gen/arm_drag.png`, first try, medium) — matches

| Limb | Where it is | Brief | OK |
|---|---|---|---|
| 大山 right arm | Swung across his own chest, chalky open palm past his left shoulder with a chalk puff: it has hit air | Slap thrown with the RIGHT arm, missed | yes |
| 大山 left arm | Hanging out at his left side, hand open | (free) | yes |
| Logan right arm | Reaching forward, hand flat on the back of 大山's right upper arm just under the shoulder | Both hands on the back of the right upper arm, pushing it across | yes |
| Logan left arm | Beside it, hand flat on the same triceps | same | yes |
| 大山 legs | Both standing, wide, both feet on the floor | standing | yes |
| Logan legs | Both on the floor, long stride, driving in from 大山's right side | beside his right side | yes |

Two figures, four arms, four legs, all visible. Logan is at 大山's right side and level with the shoulder rather than clearly behind it; he reads as "has stepped to the side" more than "has ducked under". His right cheek handprint and nosebleed show (he is in profile); no glasses.

### Row 4, back take (`gen/back_take.png`, third try, high) — matches

| Limb | Where it is | Brief | OK |
|---|---|---|---|
| Logan right arm | Over the top of 大山's RIGHT shoulder beside the neck, down to the centre of the chest | Right arm over the right shoulder | yes |
| Logan left arm | From behind, UNDER 大山's raised left arm, across the left ribs to the centre of the chest | Left arm under the left armpit | yes |
| Logan hands | Clasped palm to palm on the upper chest | Two hands clasped on the chest | yes |
| Logan right leg | Round 大山's right hip, shoe in front of the right thigh, toes out | Hook in, heel inside the thigh | yes |
| Logan left leg | Round the left hip, shoe in front of the left thigh | Hook in | yes |
| Feet | Apart, one in front of each thigh | NOT crossed | yes |
| 大山 right arm | Low and out to his right, palm open | (free) | yes |
| 大山 left arm | Raised and bent back over his own head, groping for Logan | (free) | yes |
| 大山 legs | Standing wide | standing | yes |

大山's head is turned toward Logan, who is beside his LEFT ear. The first try was mirrored (over-arm on the LEFT shoulder) and the second had the under-arm crossing the outside of 大山's upper arm; both are in `gen/rejected/`. The third try raises 大山's left arm so the only path is under the armpit. That raised arm is my addition, not in the script.

The frame is 16:9 and the drawing 3:2, so the shot shows heads to shins; 大山's feet are below the frame.

### Row 6, rear naked choke (`gen/rnc.png`, second try, medium) — matches, with one soft point

| Limb | Where it is | Brief | OK |
|---|---|---|---|
| Logan right arm | Wrapped round the neck from 大山's right side; the arm is bent in a V with the elbow under the jaw | Right arm round the neck, crook of the elbow directly under the chin | mostly: the point of the elbow sits a little to 大山's right of the centre of his chin |
| Logan right hand | Closed over his own left sleeve at the upper arm, beside 大山's left shoulder | Grips his own left biceps | yes |
| Logan left arm | Upper arm beside 大山's left ear, forearm folded behind the head | — | yes |
| Logan left hand | Fingers showing over the top-back of 大山's head on his right side | Flat behind the head | yes, though it sits high on the crown |
| Logan's head | Tight against the left side of 大山's head, cheek to ear | Head tight beside his head | yes |
| Face | No hand on it; the sleeve is under the jaw, chin and mouth clear | No hand on the face, forearm on the neck | yes |
| Logan legs | One round each hip, a shoe in front of each thigh, apart | Both hooks in | yes |
| 大山 arms | Both flung wide, hands clawing at air | (free) | yes |
| 大山 legs | Standing (cut at the knee by the drawing) | on his feet | yes |

The first try had every hand right but the elbow beside the jaw and the forearm flat across the throat (an air choke). The second try redrew only that arm. No tighter crop was needed. The shot starts on the hooks and tilts up to the choke because the whole figure is taller than the frame.

## Other drawings checked

- `pillar` (row 5): side-on. Logan's back on the cracked concrete, his right arm still across 大山's chest with both of 大山's chalky hands pulling at it, his right leg still round the waist with the shoe in front of the thigh. Far arm and far leg hidden behind 大山. Blood on his teeth, right-cheek handprint.
- `knees` (row 9): 大山 on both knees, both hands on the floor, eyes shut. Logan's arm still round the neck, both legs round the waist, feet apart.
- `down`: 大山 face-down, two arms, two legs; Logan on his back, two arms, two legs, nosebleed.
- Injuries by side: every front view of Logan (wipe, stance, back take, choke, close-up, knees) has the yellow-green bruise by HIS left eye (viewer's right), a handprint on each cheek, nosebleed. Profile views (arm drag, pillar) show the right cheek's handprint only, which is the side facing us. In the stance his right shoulder sits slightly lower; it is subtle.
- Cars: plates blank. Car C (stance) has a small round blob on the grille; it is not a readable badge.

## Departures from the script, and why

1. **Length 49 s, not about 60 s.** The script has three lines of speech and I did not want to pad silent holds past the 4-second rule. Tell me where you want more air (the wind-up, the squeeze and the last wide are the natural places).
2. **Two inserts on row 1** (the puck for "No lamp", the phone for "No Siyu") before the scripted wipe and stance. The line is 7.5 s and two drawings would each have been held too long.
3. **Extra beats on rows 2 and 8/9:** Logan's eyes and a push-in on the palm during the wind-up; the choke drawing again (close) between Logan's line and the knees.
4. **Row 1 wipe uses his LEFT hand,** because the right shoulder is the hurt one.
5. **Row 4: 大山's left arm is raised** (see above). The script only says he looks over his shoulder.
6. **Rows 4, 6, 8, 9: Logan's head is on 大山's LEFT side** in every drawing. The script does not say which side; the image model put it there on the choke and I matched the others to it. With a right-arm choke that puts his head on the side of his own left hand. If you want it on the other side, the three drawings need redoing together.
7. **Row 6: 大山's hands are flung wide,** not clawing at the arm, so that every hand near the neck is Logan's and can be counted.
8. **Row 7: 大山's mouth does not move** on his line. It is drawn open; three choked syllables over a held face read better than a flap.
9. **Row 7 drawing is mirrored in code** so that Logan's hair is on the same side as in the choke.
10. **Row 8: 大山's cheek and, in the squeeze, his face are tinted purple in code** (a colour grade on skin pixels, no shape change), because those two drawings came out with normal skin right after the purple close-up.
11. **Row 8 close-up is framed low in the drawing** (the top of his hair is out of frame) so the caption clears his mouth and chin and the counter clears his eyes.
12. **Row 8 counter** stays up across the cut into the squeeze and leaves at the cut to the knees (new line on screen 3.1 s).
13. **Row 10: 胖哥 and 瘦哥 are on the ramp,** small. Scene 5 opens with them standing over 大山, so they need to have walked back down.

## Weak spots

- The elbow in the choke is close to, not exactly on, the centre line of the chin.
- In the arm drag Logan is beside the shoulder, not behind it, and nothing shows the duck.
- 大山 has wide angry eyes again in the squeeze, after his eyes rolled in the close-up. It plays as a last surge, but it is the same drawing as row 6.
- Row 5's background shows cars A and B small behind the pillar; 阿棍 cannot be made out on car A's bonnet there.
- The pillar in `knees` has no crack. In `pillar` and `wide` it does.
- In `logan_close` no black sleeve is visible round 大山's neck (it is below the frame).
- "No Siyu" in the English voice: speech-to-text hears "No see you" / "No seal". The name may sound odd.
- The inner-voice treatment on line 1 and all sound levels were set by measurement only; I cannot hear them.

## Sound

- Final file, measured: −16.5 LUFS integrated, true peak −2.0 dBFS, loudness range 13.8 LU (quiet room tone against two big impacts, by design).
- Music: silent until 33.2 s (it enters on 这次). Under line 8 the music is 27 dB below the dialogue-and-effects stem. Music box under the last wide.
- Speech-to-text on the music-free stem and again on the finished file (whisper large-v3-turbo): "No lamp, no seal, no glasses. Okay. Just wrestling then." / "我不认" / "认输，这次我听懂了". No words were invented over the breathing, snoring or impacts.
- Please listen to: line 1 (inner-voice filter, and "Siyu"); 大山's three syllables at 28.9 s (slowed to −35%); the pillar hit at 21.2 s and the fall at 41.0 s (loudest moments); the snore from 45.6 s (synthesised, could read as a motor); the breathing bed in rows 2 to 6.

## Checks run

- Every drawing viewed at full size; the three grappling drawings also at 2x on the grip.
- Contact sheets of the final render (`qc/fin_*.jpg`): in, middle and out of every shot, open-mouth frames, both cards, the counter before, during and after the new line, both impact frames, the last frame.
- Cards: 拿背 3.3 s, 裸绞 3.4 s, 真的听懂: 1 for 3.1 s. No framing is held longer than 3.9 s except the wide (4.2 s, moving).
- Captions: four cues. None covers eyes or a mouth. On row 8 the tip of Logan's chin touches the small speaker label; on row 7 the caption sits on 大山's neck and the sleeve under his chin.
- Two full renders were made, both under the shared lock (`qc/render_v1.log`, `qc/render_v2.log`). The first had the row 8 caption across Logan's chin; the second reframed that shot. The sheets in `qc/` are from the second.

## Image spend

US$2.28 of the US$3.00 cap, 20 calls, all logged in `gen/spend.log`. Medium quality except the third back take (high, US$0.27, after two failed tries). One call was a mistake of mine: `knees` was generated twice (US$0.12) because I restarted a job while the first copy was still running; the spare is in `gen/rejected/`.

Not used, kept in `gen/rejected/`: `back_take_t1`, `back_take_t2`, `rnc_t1`, `logan_close_t1` (my prompt put 大山's back to the camera, which would place Logan in front of him), `knees_dup`, `dashan_face_unflipped` (the original before mirroring; no extra cost).

Prompts for the drawings in use: `prompts/back_take_t3.txt` (back take), `prompts/rnc_t2.txt` (choke), `prompts/logan_close_t2.txt` (row 8 close-up), `prompts/lcl_open.txt` (mouth); the rest are `prompts/<name>.txt`. `back_take.txt`, `rnc.txt` and `logan_close.txt` are the first tries.

## Rebuild

`tts.mjs` → `prep_audio.py` → `times.py` → `mkjobs4.py <name> <keys>` + `img.py jobs_<name>.json` → `prep_crops.py`, `mkjobs4.py e lcl_open`, `img.py`, `prep_patches.py` → `audio.py audio/scene4.wav` → `subs.py scene4.subs.json` → `render.py <video>` (under the shared render lock) → mux `audio/scene4.wav` → `captions.py` → `qc_frames.py scene4.mp4 fin`. Camera values are in `scripts/cams.py`. Pose guides: `blender -b -P poseref/scripts/build.py`. Python is the temp venv used by the other scenes; temp files go to this session's scratch folder.

---

# v2 (Dec 28 rework after the owner's notes)

Notes answered: the fight was too quiet and under-animated; the rear naked chokes were bad and must be grounded in real technique with a handful of candidates; then, on the candidate sheet, "H is probably best but still not great, hand is coming from the wrong angle, the hand should be horizontal because it's coming across from the left."

## Files

- `scene4.mp4` (captions), `scene4.clean.mp4`, `scene4.subs.json`: v2, 54.9 s (v1 was 49.1 s). v1 kept as `scene4.v1.mp4`, `scene4.v1.clean.mp4`, `scene4.v1.subs.json`; v1 scripts as `scripts/*.bak_v1`; v1 audio in `audio/v1/`; replaced drawings in `gen/v1_replaced/`.
- `technique.md`: the technique sheet every grappling drawing was judged against.
- `qc/candidates_rnc.jpg`, `qc/candidates_backtake.jpg`, `qc/candidates_armdrag.jpg`: every candidate, labelled, picks in green. All candidates are kept in `gen/cand/`.
- `audio/scene4.wav`, `audio/scene4.sfx_dialogue.wav` (music-free stem), `audio/scene4.music.wav`, `audio/scene4.report.json`.
- `qc/v2fin_*.jpg`: contact sheets cut from the final file.

## Technique (short form; the full sheet is technique.md)

- Arm drag: level change first (knees bend, head below his arm), two hands on one arm (wrist and triceps), pull it across and step behind.
- Back: seatbelt, Logan's right arm over 大山's right shoulder, left arm under the left armpit, hands locked on the chest, hooks in and NOT crossed, Logan's head on 大山's LEFT.
- Rear naked choke: right arm strangles with the elbow under the chin on the centre line; right hand on his own left biceps; left forearm folded HORIZONTAL behind the head, hand flat on the back of the skull, fingers pointing ACROSS toward 大山's right ear, never up; Logan's head tight on 大山's left. Defence drawn: chin tuck and two hands on the forearm.

## Picks, and where each still falls short

| Hold | Pick | Why | Still wrong |
|---|---|---|---|
| Arm drag | C | Only one with a real level change and two hands on one arm | The chalk puff is on the wrong hand; Logan ends beside him more than behind him |
| Back take, main | D | Seatbelt reads (over/under), hooks in and uncrossed, head on the correct side | The seatbelt sits low and wide on the chest |
| Back take, climb beat | C | Shows the climb from behind | Logan's hands are hidden |
| Back take, struggle beat | B | Same hold, 大山 fighting the hands | Close to D, so it reads as a held pose with a shake |
| Choke, wide lock | C | Elbow under the chin, two-on-one defence, hooks visible | The support hand is only a fingertip glimpse behind the ear |
| Choke, front close | G | Elbow V on the centre line under the chin | Support hand is four fingertips behind 大山's right ear; the grip on his own biceps is partly covered by 大山's hand |
| Choke, side | J (replaced H) | Support hand lies horizontal at ear height, fingers pointing across to the near ear, Logan's forehead pressed on the back of it | The fingertips overlap the ear instead of stopping behind it; the wrist runs into the black of the other sleeve so the second forearm is not separately readable; the nosebleed is hidden |

How the support hand is drawn in each choke shot of the final cut:

- Lock, wide (30.1 s, C): a small glimpse of fingertips behind 大山's right ear. Not upright, but too small to teach anything.
- Front close and front squeeze (31.6 s and 42.1 s, G): four fingertips stacked behind his right ear, which is what a flat hand arriving across from the other side looks like from the front. No palm or forearm visible.
- Side and side squeeze (33.4 s and 43.2 s, J): hand horizontal, back of the hand to camera, four fingers side by side pointing to the right of the picture onto the near ear, forehead on the hand. This replaces H's upright hand.
- Knees (45.1 s, knees_B, replaces v1 `knees.png`): v1 had both hands clasped at the collar (no figure-four at all). Now the arm is a V under the chin, Logan's hand grips his own sleeve, and fingertips show behind 大山's right ear.
- 大山's face close-ups, the hands insert, the fall and the wide shot show no support hand.

Mannequin: `poseref/scripts/poses.py` `_rnc2` now puts the support elbow out to Logan's left and the forearm level behind the head with the hand pointing across. On the mannequin the bar sits at nape height, a little lower than the sheet asks. Mannequin renders were attached as pose references for candidates rnc_D, rnc_E/E2, drag_B and back_D (back_D is the main back-take pick); the other picks came from text and edits of earlier tries. No photo of a real person was sent to the image model or saved in the repo.

## Intensity

- Shots: 17 in 49.1 s before; 34 in 54.9 s now. Fight section (windup to the wide shot): 12 shots averaging about 2.96 s before; 29 shots averaging 1.44 s now.
- New drawings: duck under the slap, 大山's eyes, climb, hooks insert, grip insert, stagger, feet, run-up to the pillar, Logan gritting through the slam, hand fight, arm sliding under the chin, wide lock, front lock, side lock.
- The choke is now a sequence: hand fight, arm slides under the chin with the forehead pulled back, lock, squeeze.
- Code effects: two-frame whip blurs on the duck and drag, black-and-white impact frames on the back take, the pillar, the lock and the fall, radial burst on the pillar, camera shake, speed bands in the run, concrete chips and dust, a zoom pulse on the squeezes. Whole-frame moves and rigid cutouts only; no warps.
- Cards stay up across cuts: 拿背 2.55 s, 裸绞 3.05 s. Counter second row up 2.9 s.
- Sound: percussion from the first exchange, accelerating into the duck, full drive with brass hits through drag, back take and stagger, dead stop on the pillar, half-time build through the hand fight, drive a tone higher on the lock, one dying low note under 大山's line, nothing under Logan's line, soft theme after. Added effort sounds (synthesised, no voice text), cloth, shoe squeaks, heavy steps, body and pillar impacts, heartbeat.

## Departures

- Opening insert uses scene 3's crushed disc as a cutout on this scene's floor (`gen/disc_v2.png`).
- The knees drawing was replaced so the grip matches the lock.
- Script lines, cards and the counter are unchanged.

## Weak spots

- Side choke J: see the table. It answers the note about the hand's direction but is not a clean textbook picture.
- Run-up to the pillar: he still reads a little as walking forward rather than driving backwards.
- 大山's eyes insert: pupils slightly walleyed; the drawing came with baked letterbox bars, so it is framed inside them.
- Arm-slide drawing: a brown fur-like patch at 大山's shoulder on the right (Logan's hair, badly placed).
- Opening disc is soft (enlarged cutout).
- Stagger and main back take are near-identical drawings.
- Front squeeze and side squeeze reuse the lock drawings with a red flush and a zoom pulse.
- Logan's bruise and nosebleed are hidden in the side choke; the left-cheek handprint is hidden wherever his left cheek is against 大山.

## Sound (measured; I cannot hear)

Integrated -16.1 LUFS, true peak -1.8 dBFS, loudness range 9.3 LU. Dialogue and effects over music at each line: line 1 24.8 dB, 大山's line 25.1 dB, Logan's last line has no music under it. Speech-to-text on the music-free stem: line 1 correct except "Siyu" heard as "seal"; 我 / 不 / 认 heard (认 as its homophone 任); "认输 这次我听懂了" correct.

Listen for: whether the drums feel driving or just busy from 9 s to 24 s; the dead stop at the pillar hit (24.0 s); whether the synthesised grunts sound like effort or like noise bursts; the heartbeat between 大山's syllables (35.3 to 38.1 s); the silence under "认输？这次我听懂了" (38.7 s); whether the music re-entry at the counter feels like a release; the body fall at 47.3 s.

## Image spend

v2: US$2.758 logged of the US$4.50 cap, 28 paid calls (one more was refused by the input filter at no charge). One call for candidate J hung for over 20 minutes and was killed and re-sent; if the service billed the hung call it is not in the log (about US$0.10 at most).

## Rebuild

`scripts/mkjobs_v2.py <name> <keys>` then `scripts/img.py scripts/jobs_<name>.json` for drawings; `scripts/audio.py` for sound; `scripts/full_v2.sh <tag>` renders under the shared lock, muxes, burns captions and writes the `qc/v2fin_*` sheets.
