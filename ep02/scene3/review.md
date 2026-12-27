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
