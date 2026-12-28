# Scene 5 with Logan on ElevenLabs v4: TEST (Dec 28)

A copy of Episode 1 scene 5 (the fight) in which Logan's eight lines are re-voiced with ElevenLabs `eleven_v4`, stock voice Liam, stability 0.5, with acting tags. Every other voice, every drawing, the sound effects and the waltz sting are the same as in `../scene5/`. Nothing in `../scene5/` was changed.

**Free-tier ElevenLabs audio: for listening only. Do not publish these files or put them anywhere public.** (Audio and video are already ignored by the repo's `.gitignore`.)

I can't hear. Everything below was checked by transcription, pitch and loudness measurement, and by looking at frames.

## Files

| File | Length |
|---|---|
| `scene5_v4voice.mp4` (captions burned in) | 75.6 s (original scene 5: 71.1 s) |
| `scene5_v4voice.clean.mp4` | 75.6 s |
| `ab_logan_lines.mp3` | 57 s: each line, the current Azure take then the v4 take, a low tone between lines |
| `audio/v4_takes/` | the raw takes, `requests.json` (text sent, cost), `timestamps.json` |

## Logan's lines

"A/B at" is where the Azure take and the v4 take start in `ab_logan_lines.mp3`. "Heard as" is Azure speech-to-text of the v4 take. Each v4 line was set to the same loudness as the Azure line it replaces.

| Row | Line | Sent to the model | Length, Azure → v4 | Heard as | Median pitch, Azure → v4 | A/B at |
|---|---|---|---|---|---|---|
| 63 | Calf kicks. Goddamn calf kicks. I hate the modern game. | `[wincing, muttering] Calf kicks. [bitter] Goddamn calf kicks. [fed up] I hate the modern game.` | 4.16 → 5.19 s | Calf kicks, (bleeped). Calf kicks. I hate the modern game. | 122 → 98 Hz | 0:01 / 0:06 |
| 65 | 好！ | `[sharp, focused] 好！` | 0.47 → 0.63 s | 好。 | 118 → 170 Hz | 0:13 / 0:14 |
| 71 | 不重要—— | `[cocky, breezy] 不重要——` | 0.73 → 1.40 s (the jab cuts it off 0.81 s in) | 不重要。 | 134 → 186 Hz | 0:16 / 0:17 |
| 73 | 抱……退？ | `[confused] 抱……退。` (third take) | 1.35 → 2.06 s | 不退。 | 119 → 121 Hz | 0:20 / 0:22 |
| 76 | You speak ENGLISH?! | `[shocked, indignant] You speak ENGLISH?!` | 1.36 → 1.79 s | You speak English. | 151 → 211 Hz | 0:26 / 0:28 |
| 79 | This one's called the IOWA HARVEST! | `[triumphant, shouting] This one's called… the IOWA HARVEST!` | 2.36 → 3.03 s | This one's called the Iowa Harvest. | 132 → 232 Hz | 0:31 / 0:35 |
| 85 | 认识？你认识我？你好，我叫安守仁！ | `[puzzled] 认识？你认识我？[delighted, friendly] 你好，我叫安守仁！` | 4.14 → 4.08 s | 认识你认识我你好，我叫安守仁。 | 125 → 157 Hz | 0:39 / 0:44 |
| 89 | Oh! Sorry! Back home we just TAP! | `[startled] Oh! Sorry! [sheepish, out of breath] Back home we just TAP!` | 2.47 → 3.71 s | Oh, sorry, back home we just tap. | 132 → 198 Hz | 0:50 / 0:53 |

## Tone jokes

- **抱……退 (row 73), the 腿 / 退 joke.** 退 has to fall (fourth tone).
  - Take 1 (`[confused, hesitant] 抱……退？`) ran 3.4 s and was heard as 泡退退: too long, maybe a doubled word. Not used.
  - Take 2 (`[confused] 抱……退？`) was heard as 拔腿, and 退 rose from 124 to 271 Hz. The question mark turned it into a rising tone, which is the wrong word for the joke. Not used.
  - Take 3 ends with 。 instead of ？ (the fix from qc-lessons). 退 is heard as 退 and falls from 197 to 86 Hz. **Used.** This is one take more than the two the brief allowed (16 credits).
  - Still open in take 3: 抱 was heard as 不, and its pitch rises (115 → 160 Hz) where 抱 should fall. It may sound like a hesitant "bào…?" or like the wrong syllable. Listen at 0:26.5 in the scene, 0:22 in the A/B file.
- **认识 against 认输 (row 85).** Heard as 认识 both times. Passed.

## What changed in the timing

All shot times in this scene are derived from line lengths, so the cut follows the new lines. Total +4.5 s.

| Shot | Was | Now | Why |
|---|---|---|---|
| limp (wide, "Calf kicks…") | 2.67 s | 3.83 s | the muttered line is 1 s longer; close to the 4 s limit for one held drawing |
| ltalk (不重要—) | 0.50 s | 0.92 s | 重要 starts later in the v4 take; the jab still lands 0.3 s into 重要 |
| lconf (抱……退) | 1.58 s | 2.29 s | longer line |
| dclose (You speak ENGLISH?!) | 1.54 s | 2.00 s | longer line |
| top / top2 (IOWA HARVEST) | 1.54 / 1.42 s | 1.96 / 1.67 s | longer line; the punch-in still lands on IOWA |
| shake / shake2 (认识？ / 你好) | 1.92 / 2.38 s | 2.46 / 1.79 s | 你好 comes later; the handshake still appears on 你好 |
| hug / hug2 (Oh! Sorry! / Back home) | 1.25 / 2.46 s | 2.08 / 2.88 s | longer line; the punch-in still lands on "Back" |

One hard-coded time was adapted: the camera jolt in the "You speak ENGLISH?!" close-up was fixed at 0.6 s into the line (where the Azure take said ENGLISH). It now reads the word time, so it lands on ENGLISH at 0.99 s.

Word times: the API's character timings were off by up to 0.4 s, so word times come from Azure speech-to-text of each prepared take (they matched the loudness profile). 抱 in row 73 was set by hand because the transcript lost it.

Mouths: ElevenLabs returns no mouth shapes. Flaps come from the line's loudness (loud = the usual open pattern, soft = alternating, silent = closed), fed to the same flap rule as before. One change, for the re-voiced lines only: the open/closed pattern now starts at the beginning of each burst of speech, so a short word always opens (in the first render 抱 began on the pattern's closed beat).

## Checked

- Contact sheets of the whole cut and of each replaced line (`qc/v4_overview_*.jpg`, `qc/v4_line_*.jpg`): captions are in step with the lines and sit in the same band as the original; no shot is cut short or stretched oddly; the cards (肩滚防守, 腿/退, 认输/认识) are up as long as before.
- Mouth timeline per line (`scripts/qc_flaps.py`): every word opens; open on 59 to 71% of speech frames and on at most 4 frames of silence per line. Row 63 has no mouth movement (inner voice, as before).
- Mix: −16.0 LUFS, same as the original. The mix code is unchanged, so effects and the waltz sting sit where they did.
- `../scene5/` and `../music/`: no file changed.

## Weak spots

- **The voice sits much higher than the Azure one on the energetic lines** (170 to 232 Hz against 118 to 151 Hz) and lower on the muttered one (98 Hz). Across this scene Liam's median pitch spans 98 to 232 Hz. Whether that reads as one man acting or as different people is the main thing to judge by ear.
- 抱 in row 73 (above).
- Row 76: the caption stays about 0.1 s into the next shot (Siyu). The original does the same for one frame.
- Row 71: the v4 take holds 要—— for half a second; the jab cuts it. Check that the cut-off sounds like a punch landing and not an edit.
- Row 63 runs through the inner-voice filter and echo as before. The take was 6 dB quieter than the Azure one before level matching, so its noise floor is raised by that much.
- The limp shot is now 3.8 s on one drawing.

## Listen to

1. 0:06 "Calf kicks…": is the mutter better than the flat read?
2. 0:22 不重要—, cut by the jab.
3. 0:26 抱……退: does 抱 sound right, and does 退 land as the wrong tone on purpose?
4. 0:35 "You speak ENGLISH?!" and 0:41 "IOWA HARVEST!": the two loudest lines, and the highest in pitch.
5. 0:59 认识？你认识我？你好，我叫安守仁！: friendly and clueless?
6. 1:11 "Oh! Sorry! Back home we just TAP!"

## Cost

410 credits for this scene: 378 for the eight lines, 32 for two retakes of row 73. No images, no Azure voice calls, nothing paid.

## How to rebuild

`scripts/v4_lines.json` holds the text sent and which take is used. `scripts/v4voice.py . gen` requests takes, `prep` builds `audio/<id>.wav` and `lines2.json`, `stt` transcribes, `ab` makes the A/B file. `scripts/build_v4voice.sh` mixes, renders (it takes the shared render lock) and burns captions. Drawings are read from `../scene5/gen/`.
