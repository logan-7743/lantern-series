# Ep 2 · Scene 3 "Rex at the door" — review notes

- `scene3.mp4` — captions burned in (gold target words), 1920x1080, 24 fps, H.264 + AAC, 93.47 s, about -16 LUFS
- `scene3.clean.mp4` — same picture and sound, no captions
- `scene3.subs.json` — 23 caption cues (Ep 1 format, `en_audio` flag on the English lines)
- `audio/scene3.wav` (final mix), `audio/scene3.sfx_dialogue.wav` (music-free stem), `audio/scene3.music.wav`, `audio/scene3.music_unducked.wav`, `audio/scene3.report.json`
- `gen/` keys, `gen/crops` + `gen/layers` mouth patches, `gen/rejected/`, `gen/spend.log`
- `scripts/` everything needed to rebuild, `prompts/` the exact image prompts, `qc/` contact sheets

Nobody has listened to the audio or watched the film at speed. Everything below was checked from extracted frames, speech-to-text and pitch traces only.

## Shot list

| # | In (s) | Shot | Script line | Drawing |
|---|---|---|---|---|
| 1 | 0.00 | Hallway, Logan trudges up; noodle on the cap, backpack with the puck glowing | 1 | hall_walk |
| 2 | 3.60 | He stops; the noodle slides off the cap and drops | 2 | hall_stop |
| 3 | 5.50 | Silhouette leaning by the door | 2 | rex_sil |
| 4 | 7.90 | Rex, arms open; name card | 3 | rex_arms |
| 5 | 11.47 | Logan, sweat drop | 4 | hall_stop (closer; shots 3-4 between) |
| 6 | 14.05 | Rex jingles the key ring | 5 | rex_keys |
| 7 | 17.24 | Rex points at the cap | 6 (first half) | rex_point |
| 8 | 18.58 | Logan's hand on the cap brim | 6 (second half, off-screen) + 7 | cap_touch |
| 9 | 22.63 | Apartment: Rex lifts the sealed envelope, Logan in the doorway | 8 | apt_in |
| 10 | 25.23 | Insert: the envelope torn open | 8 | rex_tear |
| 11 | 27.43 | Rex sits in the desk chair (squeak) | 9 | rex_sit |
| 12 | 30.24 | Insert: Logan's hand sets the puck on the desk | added | puck_set |
| 13 | 31.64 | Rex, "I buy Lantern. All of it." | 10 | rex_sit (closer; insert between) |
| 14 | 33.68 | Insert: Rex's finger taps the puck | 10 (rest, off-screen) | puck_tap |
| 15 | 37.10 | Insert: the slip slid across the desk | 11 | cheque_slide |
| 16 | 38.60 | The cheque, drawn in code: ¥8,888 | 11 | code |
| 17 | 41.60 | Rex thumbs up, bad Chinese | 12 | rex_thumb |
| 18 | 43.55 | Logan, unimpressed | 12 (tail) | logan_flat |
| 19 | 45.81 | Logan corrects him, finger up, sparkle | 13 | logan_correct |
| 20 | 48.10 | Rex blank; cards 八千八 / 吉利 | 13 (repeat, off-screen) | rex_blank |
| 21 | 50.74 | Logan stares at the cheque | 14 | logan_cheque |
| 22 | 54.73 | Rex, "AND a hat." | 15 | rex_and |
| 23 | 56.53 | Lantern scan of Rex; HUD 预测：先笑 • 然后威胁 • 97% | 16 | rex_scan |
| 24 | 60.53 | Phone rings on the desk: 刘丝雨 | 17 | phone_desk + code screen |
| 25 | 62.43 | Logan, eyes on Rex (answer tap heard) | 17 | logan_flat |
| 26 | 63.68 | Phone: 刘丝雨 · 通话中 · 免提 | 18 | phone_desk |
| 27 | 66.27 | Logan, "他想买我们的公司。" | 19 | logan_flat |
| 28 | 68.47 | Logan points, "我……我不买！" | 19 | logan_point |
| 29 | 70.67 | Phone; card 卖 ✓ / 买 ✗ | 20 | phone_desk |
| 30 | 73.69 | Logan, same pose, "不卖！" | 21 | logan_point (closer; phone between) |
| 31 | 75.53 | Rex stands, grin gone; one slow push-in; HUD 威胁 ✓ at 79.25 | 22 | rex_cold |
| 32 | 80.47 | Rex in the doorway, back to camera | 23 | rex_door |
| 33 | 82.58 | The two spies peek round the corner | 23 | spies |
| 34 | 85.18 | Phone next to the cheque | 24 | phone_desk |
| 35 | 87.75 | Logan, cap off, looking at it | 25 | logan_capoff |
| 36 | 90.19 | The cap in his hands; HUD 预测：麻烦 • 100%; card 麻烦; hard cut at 93.47 | 25 | cap_pov |

On-screen time of the cards: Rex name card 3.0 s, 八千八 / 吉利 3.3 s, HUD 97% 2.9 s, 卖/买 3.6 s, 威胁 ✓ 2.7 s, HUD 100% 3.1 s, 麻烦 2.7 s.
Longest held framings: 4.0 s (shots 8, 21, 23). Shot 31 is 4.9 s but the camera pushes in the whole time.

## Voices

- Rex: `en-US-Davis:DragonHDLatestNeural`, slowed 8-14 %, pitched down 6 % (the Ep 1 "神秘老板" chain).
- Logan: `en-US-BrianMultilingualNeural` (Chinese spans 7 % slower).
- 丝雨: `zh-CN-XiaochenNeural`, through a phone-speaker filter, lines 18, 20, 24 only.

Speech-to-text on every line, cut from the music-free stem of the final mix (Azure, plus whisper where noted):

| Line | Heard as | Verdict |
|---|---|---|
| 3 | Logan. Big fan. Big fan. | ok |
| 4 | How did you get in my building? | ok |
| 5 | I own the building, bought it this morning. | ok |
| 6 | You're wearing my hat, but you didn't open my envelope. | ok |
| 7 | This is your hat. | ok |
| 9 | Here's what I'm going to do for you. | ok |
| 10 | I buy a Lantern. All of it. The model, the weights, the little lamp. | ok ("a Lantern") |
| 12 | "BA chin BA. Very chilly." | wrong on purpose; listen that it is funny, not just garbled |
| 13 | 是八千八。 then 八千八。 | ok |
| 14 | 8008, that's like $1200. | ok |
| 15 | Azure "And ahead." / whisper "And a hat." | borderline, listen |
| 18 (phone) | 你打开了吗？里面是什么？ | ok |
| 19 | 他想买我们的公司。 / 我，我不买。 | ok |
| 20 (phone) | Azure 士不卖四生 / whisper 是不卖刺生 | 不卖 clear; 四声 heard as homophones |
| 21 | 不卖。 | ok |
| 22 | Everybody sells, kid. You've got till Friday. | ok |
| 23 | Keep the hat. | ok |
| 24 (phone) | 守人，谁在你家？ | ok (name homophone) |
| 25 | 思雨，我觉得我们有麻烦了。 | ok (name homophone) |

买 against 卖, pitch traces of the dry voice files: line 19 "不买": 不 high (about 180-200 Hz), 买 drops to a long low plateau (about 82-93 Hz) = low third tone. Line 21 "不卖": 卖 rises to a peak then falls sharply (135 → 197 → 94 Hz) = fourth tone. Line 20 (丝雨) 卖 202 → 235 → 163 Hz. Text and contour agree; no human ear has confirmed it.

Line 13: the second "bā qiān bā" kept coming out with falling tones when synthesised syllable by syllable, so it is a separate file synthesised as "八千八八" at -30 % and cut before the fourth syllable. First two syllables level (153-175 Hz); the third sags a little (155 → 139 Hz).

## Sound

Mix -16.0 LUFS, peak -1.2 dBFS. Music at least 16.8 dB under every line (target was 12). Music-free stem saved. Cues: corridor drone, a swaggering low Rex riff (twice), a small ta-da on the cheque, a small proud sting after line 13, a sneaking cue under the scan and the call, the Rex riff darkened under the threat, tension to the hard cut. Effects: tube buzz that sputters with the flicker, footsteps, noodle plop, keys, door latch, envelope tear, chair squeak (twice), three taps on the puck, paper slide, scan sweep, ringtone, a small wrong-answer buzz after line 12 and after 不买, HUD ticks, two heartbeats before the cut.

## Continuity checked on the frames

- Logan: black hoodie, grey cap, glasses, black eye on his left, bandage on the left cheek in every shot; cap on until shot 35; backpack strap in shots 1, 2, 5.
- Envelope: sealed in shot 9, torn from shot 10 on. GFC is drawn on the wax seal in code wherever the seal shows.
- Puck: glowing in the backpack in shot 1, set on the desk in shot 12, on the desk afterwards.
- Cheque: slid in shot 15, on the desk beside the phone in shots 24, 26, 29, 34.
- Rex: signet ring on his right hand in every shot where the hand shows. Seated in the desk chair from shot 11 to shot 23; standing from shot 31.
- Mouth patches: one mouth in every open frame (13 patches, compared closed against open in `qc/ps_*.jpg`).

## Departures from the script

1. The noodle is a small code-drawn sprite; it slides off the cap and drops when he stops (shot 2), so later drawings do not have to carry it.
2. Shot 12 (Logan's hand setting the puck down) is added, to show the puck leaving the backpack before Rex taps it.
3. Line 6's second half, most of line 10, the repeat in line 13 and the tail of line 12 play over inserts or the other character's face.
4. Line 13 is two sound files; the repeat is the truncated "八千八八" described above. Line 19 is two files.
5. The cheque close-up is a full-frame code-drawn card (invented GFC cheque, ¥8,888, no bank name). In the slide insert the slip is face down.
6. Line 15: Rex's mouth is drawn open and held; no mouth flaps on that shot.
7. Line 17: the answer is a cut to Logan's face with the tap heard; no drawing of his hand on the phone.
8. Line 22: one continuous push-in instead of two shots, because both halves use the same drawing.
9. Line 23: the spies only peek round the corner behind Rex; they are not shown falling in behind him.
10. Caption for line 12 shows "(bā qiān bā?)" as the pinyin.
11. Rex's suit is very dark navy-black, as in Ep 1 scene 6.

## Known weak spots

- Shot 9: Rex's head is cut off by the top of the frame (only the grin shows), and Logan in the doorway is small with no visible backpack.
- Shot 10: framed tight to crop out a ribbed lamp-like object at the top left of the drawing that could be mistaken for the puck.
- Shot 14: the puck has a cable in this drawing only.
- Shot 22: the ring was on the wrong (pointing) hand; removed with a masked edit. The mouth does not move.
- Shot 20: Rex's eyes show slightly above the slipped sunglasses.
- Shots 2 and 5: Logan's closed mouth is slightly parted with teeth; the open patch has a pale rim.
- Shot 23: the HUD box touches Rex's left cheek.
- Shot 21: the two word cards stay 0.75 s over the next shot and touch the edge of Logan's cap.
- Shot 29: the 卖/买 card's lower edge touches the top of the cheque.
- `qc_resid.py` was not run: nothing in the scene moves except camera moves, mouth patches and opaque code sprites (noodle, cards, scan lines); there are no warps.
- Both characters are drawn against the same wall of the room (desk lamp left, window right), so the room's geography is loose.
- Line 15 "AND a hat" and line 20 "四声" are the two least clear readings.

## Image spend

42 calls, all medium quality, $3.544 of the $5.00 allowance (per `gen/spend.log`, scene tag e2s3). No call was refused.

| Key | USD | Key | USD | Key | USD |
|---|---|---|---|---|---|
| rex_arms | 0.088 | rex_sil | 0.088 | rex_door | 0.088 |
| hall_walk | 0.090 | spies | 0.088 | rex_scan | 0.072 |
| rex_tear | 0.072 | rex_sit | 0.088 | puck_set | 0.082 |
| hall_stop | 0.089 | cap_touch | 0.089 | logan_flat | 0.089 |
| rex_point (v1, rejected) | 0.088 | rex_keys | 0.088 | rex_thumb | 0.088 |
| logan_correct | 0.089 | logan_point | 0.089 | rex_and | 0.088 |
| logan_cheque | 0.089 | cheque_slide | 0.072 | logan_capoff | 0.089 |
| phone_desk | 0.072 | cap_pov | 0.071 | apt_in | 0.106 |
| rex_cold | 0.088 | rex_point (v2) | 0.088 | rex_blank | 0.088 |
| puck_tap | 0.082 | 13 mouth patches | 13 x 0.082 | ring removal (andring) | 0.081 |

rex_point v1 was rejected (a second capped figure in the foreground and the ring on the wrong hand); it is in `gen/rejected/`.
Only drawings went to the image service as references: `ep01/scene6/gen/rex_face.png`, `rex_screens.png`, `apt_desk.png`, `apt_door.png`, `ep01/gen/prop_lantern.png`, `ep02/ref/logan_ep02_outfit.png`, `ep02/scene1/gen/env_cu.png` (read only), and this scene's own keys. No photographs.

## Files touched outside this scene

An early run of my job-list script wrote into `ep02/scene1` by mistake: it overwrote `ep02/scene1/scripts/jobs_a.json` and `ep02/scene1/prompts/logan_flat.txt`, and added 27 prompt files to `ep02/scene1/prompts/`. I deleted the 27 added files and regenerated the two overwritten ones from scene 1's own scripts (`mkjobs2.py` job list, 5 jobs, same byte size as before; `logan_flat.txt` from scene 1's `mkjobs.py` prompt). No image was generated into scene 1. The two regenerated files are not guaranteed byte-identical to the originals; whoever owns scene 1 should check them. Nothing in `ep02/ref` was changed.

## How it was built

`tts.mjs` → `prep_audio.py` → `times.py` → `mkjobs3.py` + `img.py` → `prep_crops.py`, `mkjobs3.py <patch keys>`, `img.py`, `prep_patches.py` → `audio.py` → `subs.py` → `render.py` → `captions.py` → `qc_frames.py`.

---

## v3 pass (Dec 27)

Script revision DRAFT v3 applied to the built scene. Nobody has listened to it or watched it at speed; everything below is from extracted frames (`qc/v3_0.jpg` … `qc/v3_23.jpg`, 208 frames, all looked at), speech-to-text and loudness measurement.

- `scene3.mp4` / `scene3.clean.mp4`: 116.42 s (was 93.47 s), 1920x1080, 24 fps, video and audio streams the same length (116.42 / 116.45 s). `scene3.subs.json`: 29 cues, targets now include 完蛋.
- Previous version kept as `scene3.v2.mp4`, `scene3.v2.clean.mp4`, `scene3.v2.subs.json`. Replaced voice files and the v2 mix are in `audio/v2_replaced/`. Edited scripts have `*.bak_v2` copies.
- Mix: -16.1 LUFS, true peak -1.3 dBTP (wav), music at least 18.1 dB under every line.

### What changed (times in the new file)

| Line | Time (s) | Change | Picture |
|---|---|---|---|
| 4 | 12.0-14.1 | "…How the hell did you get in my building?" | hall_stop, as before |
| 5 | 14.8-20.0 | "I own the building. Bought it this morning. Your landlord cried. I liked that." | keys (14.5) → Logan, hall_stop, on "Your landlord cried" (17.4) → Rex closer with the key ring on "I liked that" (19.2), keys jingle after |
| 14 | 54.8-59.7 | "Eight thousand eight… that's twelve hundred bucks. My laptop cost more than that." | logan_cheque (54.3) → logan_flat, looking up at Rex, on "My laptop…" (57.7) |
| 15a new | 61.5-69.2 | "Kid, you beat a guy named A-Biao in a gym that smells like feet. Twelve hundred bucks is more than your ass is worth." | "Kid," over the end of the pointing shot → Rex in the chair, slow push-in (62.3) → Logan's face over the cheque (66.2) |
| 22 | 89.5-96.5 | "Everybody sells, kid. The smart ones do it while they've still got all ten fingers. You've got till Friday." | rex_cold push-in (88.9) → Logan's pointing hand on "while they've still got all ten fingers" (92.6) → rex_cold closer (94.9). HUD 威胁 ✓ pops at "all ten" (93.7), up 2.7 s |
| 23 | 101.6-104.0 | gesture added | NEW drawing `gen/spies_gesture.png`: 胖哥's thumb at his throat, 瘦哥's hand clamped on his arm; hard cut after the existing peek shot; slap sound and a frame jolt at 102.5 |
| 25a new | 112.6-114.9 | 丝雨 (phone filter): 那不叫麻烦。那叫完蛋了。 | phone next to the cheque (112.2); CARD 完蛋 wándàn = done for, screwed from 113.85 to the hard cut at 116.42 (2.6 s) |

Everything else (drawings, voices, order of beats, other cards) is as built; later shots moved by the added time. Longest held framings: phone at the end 4.2 s (meter and card moving), cap touch 4.0 s, scan 4.0 s, Rex in the chair 3.9 s (push-in), Logan's face under the insult 3.75 s.

### Voices

Same cast entries (Rex `en-US-Davis:DragonHDLatestNeural` with the same pitch-down, Logan `en-US-BrianMultilingualNeural`, 丝雨 `zh-CN-XiaochenNeural` through the speaker filter). Regenerated: 04, 05, 14, 22. New: 15a, 25a.

"A-Biao": the voice read "A-Biao" as the letter A plus "bee-oh" (speech-to-text: "A.B.L."). Six spellings were tested by viseme sequence; "Ah-Biao" gave ah + b + short ee + ow with no odd pause, so that is what is sent to the voice. The caption still says A-Biao / 阿彪.

Speech-to-text of every line, cut from the music-free stem of the new mix (Azure):

| Line | Heard as | Verdict |
|---|---|---|
| 4 | How the hell did you get in my building? | ok |
| 5 | I own the building, bought it this morning. Your landlord cried. I like that. | "liked" heard as "like" (the d runs into "that"); listen |
| 14 | 8008 that's 1200 bucks. My laptop cost more than that. | ok |
| 15a | Kid, you beat a guy named Abya in a gym that smells like feet. 1200 bucks is more than your ***** worth. | name: listen. Azure masks "ass is"; whisper on the raw file heard "Ah Bio … more than your ass is worth" |
| 22 | Everybody sells, kid. The smart ones do it while they've still got all 10 fingers you've got till Friday. | ok |
| 25a | 那不叫麻烦，那叫完蛋了。 | ok |
| unchanged lines | same results as the v2 table above (3, 6, 7, 9, 10, 12, 13, 13b, 15 "And ahead", 18, 19, 19b, 20 "士不卖次生", 21, 23, 24, 25) | as before |

### Sound

Added: a low hit on the cut to the pointing hand, a soft gloom note when the insult lands on Logan, whoosh + slap + small boing for the gesture, card pop + small buzz for 完蛋, heartbeats moved to just before 25a and before the cut. Corridor tube flicker list extended to cover the longer corridor section. The envelope-tear effect was turned down (0.32 → 0.2) because it alone pushed the true peak to -0.1 dBTP in the longer mix. No music under 15a (as under 14 and 15 before).

### Checks on the frames

- New drawing, counted at full size: 胖哥 two arms (one at his throat, one hanging), 瘦哥 two arms (one on 胖哥's arm, one hanging), five fingers where hands show, navy overalls, grey t-shirts, headsets, rolled sleeves as in the Ep 1 reference; Rex small, from behind, far down the corridor. No text in it.
- Mouths: every speaking shot uses a patch that already existed (keys_open, flat_open, sit_open, cold_open); one mouth in each open frame.
- Logan: cap, glasses, black eye and bandage on his left in every reused shot. Rex's whole head is in frame in the three rex_cold / rex_sit reframings (the first previews cut it off; fixed before rendering).
- Cards: 完蛋 card 2.6 s, clear of the phone and the cheque (it covers part of the lamp). HUD 威胁 ✓ moved from top right to top left so it does not sit on Logan's face in the pointing-hand shot; the last Rex shot is framed with him right of centre so it clears his head too.
- Numbers: ¥8,888, "eight thousand eight", "twelve hundred bucks" (lines 14 and 15a), 八千八 agree in voice, captions, card and cheque.

### Departures from the script (v3)

1. Line 15a: "Kid," is spoken over the last half second of the pointing shot (mouth drawn open there), then the cut to Rex in the chair, so the chair shot stays under 4 s.
2. Line 14: the laptop sentence is on a different existing drawing of Logan (looking up at Rex) instead of staying on the cheque shot.
3. Line 22: the fingers sentence is split, first half on Rex, "while they've still got all ten fingers" over Logan's own pointing hand. HUD tick moved to the left side.
4. Line 23: the gesture is a held drawing with the hand already on the arm; the slap is sound, a jolt and impact marks, not two drawings. The spies are still not shown falling in behind Rex.
5. Voice text spells the name "Ah-Biao"; breaks added between sentences.

### Weak spots

- 101.6-104.0: in the new drawing 胖哥's head faces the camera but his eyes look to the side, not straight at Logan; the two are drawn larger and more detailed than in the peek shot before it, and Rex has jumped from the foreground to far down the corridor across the cut.
- 62.3-66.2: Rex's talking mouth in the chair is the existing big-grin patch; it reads as amused rather than contemptuous.
- 19.2-20.8 and 94.9-97.2: a return to the same drawing as two shots earlier at a closer framing (another shot sits between them each time).
- 66.2-69.9: Logan does not react during the insult; it is a held drawing with a slow push-in.
- 112.2-116.4: the last phone shot is 4.2 s.
- Line 5 "I liked that" and the name in 15a are the two readings to check by ear.

### Image spend (v3)

1 call, medium, $0.090 of the $1.00 allowance (`gen/spend.log`, `spies_gesture_try1.png`; the first try was used, copied to `gen/spies_gesture.png`). Scene total $3.633. References sent: `ep01/scene3/gen/v_int.png` and this scene's `gen/spies.png` (drawings only). `img.py` cap lowered to 4.54.

### Rebuild

`tts.mjs 04 05 14 15a 22 25a` → `prep_audio.py` → `audio.py audio/scene3.wav` → `subs.py scene3.subs.json` → `render.py scene3.clean.mp4` → `captions.py` → mux `audio/scene3.wav` into the clean file → `qc_frames.py scene3.mp4 v3`. Python is still the temp venv noted in scene 1's review. `captions.py` and `qc_frames.py` now use this session's scratch folder. If `gen/spies_gesture.png` is removed, `times.py` drops the gesture shot and the scene rebuilds without it.

Not done: no new rule was added to `ep01/qc-lessons.md` (outside this scene's folder).

---

## v4 hat fix (Dec 27)

Owner's note: he did not understand the line where Rex says the cap is his hat. The scene never reminded the viewer that the cap arrived on the doormat with the envelope at the end of Episode 1. Script rows 6, 7 and 7a ([v4]) are now built. Nobody has listened to it or watched it at speed; everything below is from extracted frames (`qc/v4_0.jpg` … `v4_6.jpg`, 56 frames of 19.2-39.1 s, and `qc/v4_whole_0.jpg` … `_3.jpg`, 49 frames across the scene, all looked at), speech-to-text and loudness measurement.

- `scene3.mp4` / `scene3.clean.mp4`: 124.67 s (was 116.42 s), 1920x1080, 24 fps, video 124.67 s and audio 124.65 s. `scene3.subs.json`: 31 cues.
- Previous version kept as `scene3.v3.mp4`, `scene3.v3.clean.mp4`, `scene3.v3.subs.json` (the `.v2` files are untouched). Replaced voice files and the v3 mix are in `audio/v3_replaced/`; voice takes that were tried and not used are in `audio/v4_tries/`. Edited scripts have `*.bak_v3` copies (`times.py`, `render.py`, `audio.py`, `subs.py`, `prep_audio.py`, `lines.src.json`, `qc_frames.py`).
- Mix: -16.1 LUFS, true peak -2.9 dBTP (mp4), music at least 18.2 dB under every line (19.2 / 24.9 / 21.0 dB under lines 6 / 7 / 7a).

### What changed (times in the new file)

| Time (s) | Line | Picture |
|---|---|---|
| 20.80-21.85 | 6, Rex: "That hat?" (spoken 21.15-21.65) | `rex_point`, Rex pointing, as before |
| 21.85-22.85 | (the pause in his line) | NEW framing: close on the grey cap on Logan's head, from `hall_stop` |
| 22.85-25.52 | 6: "I left it on your doormat. With the envelope." | FLASH INSERT, 2.67 s: Episode 1's doormat drawing (`gen/mat_insert_ep01.png`, copied from `ep01/scene6/gen/mat_insert.png`), black-and-white with the envelope kept pale gold, GFC on the seal in code, white flash in (4 frames) and out (2 frames, plus 2 on the next shot), slow push-in. CARD 昨晚 / Last night, on screen 22.93-25.52 (2.6 s) |
| 25.52-28.06 | 6: "You wore the free hat and skipped the letter." | `rex_point` again, the push-in carried on from where it stopped |
| 28.06-30.54 | 7, Logan: "…I thought it was a free hat." (spoken 28.76-30.19) | `cap_touch`, his hand at the cap brim, existing mouth patch |
| 30.54-34.40 | 7a NEW, Rex: "Kid. There's no such thing as a free hat." (spoken 30.84-33.65) | `rex_arms` (arms wide), existing mouth patch, slow push-in |

Everything after 34.40 is the v3 build moved 8.25 s later; no other shot, line, card or drawing changed. The corridor light flicker list was extended to cover the longer corridor section and skips the flashback. Longest held framings are unchanged from v3 (last phone shot 4.2 s, scan 4.0 s); the longest new one is Rex's arms-wide shot, 3.86 s with a push-in.

### Voices

Same cast entries. Line 6 Rex `en-US-Davis:DragonHDLatestNeural` at -14 % (was -10 %; still inside his 8-14 % range), line 7 Logan `en-US-BrianMultilingualNeural`, line 7a Rex at -14 %. Same pitch-down chain for Rex in the mix.

- "That hat?" on its own (0.6 s) could not be recognised by speech-to-text in any of five takes ("The hat.", "Eh-heh.", "Bye-bye", "That's it"). It is therefore generated as the first sentence of one continuous line 6, where it transcribes correctly; the 1.3 s pause after it is the voice's own, kept whole, and the other pauses are trimmed to 0.32 s.
- 7a at -10 % was heard as "a freehead"; at -14 % it is heard as "a free hat". The -14 % take is used.
- Azure speech-to-text stopped answering during this pass (the shared key; one reply in 26 tries), so the read-back is whisper large-v3-turbo only.

Read-back from the audio of the final `scene3.mp4`, 20.6-34.2 s:

| Line | Heard as | Verdict |
|---|---|---|
| 6 | That hat? / I left it on your doormat with the envelope. / You wore the free hat and skipped the letter. | ok |
| 7 | I thought it was a free hat. | ok |
| 7a | Kid, there's no such thing as a free hat. | ok |
| 5 and 9 (neighbours, from the music-free stem) | I own the building. Bought it this morning. Your landlord cried. I like that. / Here's what I'm going to do for you. | as in v3 |

### Sound

Added: a small tick on the close shot of the cap; a whoosh and three soft chime notes into the flashback, a quiet low bell under it, a card pop, a whoosh out; the corridor hum drops by three quarters during the insert; a whoosh as Rex opens his arms. The Rex riff carries on under the whole corridor section, ducked under the lines as before. No voice text contains a sound word.

### Checks on the frames

- The cap in Episode 1's doormat drawing is RED (it has been grey since Episode 2 scene 1, where it was recoloured in code). The flashback grade is colour only, no geometry: the cap's red is mapped to the mid grey of the cap Logan is wearing, the rest is black-and-white, the envelope keeps 60 % of its gold inside its own outline. No red is left at the cap's edge (first preview showed a sliver; fixed before rendering).
- Flash frames looked at one by one: 1 near-white frame, then 3 clearing frames going in; 2 rising frames going out and 2 fading frames on the Rex shot. No strobe run.
- Card 昨晚 is top left over the door sill; it does not touch the envelope or the cap. The captions sit over the bare feet at the bottom of the drawing, clear of the envelope and the cap.
- Close shot of the cap: glasses, black eye on his left (viewer's right), bandage on the left cheek, backpack strap out of frame. It is a 1.9x reframing of a 1536-px drawing; it reads sharp at sheet size and at full size.
- Mouths: one mouth in every open frame of `rex_point`, `cap_touch` and `rex_arms` (patches that already existed).
- Rex arms-wide: both hands in frame, ring on his right hand; no name card on this use of the drawing.
- Prop state across the new cuts: cap on Logan's head in every corridor shot; the envelope is still sealed when Rex picks it up in the apartment at 34.4.

### Departures from the script (v4)

1. The flash insert is 2.67 s, not about 1.5 s. It covers "I left it on your doormat. With the envelope." so that the card 昨晚 stays up 2.6 s (the 2.5 s card rule) and the picture shows exactly the two things he names.
2. "That hat?" is on the existing drawing of Rex pointing; the close shot of the cap is the one-second pause after it. The script asks for the close shot only.
3. "You wore the free hat and skipped the letter." is on Rex (the pointing drawing again), and the hand-to-cap shot carries Logan's own line 7. Keeping the hand shot under both, as in v3, would have held it 4.9 s.
4. 7a is on the arms-wide drawing from Rex's entrance.
5. Rex's rate for lines 6 and 7a is -14 % instead of -10 %, for the two recognition problems above.
6. The doormat drawing shows Logan's bare toes at the bottom edge, as in Episode 1; they are under the caption band in the captioned file and visible in the clean file.

### Weak spots

- 21.15-21.65: "That hat?" is short and was only recognised in context. Listen.
- 21.85-22.85: the close shot of the cap is a held second with no sound but a tick; Logan does not react in it.
- 25.52-28.06: a return to the same Rex drawing as two shots earlier (the insert and the cap shot sit between). His mouth patch is the big grin.
- 22.85-25.52: the flashback cap is a different drawing of the cap (top view, flatter brim) and comes out slightly lighter than the cap on his head.
- 25.44-25.52: the caption for "You wore the free hat…" comes up two frames before the cut out of the flashback.
- 30.54-34.40: Rex's arms-wide shot is 3.86 s on one drawing (push-in, mouth moving).
- The Chinese caption for line 7 is the script's 我以为是送的 ("I thought it was a gift"); the English audio says "free hat".

### Lines to listen to

Line 6 "That hat?" (21.2 s) and the pause after it; line 6 as a whole for pace (21.2-27.8 s); line 7a "free hat" (33.0 s). The flashback whoosh and chime at 22.7-23.2 s and the whoosh out at 25.3 s, for level.

### Image spend (v4)

No image call. $0.00 of the $0.50 allowance; scene total still $3.633.

### Rebuild

`tts.mjs 06 07 07a` → `prep_audio.py` → `audio.py audio/scene3.wav` → `subs.py scene3.subs.json` → `render.py <video>` → mux `audio/scene3.wav` into the clean file → `captions.py`. The render was run under the shared `ep02/.render.lock`; log in `qc/render_v4.log`. If `gen/mat_insert_ep01.png` is missing, `render.py` stops at load.

Not done: no rule added to `ep01/qc-lessons.md` (outside this scene's folder). Suggested rule: when a prop arrives in one episode and pays off in the next, the payoff line names where it came from and a short flashback insert shows it.

---

## v5 call after Rex leaves (Dec 27)

Owner's note: "siyu calling while he is still there is too much going on. can you make it so that logan calls siyu after he leaves then they talk". Script rows 16 to 25a were reordered ([v5] rows) and are now built in that order: the scan, Logan turns Rex down himself in English, Rex threatens and leaves, the hallway shots, and only then Logan calls 丝雨. Nobody has listened to it or watched it at speed; everything below is from extracted frames (`qc/v5_0.jpg` … `v5_7.jpg`, 87 frames of 74.4-133.7 s: in, middle and out of every shot plus cards, HUD and screen states; `qc/v5_whole_0.jpg` … `_2.jpg`, 48 frames across the scene; all looked at), speech-to-text and level measurement.

- `scene3.mp4` / `scene3.clean.mp4`: 133.75 s (was 124.67 s), 1920x1080, 24 fps, audio 133.74 s. `scene3.subs.json`: 34 cues.
- Previous version kept as `scene3.v4.mp4`, `scene3.v4.clean.mp4`, `scene3.v4.subs.json` (the `.v2` and `.v3` files are untouched). Replaced voice files, both lines files and the v4 mix are in `audio/v4_replaced/`; takes tried and not used are in `audio/v5_tries/`. Edited scripts have `*.bak_v4` copies (`times.py`, `render.py`, `audio.py`, `subs.py`, `prep_audio.py`, `lines.src.json`; `qc_frames.py`, `captions.py`, `tts.mjs` were copied too but not edited).
- Nothing before 78.1 s changed: same drawings, voices, cards, sound and timing as v4.
- Mix: -16.1 LUFS, true peak -2.9 dBFS (mp4; -3.4 dBFS in the wav). Music at least 18.0 dB under every line that has music under it.

### What changed (times in the new file)

| Time (s) | Row | Line | Picture |
|---|---|---|---|
| 78.14-81.89 | 16 | (scan) | as built; HUD 预测：先笑 · 然后威胁 · 97% up from 79.29 to the cut (2.6 s) |
| 81.89-84.22 | 17 NEW | Logan (EN): "It's not for sale." (82.34-83.37), caption 不卖。 | `logan_flat`, the drawing used under the laptop line, same framing, existing mouth patch |
| 84.22-92.48 | 22 | Rex: "Everybody sells, kid. The smart ones do it while they've still got all ten fingers. You've got till Friday." (84.82-91.58) | three shots as before: `rex_cold` push-in → insert at 87.88 → `rex_cold` closer at 90.23. HUD 威胁 ✓ 88.86-91.56 (2.7 s). The insert is now Logan's two hands on the cheque (`logan_cheque`, close), not his pointing hand; see departures |
| 92.48-94.58 | 23 | Rex: "Keep the hat." (93.03-93.66) | `rex_door`, as built |
| 94.58-99.28 | 23 | (hallway) | `spies` peek, then `spies_gesture` with the slap at 97.78, as built. Last frames with Rex in them |
| 99.28-101.28 | 23a NEW | no voice | Logan alone: `logan_cheque`, close on his face looking down, hands and cheque out of frame. Door shuts (sound), paper set down |
| 101.28-104.39 | 23a NEW + 18 | 丝雨: 你打开了吗？里面是什么？ (103.38-105.31, existing audio) | the phone next to the cheque. Screen 刘丝雨 · 呼叫中 with counting dots 101.28-103.08 (one ringback tone 101.68-102.73), then 通话中 · 免提 with the call timer and voice meter from 103.08 when she picks up |
| 104.39-108.14 | 18 end, 19 | Logan: Rex Calloway刚才在我家。 (105.68-108.02, new audio) | `logan_flat`, wider framing; the second half of her question lands on his face, then he answers in the same shot |
| 108.14-110.29 | 19 | 他想买我们的公司。 (108.34-110.02, existing audio) | close on the ¥8,888 cheque on the desk (the `phone_desk` drawing, cheque printed again at screen size so the text is sharp) |
| 110.29-112.69 | 19 | 我说：我不买！ (110.49-112.29, new take) | `logan_point`, standing tall, arm out to the left of frame toward the door. Rex is not in this drawing. Buzzer after the wrong tone |
| 112.69-115.71 | 20 | 丝雨: 是"不卖"！四声！ (112.79-114.47, existing audio) | phone; CARD 卖 / 买 from 113.01, carried onto the next shot until 116.61 (3.6 s) |
| 115.71-117.40 | 21 | Logan: 不卖！ (116.06-116.53, existing audio) | `logan_point` close with focus lines, as built |
| 117.40-120.74 | 21 NEW | ……没事，我跟他说的是英文。 (117.70-120.29, new audio) | `logan_correct` (finger up, small smile; the drawing from his correction of Rex), existing mouth patch |
| 120.74-123.88 | 24 CHANGED | 丝雨: 等一下。Rex Calloway去你家了？！ (120.99-123.37, new audio) | phone next to the cheque |
| 123.88-129.59 | 25 | Logan: 丝雨……我觉得……我们有麻烦了。 (124.38-127.71) | cap off, then the cap in his hands; HUD 预测：麻烦 · 100% from 126.46, CARD 麻烦 from 126.89, both to 129.59; as built |
| 129.59-133.77 | 25a | 丝雨: 那不叫麻烦。那叫完蛋了。 (129.89-132.13) | phone; CARD 完蛋 131.17 to the hard cut (2.6 s); as built |

The old shots of the phone ringing while Rex sat there (incoming-call screen, Logan answering without looking away) are gone; `ui_call` is still in `render.py` but unused. Longest held framings in the changed stretch: last phone shot 4.18 s (as in v4), Logan's answer shot 3.75 s, the scan 3.75 s, `rex_cold` 3.66 s, the "没事" shot 3.34 s.

### Voices

Same cast entries and settings: Rex `en-US-Davis:DragonHDLatestNeural` with the same pitch-down, Logan `en-US-BrianMultilingualNeural` (Chinese at -7 %, the wrong-tone line at -18 % as before), 丝雨 `zh-CN-XiaochenNeural` at +4 % through the speaker filter. Not regenerated: 18, 19 (他想买我们的公司), 20, 21 (不卖！), 22, 23, 25, 25a. New: 17, 19a, 19b, 21b, 24.

- "Rex Calloway" inside Chinese lines: in Logan's line the name is its own English span (`[en]Rex Calloway[/en]刚才在我家。`). For 丝雨 two takes were made, with and without the English span; both read back as "Rex Calloway". The take with the span is used; the other is `audio/v5_tries/24_plain_no_en_span.mp3`.
- The wrong tone (row 19, 我说：我不买): one new take, `我说，<350 ms>我不买。` at -18 %, the same construction as the v2 take (`我<400 ms>我不买。`). Pitch of 买, 10 ms steps: 188 → 150 → 103 → 83 Hz, flat near 82 Hz for about 0.2 s, ending 90 Hz. The old take: 188 → 149 → 101 → 83, then 85-90. So the new 买 falls to the bottom of his range and stays low with a small rise at the end (a low third tone), as before. For comparison his correct 卖 in row 21 rises to 197 Hz and falls to 90 Hz in 0.3 s. Speech-to-text writes 买 for the first and 卖 (賣) for the second.
- No voice text contains a sound word.

Read-back of every line from row 17 on, cut from the music-free stem of the new mix (whisper large-v3-turbo; line 17 also by Azure):

| Row | Heard as | Verdict |
|---|---|---|
| 17 | It's not for sale. | ok (whisper drops "It's" if the clip starts right on the word; with half a second of lead-in both recognisers hear the whole line) |
| 22 | Everybody sells, kid. The smart ones do it while they've still got all ten fingers. You've got till Friday. | ok |
| 23 | Keep the hat. | ok |
| 18 | 你打开了吗里面是什么 | ok |
| 19 | Rex Calloway 刚才在我家 / 他想买我们的公司 / 我说我不买 | ok |
| 20 | 是不卖刺生 | "四声" misheard as before (v2: "次生"); unchanged audio |
| 21 | 不賣 / 没事,我跟他说的是英文 | ok |
| 24 | 等一下 Rex Calloway 去你家了 | ok |
| 25 | 思雨我觉得我们有麻烦了 | name written with another character, same sound; unchanged audio |
| 25a | 那不叫麻烦那叫完蛋了 | ok |

### Sound and music

- Tense material sits with Rex: the ticking pulse runs under the scan and "It's not for sale" (78.1-84.1), the dark version of Rex's riff under the threat and out of the door (84.3 to about 96.6, ringing out under the hallway shots), heartbeats at 91.5-92.7 (between "till Friday" and "Keep the hat") and 94.8-96.0 (the goons). The two heartbeats that used to sit before 25a and before the final cut are removed.
- From 99.28 the call is quieter: no music at all from the hallway shots until 丝雨 works out who was there (99.3-120.7), only room tone, the door shutting, a paper set-down, three key taps, one 450 Hz ringback tone, a click when she picks up, the open-line hiss, and the joke effects that were already there (buzzer, card pop, ding). From 120.74 a low pulse comes in under rows 24-25a and runs to the hard cut, 5 dB lower than the v4 ending cue and without its hit.
- Measured levels (RMS of the stems, same gain as the mix): music -38.5 dB under the threat and -35.8 dB under the exit; silent (no music stem) from 99.3 to 120.7; -46 dB under row 24, -39 dB under 25, -38 dB under 25a. Dialogue plus effects about -18 dB through the call.
- The incoming ringtone and answer click were removed with the old shots. No Rex voice after 93.66.

### Checks on the frames

- Rex on screen: last seen in the hallway drawings (his back in the foreground of the peek shot, small and far down the corridor in the gesture shot, to 99.28). Not in any frame after that; the pointing drawing shows only Logan and his room.
- Phone screen: 呼叫中 with one, two, three dots; speaker button already lit; at 103.08 the screen changes to 通话中 · 免提, timer 00:00, meter flat until she speaks. Timer reads 00:30 at the final cut, which matches 103.08 → 133.7. Small punctuation on the screens is drawn as shapes.
- Cheque state: on the desk in every shot after Rex leaves; the "alone" shot is framed above his hands so the cheque he was holding is not seen (the first preview showed its top edge; reframed). ¥8,888 and 捌仟捌佰捌拾捌元整 unchanged.
- Cap, glasses, black eye and bandage on his left in every reused Logan shot; cap on until row 25.
- Mouths: every speaking shot uses a patch that already existed (flat_open, lpoint_open, corr_open); one mouth in each open frame looked at.
- Captions clear of the phone, the cheque (it sits in the upper half of its close shot) and the cards.
- Cards and HUD panels: 97 % panel 2.6 s, 威胁 ✓ 2.7 s, 卖/买 3.6 s, 麻烦 2.7 s, 麻烦 100 % 3.1 s, 完蛋 2.6 s.

### Departures from the script (v5)

1. Row 22's middle shot ("while they've still got all ten fingers") was Logan's pointing hand. In the new order he has not stood up or pointed at anyone when Rex says it, so the insert is now his two hands holding the cheque (existing drawing, close). The pointing drawing is used only for his re-enactment on the phone.
2. Row 23a: "Logan alone at the desk" is a close shot of his face looking down (existing drawing), not a wide shot of him at the desk; no such drawing exists and no new drawing was made. He is not shown dialling; three key taps are heard and the next shot is the phone already calling.
3. Row 18: the second half of 丝雨's line ("里面是什么？") plays over Logan's face, so the phone shot stays near 3 s.
4. Row 19 is three shots: his face (Rex Calloway刚才在我家), the cheque (他想买我们的公司), the pointing drawing (我说：我不买). The script asks for the acting-out drawing only. Voice text has a comma and a 350 ms pause where the script has a colon.
5. Row 21: there is no shrug drawing. "没事，我跟他说的是英文" is on the finger-up drawing from his correction of Rex.
6. Row 24: voice text ends with one question mark; the caption has the script's ？！.
7. The ending music is quieter than "as built" (see Sound), following the note that the call should feel quieter.

### Weak spots

- 99.28-101.28: the "alone" beat is one held close-up with a slow push-in and three small sounds. It does not show the empty room or the door.
- 101.28-103.08: he is never seen picking up the phone or dialling.
- 87.88-90.23: the cheque in his hands is the blank back of the slip (as in the existing shot of him reading it); a sliver of his chin is at the top edge of the frame.
- 104.39-108.14 and 81.89-84.22 are the same drawing of Logan at two framings, as are the "alone" shot and the insult shot at 74.4; other shots sit between them each time.
- 117.40-120.74: the finger-up pose reads as pleased with himself, not as a shrug.
- 110.29-112.69: he points out of the left of frame; the doorway itself is not in the drawing.
- 108.14-110.29: the cheque close shot is a 2.4x enlargement of the desk drawing; the wood grain is soft, the cheque text is sharp.
- The caption for row 17 shows 不卖 before the 买/卖 joke is made.
- 129.59-133.77: last phone shot 4.18 s (unchanged).

### Lines to listen to

- 82.3 "It's not for sale." (new; short).
- 105.7 "Rex Calloway刚才在我家" and 121.9 "Rex Calloway去你家了": how each voice says the English name inside a Chinese line.
- 111.6-112.3 "我不买": the wrong tone must sound like 买 (low), and 116.1 "不卖！" like the correction.
- 117.7 "没事，我跟他说的是英文" (new).
- 101.7-103.1: the ringback tone and pick-up click, for level and whether it reads as an outgoing call.
- 99.3-120.7 as a whole: there is no music here; check it does not feel empty after the riff.

### Image spend (v5)

No image call. $0.00 of the $0.50 allowance; scene total still $3.633.

### Rebuild

`tts.mjs 17 19a 19b 21b 24` → `prep_audio.py` → `audio.py audio/scene3.wav` → `subs.py scene3.subs.json` → `render.py <video>` → mux `audio/scene3.wav` into the clean file → `captions.py`. Both full renders of this pass ran under the shared `ep02/.render.lock`; log in `qc/render_v5.log`.

Not done: no rule added to `ep01/qc-lessons.md` (outside this scene's folder). Suggested rule: when lines are reordered, check every insert that showed a pose left over from a line that has now moved (the pointing hand under Rex's threat).
