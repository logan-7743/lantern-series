# Scene 5 with Logan on an Azure Dragon HD voice: TEST (Dec 28)

A copy of Episode 1 scene 5 (the fight) in which Logan's eight lines are re-voiced with `en-US-Brian:DragonHDLatestNeural`, with a style marker on each line. Every other voice, every drawing, the sound effects and the waltz sting are the same as in `../scene5/`. Nothing in `../scene5/` or `../scene5_v4voice/` was changed.

The question this test answers: can one voice stay the same person across the scene while the delivery changes? The ElevenLabs v4 test (`../scene5_v4voice/`) was rejected because it stops sounding like one person; the published voice (`en-US-BrianMultilingualNeural`) is one person with one mood.

I can't hear. Everything below was checked by transcription, pitch, loudness and a spectrum measurement, and by looking at frames.

`ab_logan_lines.mp3` contains the ElevenLabs free-tier takes for comparison: listening only, do not publish it. The scene video contains no ElevenLabs audio.

## Files

| File | Length |
|---|---|
| `scene5_hdvoice.mp4` (captions burned in) | 75.0 s (original scene 5: 71.1 s, v4 test: 75.6 s) |
| `scene5_hdvoice.clean.mp4` | 75.0 s |
| `scene5_hdvoice.subs.json` | caption cues |
| `ab_logan_lines.mp3` | 83 s: each line three times (current Azure, ElevenLabs v4, HD), a low tone between lines |
| `audio/hd_takes/` | all 36 takes requested, and `takes.json` (voice, exact SSML, word times) |
| `audio/hd_measure.json`, `audio/hd_stt.json` | the measurements and transcripts behind the tables |

## Verdict

- **Identity: better than v4 by every number I have, but not as fixed as the current voice.** On six of the eight lines the HD voice stays within 2.2 semitones of the current voice's pitch for that line. On the other two, the shock and the shout, it goes up 5 and 7 semitones (200 and 198 Hz). v4 was more than 3 semitones away on seven of eight lines, and its usual pitch across the scene was 178 Hz against 128 Hz for the current voice; HD's is 122 Hz.
- **Expression: real on the English lines, small on the Chinese ones.** Style markers moved the English lines a lot. Row 79 with no marker: 131 Hz; with `[shouting]`: 192–213 Hz and 4–5 dB louder. Row 63 with `[quiet]`: 95–109 Hz, up to 6 dB quieter than with other markers, and 7.0–7.7 s long against 5.2–6.0 s. On Chinese, Microsoft's documentation says styles apply to English content only, and the measurements mostly agree: the four Chinese lines sit at 104–126 Hz with markers and 91–109 Hz without. They are not flat (pitch moves 9–16 semitones inside each line, which is the tones) but the mood changes little.
- **So the risk moved.** v4's problem was the whole scene. Here the two places to judge are "You speak ENGLISH?!" and "IOWA HARVEST!", the only lines where the pitch leaves home. If they sound like someone else, calmer takes exist (see Weak spots).

## Voice choice

Azure's list for this speech resource (East US) has 130 HD voices. Three kinds matter (Microsoft Learn, "What are neural text to speech HD voices", page dated Dec 16):

- **Dragon HD** (`:DragonHDLatestNeural`): fine-tuned voices. Multilingual. Takes `<lang>` and `<break>`. Styles go in the text as markers, `[shouting] …`, one per sentence. No `<prosody>`, so no rate or pitch setting.
- **Dragon HD Omni** (`:DragonHDOmniLatestNeural`): every stock voice on a newer model. Takes `<mstts:express-as style>`. No `<break>`.
- **Dragon HD Flash**: Chinese and English only; no en-US male voice with styles.

Audition: rows 63, 79 and 85 with five voices. "Timbre spread" is the spectrum measure described under Measurements (lower = the takes are more alike); "to current voice" is the same measure between the candidate and the published takes.

| Voice | Median pitch, rows 63 / 79 / 85 | Timbre spread | To current voice | Row 85 heard as |
|---|---|---|---|---|
| current: Brian Multilingual | 122 / 132 / 125 Hz | 3.7 | – | 认识… |
| ElevenLabs v4 Liam | 98 / 232 / 157 | 5.7 | 7.7 | 认识… |
| **Brian, Dragon HD** (chosen) | 143 / 193 / 110 (see note) | 4.0 | 4.7 | 认识你认识我你好，我叫安守仁 |
| Brian, Dragon HD Omni | 118 / 115 / 130 | 3.8 | 5.8 | "Yeah, sure. 你认识我…" (wrong) |
| Andrew, Dragon HD Omni | 123 / 246 / 158 | 5.4 | 7.2 | not checked |
| Caleb, Dragon HD Omni | 119 / 127 / 121 | 4.9 | 9.7 | not checked |
| Tyler, Dragon HD V3 (preview) | 119 / 186 / 147 | 4.6 | 7.0 | 认识你认识我你好，我叫安守仁 |

Note: the audition sent styles as `<mstts:express-as>`, which the documentation lists as unsupported on Dragon HD, so the chosen voice's audition takes may be its own unprompted reading. Its styles were then tested with text markers (first bullet under Verdict).

Why Brian on Dragon HD:

1. It is the HD model of the same persona the series already uses, and it measured closest to the published voice. The episode would not need a new Logan.
2. Its takes were as alike as the current voice's (4.0 against 3.7) while the pitch still moved with the line.
3. Style markers changed the delivery clearly. On Brian Omni, `shouting` on row 79 did nothing (120 Hz with and without it); only `shocked` worked.
4. Brian Omni got 认识 wrong in the audition. Andrew Omni swung as far as v4 (123 to 246 Hz) and took 6.4 s for row 85.

The same voice does the English and the Chinese lines; Chinese is set with `<lang xml:lang="zh-CN">`.

## Logan's lines

"Heard as" is Azure speech-to-text of the HD take. Each HD line was set to the same loudness as the Azure line it replaces, as in the v4 test, so loudness differences between lines are not part of this cut.

| Row | Line | Sent to the model | Take | Heard as | A/B at (Azure / v4 / HD) | In the scene at |
|---|---|---|---|---|---|---|
| 63 | Calf kicks. Goddamn calf kicks. I hate the modern game. | `[defeated] Calf kicks. [annoyed] Goddamn calf kicks. [defeated] I hate the modern game.` | 063_f | Calf kicks. (bleeped) calf kicks. I hate the modern game. | 0:01 / 0:06 / 0:12 | 0:06 |
| 65 | 好！ | `[determined] 好！` | 065_a | 好。 | 0:19 / 0:20 / 0:21 | 0:16 |
| 71 | 不重要—— | `[confident] 不重要——` | 071_a | 不重要。 | 0:23 / 0:25 / 0:27 | 0:23 |
| 73 | 抱……退？ | `抱<break 450ms>退。` | 073_d | 抱退。 | 0:29 / 0:31 / 0:34 | 0:26 |
| 76 | You speak ENGLISH?! | `[surprised] You speak ENGLISH?!` | 076_b | You speak English. | 0:37 / 0:39 / 0:42 | 0:34 |
| 79 | This one's called the IOWA HARVEST! | `[shouting] This one's called… the IOWA HARVEST!` (temperature 0.5) | 079_e | This one's called the Iowa Harvest. | 0:45 / 0:48 / 0:52 | 0:41 |
| 85 | 认识？你认识我？你好，我叫安守仁！ | `[confused] 认识？你认识我？ [happy] 你好，我叫安守仁！` | 085_d | 认识你认识我你好，我叫安守仁。 | 0:56 / 1:01 / 1:06 | 0:59 |
| 89 | Oh! Sorry! Back home we just TAP! | `[shocked] Oh! Sorry! [remorseful] Back home we just TAP!` | 089_b | Oh, sorry, back home we just tap. | 1:12 / 1:15 / 1:19 | 1:10 |

The markers were not read aloud in any take (checked by transcript). No sound words were sent.

## Measurements

Length in seconds; pitch = median of the voiced frames, with the 10th–90th percentile range in brackets; level = RMS of the speech frames in dBFS (v4 and HD were matched to Azure, so the levels agree by construction).

| Row | Current Azure | ElevenLabs v4 | Azure HD |
|---|---|---|---|
| 63 | 4.16 s, 122 Hz (97–143), −20.0 | 5.19 s, 98 Hz (86–150), −21.9 | 5.41 s, 114 Hz (86–136), −21.6 |
| 65 | 0.47 s, 118 Hz (113–147), −20.0 | 0.63 s, 170 Hz (132–200), −19.8 | 0.46 s, 104 Hz (94–163), −20.0 |
| 71 | 0.73 s, 134 Hz (92–189), −18.0 | 1.40 s, 186 Hz (118–291), −18.1 | 0.60 s, 126 Hz (80–162), −18.0 |
| 73 | 1.35 s, 119 Hz (94–182), −17.2 | 2.06 s, 121 Hz (80–188), −17.0 | 1.59 s, 110 Hz (75–189), −17.3 |
| 76 | 1.36 s, 151 Hz (102–176), −18.6 | 1.79 s, 211 Hz (132–319), −18.5 | 1.82 s, 200 Hz (144–305), −18.6 |
| 79 | 2.36 s, 132 Hz (100–155), −20.6 | 3.03 s, 232 Hz (148–336), −20.5 | 3.18 s, 198 Hz (145–222), −20.5 |
| 85 | 4.14 s, 125 Hz (96–184), −19.3 | 4.08 s, 157 Hz (101–250), −19.2 | 3.94 s, 119 Hz (88–184), −19.4 |
| 89 | 2.47 s, 132 Hz (101–157), −20.4 | 3.71 s, 198 Hz (134–310), −20.7 | 3.65 s, 144 Hz (112–186), −20.3 |

Transcripts: the Azure and HD takes of all eight rows transcribe to the script (row 73's HD take as 抱退). The v4 transcripts are in `../scene5_v4voice/review.md` (row 73 was heard as 不退).

Summary:

| | Current Azure | ElevenLabs v4 | Azure HD |
|---|---|---|---|
| Median pitch, lowest to highest line | 118–151 Hz, 4.3 semitones | 98–232 Hz, 14.9 semitones | 104–200 Hz, 11.3 semitones |
| Middle of the eight line medians | 128 Hz | 178 Hz | 122 Hz |
| Lines within 3 semitones of the current voice's line | 8 of 8 | 1 of 8 | 6 of 8 |
| Pitch movement inside a line (mean range) | 8.9 semitones | 13.4 | 10.9 |
| Timbre spread across the eight lines | 5.3 | 6.9 | 6.0 |
| Timbre spread, the six lines over 1 s | 4.4 | 6.5 | 5.1 |
| Timbre distance to the current voice, same line | – | 7.5 | 4.0 |

About "timbre": no speaker-similarity model is installed here and the v4 test and `voice-lab-logan/` had none, so `scripts/measure_hd.py` uses a rough stand-in. Each take is reduced to the average shape of its spectrum over the voiced frames (12 mel-cepstral coefficients), and the number is the distance between two takes. It responds to which words are said and to how loudly as well as to who is speaking, so it only means something between sets of the same sentences. For scale: two different men in this scene (the current Logan voice and 雷总 or 阿彪) are 8.7–8.8 apart; 雷总's own five lines, one Azure voice with `angry` and `cheerful` styles, are 6.6 apart. Read it as: HD sits between the flat voice and v4 for line-to-line sameness, and, sentence for sentence, HD is about as close to the published voice as that voice's own lines are to each other, where v4 is as far from it as another man. It is weaker evidence than the pitch numbers.

## Tone jokes

- **抱……退 (row 73).** Sent with 。 and a 450 ms break. Heard as 抱退. 抱 falls 172 → 86 Hz and 退 falls 195 → 75 Hz: both are clean fourth tones, which is what the joke needs (the v4 take's 抱 rose and was heard as 不). The line carries no style marker: the `[confused]` take (073_a) transcribed the same but sat at 174 Hz, and `[hesitant] 抱……退。` came back as 0.65 s that transcribed to nothing.
- **认识 against 认输 (row 85).** Heard as 认识 both times. 识 is low and short after 认 (100 → 83 Hz, then 137 → 75 Hz), not the high level tone of 输. Passed.

## What changed in the timing

Shot times derive from line lengths, as before. Total +3.9 s against the original.

| Shot | Was | Now | Why |
|---|---|---|---|
| limp / limp2 (wide, then punch-in, "Calf kicks…") | 2.67 / 1.88 s | 3.33 / 2.46 s | the muttered line is 1.25 s longer |
| ltalk (不重要—) | 0.50 s | 0.54 s | the jab lands 0.3 s into 重要, at the very end of the word |
| lconf (抱……退) | 1.58 s | 1.83 s | longer pause |
| dclose (You speak ENGLISH?!) | 1.54 s | 2.00 s | longer line; the jolt reads the word time and lands on ENGLISH |
| top / top2 (IOWA HARVEST) | 1.54 / 1.42 s | 1.96 / 1.83 s | longer line; the punch-in lands on IOWA |
| shake / shake2 (认识？ / 你好) | 1.92 / 2.38 s | 2.17 / 1.96 s | the handshake appears on 你好 |
| hug / hug2 (Oh! Sorry! / Back home) | 1.25 / 2.46 s | 1.71 / 3.21 s | longer line; the punch-in lands on "Back" |

Word times come from Azure speech-to-text of each prepared take (the synthesizer's own word events agreed to within about 0.2 s). Mouths: HD voices return no mouth shapes, so flaps come from the line's loudness through the same rule as the v4 test.

## Weak spots

- **Rows 76 and 79 are the identity risk** (200 and 198 Hz, the only lines far from the others). Calmer takes are already in `audio/hd_takes/` and cost nothing to swap in: row 79 `[proud]` at 160 Hz (079_f) or `[determined]` at 143 Hz (079_d); row 76 `[confused]` at 182 Hz (076_d). Every take of row 76 came out at 182 Hz or higher, marker or not: the model reads "?!" as high.
- **The Chinese lines barely take direction.** Rows 65, 71, 73 and 85 are close to the model's own reading. Row 85 measures 109–119 Hz with or without markers. The one visible effect was row 71: `[confident]` gave 126 Hz and 4 dB more level than no marker (91 Hz).
- **No rate or pitch control on HD voices.** The published voice slows Logan's Chinese by 7% so he sounds like a learner. HD ignores that setting. Row 85 runs 3.94 s against 4.14 s, so it is slightly faster than the published take, and it may sound more fluent than Logan should.
- **Takes vary from one request to the next.** Row 79 with `[shouting]` came back at 192, 211 and 213 Hz; row 85 once ran 4.9 s with a 2 s pause and once 4.15 s; one row 73 request returned nothing usable. A whole episode would need each line checked and some re-requested. Lower temperature is the documented way to steady it (0.5 on row 79 gave 198 Hz and the narrowest range).
- **Row 63 has three markers** (one per sentence, because a marker lapses at the full stop). If the mood seems to shift mid-line, that is why. It still goes through the inner-voice filter and echo.
- **Row 71:** the take is short (0.60 s), so the jab lands as the word ends, not mid-word.
- **The mutter costs time.** `[quiet]` gave the lowest, softest read of row 63 (95–106 Hz) but ran 7.0–7.7 s, too long for one drawing, so the cut uses `[defeated]`/`[annoyed]` at 114 Hz and 5.4 s.
- Row 76's caption runs about 0.1 s into the next shot, as in the original and the v4 test.

## Listen to

In `scene5_hdvoice.mp4`:

1. 0:34 "You speak ENGLISH?!" and 0:41 "IOWA HARVEST!": still Logan? These are the two lines that leave his usual pitch.
2. 0:06 "Calf kicks…": does it read as muttering, and does the mood hold across the three sentences?
3. 0:26 抱……退: two falling tones, flat delivery.
4. 0:59 认识？你认识我？你好，我叫安守仁！: friendly enough, or too fluent?
5. 1:10 "Oh! Sorry! Back home we just TAP!"
6. Then play 0:06 and 1:10 back to back: the one-minute test that v4 failed.

In `ab_logan_lines.mp3` the three versions of each line run in the order current, v4, HD; times are in the table above.

## Checked

- Contact sheets of the whole cut and of the replaced lines (`qc/hd_overview_*.jpg`, `qc/hd_line_*.jpg`): captions are in step with the lines and sit in the same band as the original; the handshake appears on 你好; the mouth opens on 抱 and again on 退 with the closed mouth held through the pause; the cards (肩滚防守, 腿/退, 认输/认识) are up as before; no shot is cut short.
- Mouth timeline per line (`scripts/qc_flaps.py`): every word opens; open on 54 to 66% of speech frames and on at most 5 frames of silence per spoken line. Row 63 has no mouth movement (inner voice, as before).
- Mix: −16.0 LUFS, same as the original. The mix code is unchanged.
- `../scene5/` and `../scene5_v4voice/`: no file changed.

## Cost

68 HD takes (15 audition and 17 probes of markers and settings, kept in the scratch folder; 36 for the scene over two rounds), about 2,700 characters in all, and 36 short speech-to-text calls. At list prices that is well under US$0.20 (I did not look up the current HD price; even at several times the standard neural rate this amount is cents). No image calls, no ElevenLabs calls.

## How to rebuild

`scripts/hd_lines.json` holds the text sent and which take is used. `scripts/hdvoice.py . gen` requests any take that does not exist yet (through `hd_tts.mjs`), `prep` builds `audio/<id>.wav` and `lines2.json`, `stt` transcribes (run `prep` again after it), `ab <tmp dir>` makes the A/B file. `scripts/build_hdvoice.sh` mixes, renders (it takes the shared render lock) and burns captions. `scripts/measure_hd.py` makes the measurement tables. Drawings are read from `../scene5/gen/`.

## Follow-up: the English / Chinese gap (v2)

After the owner's note that English and Chinese sound different, `zh_gap/README.md` measures the gap and compares four fixes. `scene5_hdvoice_v2.mp4` uses new HD takes of the four Chinese lines; this file describes v1, which is unchanged.
