# Scene 3 with Logan on ElevenLabs v4: TEST (Dec 28)

A copy of Episode 1 scene 3 (spy van, then the pitch at Iron Fist) in which Logan's seven lines are re-voiced with ElevenLabs `eleven_v4`, stock voice Liam, stability 0.5, with acting tags. Every other voice, every drawing and every sound effect is the same as in `../scene3/`. Nothing in `../scene3/` was changed. Logan first speaks at 0:37; the first 37 seconds are identical to the original.

**Free-tier ElevenLabs audio: for listening only. Do not publish these files or put them anywhere public.** (Audio and video are already ignored by the repo's `.gitignore`.)

I can't hear. Everything below was checked by transcription, pitch and loudness measurement, and by looking at frames.

## Files

| File | Length |
|---|---|
| `scene3_v4voice.mp4` (captions burned in) | 101.2 s (original scene 3: 101.8 s) |
| `scene3_v4voice.clean.mp4` | 101.2 s |
| `ab_logan_lines.mp3` | 57 s: each line, the current Azure take then the v4 take, a low tone between lines |
| `audio/v4_takes/` | the raw takes, `requests.json` (text sent, cost), `timestamps.json` |

## Logan's lines

"A/B at" is where the Azure take and the v4 take start in `ab_logan_lines.mp3`. "Heard as" is Azure speech-to-text of the v4 take. Each v4 line was set to the same loudness as the Azure line it replaces.

| Row | Line | Sent to the model | Length, Azure → v4 | Heard as | Median pitch, Azure → v4 | A/B at |
|---|---|---|---|---|---|---|
| 32c | 听懂了！ | `[cheerful, cocky] 听懂了！` | 0.85 → 0.89 s | 听懂了？ | 115 → 246 Hz | 0:01 / 0:03 |
| 33a | 好，我们开始吧。 | `[upbeat] 好，我们开始吧。` | 1.64 → 1.26 s | 好，我们开始吧。 | 113 → 182 Hz | 0:05 / 0:08 |
| 37 | Ummm……雷总您好，我们是灯笼AI。我们……需要头子！ | `[nervous] Ummm……雷总您好，我们是灯笼AI。[proud] 我们……需要头子！` | 5.78 → 5.73 s | 嗯，雷总，您好，我们是灯笼AI，我们需要骰子。 | 129 → 148 Hz | 0:10 / 0:17 |
| 40 | 头子！很多很多头子！您可以当我们的头子吗？ | `[eager] 头子！很多很多头子！[hopeful] 您可以当我们的头子吗？` | 4.71 → 4.12 s | 头子很多，很多头子您可以当我们的头子吗？ | 129 → 208 Hz | 0:24 / 0:30 |
| 41a | 对对对！投资！我们的技术……是一块蛋糕！ | `[relieved] 对对对！投资！[proud] 我们的技术……是一块蛋糕！` | 4.41 → 4.09 s | 对对对，投资我们的技术是一块蛋糕。 | 132 → 213 Hz | 0:35 / 0:40 |
| 43 | 好！灯，看看您的助理。 | `[confident] 好！灯——看看您的助理。` (second take) | 2.38 → 2.48 s | 好灯，看看您的助理。 | 126 → 204 Hz | 0:46 / 0:49 |
| 44b | 等一下…… | `[calm, knowing] 等一下……` | 0.85 → 1.22 s | 等一下。 | 109 → 95 Hz | 0:53 / 0:55 |

## Tone jokes

- **头子 (rows 37 and 40) against 投资 (row 41a).** The joke needs 头子 (tóuzi, gang boss) in rows 37 and 40 and the correct 投资 (tóuzī) in row 41a.
  - Row 37: heard as 骰子, which is pronounced tóuzi, the same as 头子, and not as 投资. By pitch 头 rises (135 → 266 Hz), which is right. 子 is short but stays high (about 250 to 275 Hz) where a neutral tone would normally drop. It passed the transcript; listen to whether it leans toward 投资. Scene 0:50.7.
  - Row 40: 头子 heard three times out of three. The first one has 头 rising (142 → 242 Hz) and 子 falling away (266 → 124 Hz).
  - Row 41a: heard as 投资. 资 sits high (242 to 290 Hz), as a first tone should.
- **灯 (row 43).** Take 1 (`好！灯，看看…`) was heard as 等 (wait). Take 2 writes 灯—— so the syllable is held; it is heard as 灯 and stays high (231 → 275 → 216 Hz). Take 2 is used. Take 1, prepared, is kept as `audio/v4_takes/043_take1_prepped.wav`.
- 蛋糕 (row 41a) and 听懂了 (row 32c) came back as written. Row 32c came back with a question mark: the line ends on a rise. Check that it still sounds like a boast and not a question.

## What changed in the timing

All shot times in this scene are derived from line lengths, so the cut follows the new lines. Total −0.7 s. Nothing before 0:37 moved.

| Shot | Was | Now | Why |
|---|---|---|---|
| rise (好，我们开始吧) | 2.09 s | 1.71 s | shorter line |
| slide1 (Ummm……雷总您好) | 2.24 s | 2.52 s | 我们是 starts later |
| pitchc (我们……需要头子！) | 2.17 s | 1.82 s | shorter tail |
| shady (头子！很多很多头子！) | 2.33 s | 2.65 s | 您 comes later |
| boss (crime-boss fantasy) | 2.58 s | 1.67 s | 您可以当我们的头子吗 is said faster; the cutaway still opens on 您. No card in this shot |
| pitch2 (对对对！投资！…蛋糕) | 4.63 s | 4.31 s | shorter line |
| pitch3 (好！灯) | 0.75 s | 1.01 s | 灯 is held longer |
| finger (等一下……) | 1.77 s | 2.14 s | longer line |

One hard-coded time was adapted: the punch-in during row 41a was fixed at 1.70 s into the line (just before 我们的技术 in the Azure take). It now reads the word time and lands 0.08 s before 我们, at 1.59 s.

Word times come from Azure speech-to-text of each prepared take, because the API's character timings were off by up to 0.4 s. Mouth flaps come from the line's loudness, fed to the same flap rule as before; for the re-voiced lines the open/closed pattern now starts at the beginning of each burst of speech, so a short word such as 好 always opens.

## Checked

- Contact sheets of the whole cut and of each replaced line (`qc/v4_overview_*.jpg`, `qc/v4_line_*.jpg`): captions in step with the lines, the two-part caption of row 37 still splits at 我们……需要头子, no caption over a face, no shot cut short or stretched oddly, the 投资/头子 and 小菜一碟 cards up as long as before.
- Mouth timeline per line (`scripts/qc_flaps.py`): every word opens; open on 58 to 71% of speech frames and on at most 4 frames of silence per line.
- Mix: −15.8 LUFS, the same as the original scene 3. The mix code is unchanged. This scene has no music in its own mix.
- `../scene3/` and `../music/`: no file changed.

## Weak spots

- **The voice sits much higher than the Azure one** on almost every line here: 182 to 246 Hz against 113 to 132 Hz. 听懂了！ is at 246 Hz, twice the Azure pitch. The nervous opening of row 37 is at 148 Hz and 等一下 at 95 Hz, so within this one scene Liam moves over more than an octave. Whether that is acting or a different man from line to line is the main thing to judge by ear.
- 子 in row 37's 头子 (above).
- Row 43: 灯 is held (the dash), which may sound like a drawn-out word.
- Row 44b was 7 dB quieter than the Azure take before level matching, so it was raised by that much.
- Row 43's caption stays up about 0.3 s into the assistant's walk-in, as in the original.

## Listen to

1. 0:37 听懂了！: boast or question? Very high.
2. 0:45 Ummm……雷总您好…: nervous, then proud. 头子 at 0:50.7.
3. 0:53 头子！很多很多头子！您可以当我们的头子吗？
4. 1:01 对对对！投资！…是一块蛋糕！
5. 1:13 好！灯——看看您的助理。
6. 1:24 等一下……

## Cost

231 credits for this scene: 207 for the seven lines, 24 for the retake of row 43. No images, no Azure voice calls, nothing paid.

## How to rebuild

Same tools as `../scene5_v4voice/`: `scripts/v4_lines.json`, `scripts/v4voice.py . gen | prep | stt | ab`, `scripts/build_v4voice.sh`. Drawings are read from `../scene3/gen/`.
