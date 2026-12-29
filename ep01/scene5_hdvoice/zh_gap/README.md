# The English / Chinese gap in the HD voice test (Dec 28)

After listening to `../scene5_hdvoice.mp4` the owner's note was: better than v4, and the one big difference left is Logan speaking English against Logan speaking Chinese. This folder measures that difference, tries four ways to close it, and builds `../scene5_hdvoice_v2.mp4` with the one that measured closest.

I can't hear. Everything here is from pitch, rate and spectrum measurements, speech-to-text, and frames.

`zh_gap_compare.mp3` includes the published voice and the HD voices only. No ElevenLabs audio.

## What actually differs in v1

Numbers for the eight HD takes used in `scene5_hdvoice.mp4` (`gap_measure.py`):

| | English lines (63, 76, 79, 89) | Chinese lines (65, 71, 73, 85) |
|---|---|---|
| Median pitch | 114, 200, 198, 144 Hz (middle 159) | 104, 126, 110, 119 Hz (middle 114) |
| Speaking rate | 2.9–3.6 syllables/s | 3.0–7.0; the long line (85) is 4.9 |
| Tilt (2–5 kHz against 0–1 kHz) | −13 to −18 dB | −17 to −26 dB |
| Timbre spread inside the group | 6.1 | 5.8 |

- **Pitch: the Chinese sits 5.8 semitones under the English.** The English lines are acted (the style markers work on English) and the Chinese ones came out in the voice's neutral low register. In the published voice both languages are equally flat, which is why this gap is new.
- **Rate: the Chinese is faster than the English.** HD has no rate setting, so the learner slow-down of the published voice is gone: row 85 runs 4.9 syllables/s against 4.4 published, while the HD English lines slowed to about 3.3.
- **Timbre: no bigger than before.** The distance between the English group and the Chinese group is 4.15 in v1 and 4.15 in the published voice. Going by this (rough) measure, the voice does not turn into a different person in Chinese; what changes is energy and pace. The Chinese lines are also duller (tilt about 6.6 dB lower), but the published takes show nearly the same (6.1 dB), so most of that is the words themselves (好, 不重要 have dark vowels).

So the thing to fix is delivery: raise the Chinese lines toward the English ones in pitch and slow them down.

## Variants

- **A**: the v1 HD takes slowed 8% with pitch kept (`ffmpeg atempo=0.92`).
- **B**: hybrid. English on HD, Chinese on the published voice (`en-US-BrianMultilingualNeural`, existing takes and settings).
- **C**: new HD takes, 15 requested (`jobs_c.json`), best per line by `rank.py`:
  - 65: `[excited] 好！` with the zh-CN tag
  - 71: `[confident] 不重要——` with **no** `<lang>` tag
  - 73: `[doubtful] 抱<break 450ms>退。` with the zh-CN tag, temperature 1.0; 0.75 s of the pause removed by hand (it ran 1.5 s)
  - 85: `[confused] 认识？你认识我？ [excited] 你好，我叫安守仁！` with **no** `<lang>` tag
- **C2** (85 only): one marker per sentence, zh-CN tag: `[surprised] 认识？ [surprised] 你认识我？ [happy] 你好，我叫安守仁！`, temperature 1.0.
- **D** (85 only): `zh-CN-Yunxi:DragonHDFlashLatestNeural`, a native Chinese HD voice with Chinese styles (`chat`, then `cheerful`). The documentation lists no HD voice that is both close to Brian and has Chinese style support; the Flash voices are the only HD voices with a Chinese style list, and they are all Chinese personas.

What the settings did (HD Brian):

- **Leaving out the `<lang>` tag** slows the Chinese and makes it sit closer to the English lines: row 85 went from 4.5–5.7 to 3.9 syllables/s, row 71 from 7.0 to 5.5. The voice seems to stay in its English mode and read the Chinese with more of an accent. That works on the two longer lines (both transcribe correctly). It **fails on single syllables**: 好 was heard as "How" and 抱 as "But", so rows 65 and 73 keep the zh-CN tag.
- **Markers do move short Chinese lines.** `[excited] 好！` gave 144 Hz against 104; `[doubtful]` and `[confused]` on 抱…退 gave 151–174 Hz against 110. On the long line they change little (116–128 Hz whatever the markers).
- **Temperature 1.0** made no consistent difference. **One marker per sentence** on row 85 widened the pitch movement (16 against 13 semitones) but the line got faster (5.4 syllables/s).

Per line. "From English" is the take's median pitch against the middle of the four English HD lines (159 Hz); "timbre to English" is the mean distance to those four takes (lower = closer).

| Row | Variant | Length | Median pitch | From English | Rate (syll/s) | Tilt | Timbre to English | Heard as |
|---|---|---|---|---|---|---|---|---|
| 65 | v1 | 0.46 s | 104 Hz | −7.4 st | 3.0 | −23.5 | 10.2 | 好 |
| | A | 0.48 | 105 | −7.3 | 2.9 | −23.8 | 10.3 | (v1 slowed) |
| | B | 0.47 | 118 | −5.2 | 3.1 | −24.7 | 10.3 | not re-transcribed |
| | **C** | 0.59 | 144 | −1.8 | 2.3 | −21.4 | 9.5 | 好 |
| 71 | v1 | 0.60 | 126 | −4.1 | 7.0 | −25.7 | 4.8 | 不重要 |
| | A | 0.63 | 126 | −4.1 | 6.7 | −26.5 | 4.7 | (v1 slowed) |
| | B | 0.73 | 134 | −3.0 | 5.4 | −24.5 | 6.4 | not re-transcribed |
| | **C** | 0.72 | 121 | −4.8 | 5.5 | −25.4 | 4.4 | 不重要 |
| 73 | v1 | 1.59 | 110 | −6.5 | 3.7 | −19.8 | 4.7 | 抱退 |
| | A | 1.71 | 109 | −6.6 | 3.6 | −20.1 | 4.6 | (v1 slowed) |
| | B | 1.35 | 119 | −5.1 | 2.9 | −17.0 | 5.3 | not re-transcribed |
| | **C** | 1.16 | 151 | −1.0 | 5.0 | −19.5 | 5.2 | 抱退 |
| 85 | v1 | 3.94 | 119 | −5.1 | 4.9 | −17.2 | 4.5 | 认识你认识我你好，我叫安守仁 |
| | A | 4.27 | 122 | −4.7 | 4.6 | −17.0 | 4.5 | (v1 slowed) |
| | B | 4.14 | 125 | −4.2 | 4.4 | −18.0 | 4.8 | not re-transcribed (published take) |
| | **C** | 4.42 | 128 | −3.8 | 3.9 | −18.8 | 4.4 | 认识你认识我你好，我叫安守仁 |
| | C2 | 4.26 | 127 | −4.0 | 5.4 | −17.1 | 4.0 | 认识你认识我你好，我叫安守仁 |
| | D | 3.15 | 198 | +3.7 | 6.7 | −12.7 | 7.1 | 认识你认识我你好，我叫安守仁 |

(Row 65's timbre numbers are large for every variant: the line is one syllable, a third of a second, and the measure is unreliable on it. Row 73 C's rate looks high only because its pause was shortened; rate counts speech time.)

The four lines together, against the English lines:

| | v1 | A slowed | B hybrid | C new takes |
|---|---|---|---|---|
| Chinese pitch against English | −5.8 st | −5.7 | −4.4 | **−2.8** |
| Timbre, group against group | 4.15 | 4.30 | 5.27 | **3.56** |
| Timbre, every Chinese take against every English take | 6.03 | 6.03 | 6.68 | **5.87** |
| Rate of row 85 (English lines: 3.3) | 4.9 | 4.6 | 4.4 | **3.9** |
| Tilt against English | −6.6 dB | −6.9 | −6.1 | −6.3 |

- **A** fixes only pace, and only partly. Pitch and energy are untouched.
- **B makes the seam bigger, not smaller.** The published Chinese takes are the same persona, but against the HD English lines they measure further away than the HD Chinese takes do (5.27 against 4.15). Two models of one voice next to each other is a larger step than one model changing language.
- **C** halves the pitch gap, is the closest in timbre, and is the only one that brings row 85 down to a learner's pace (slower than the published take).
- **D** is another person: 198 Hz, far in timbre (7.1), and fast. Not usable as Logan.

## Used in v2: C

`../scene5_hdvoice_v2.mp4` (+ `.clean.mp4`, `.subs.json`) is the v1 cut with the four Chinese lines replaced by the C takes. English lines, other voices, drawings and mix are unchanged. v1 is left in place. The build folder is `v2/` (same scripts; `v2/scripts/hd_lines.json` holds the takes).

Tone jokes in the C takes:

- 抱……退: heard as 抱退. 抱 falls 172 → 85 Hz, 退 falls 210 → 87 Hz. Both fourth tones, as needed.
- 认识: heard as 认识 both times; 识 is low (about 90 Hz, then 108 → 80 Hz) after a high 认, not the high level tone of 输.

## Weak spots

- **Rows 71 and 85 have no language tag.** They transcribe correctly, but single syllables read this way came out as English words, so the accent on these two may be heavier than intended, or a syllable may be off in a way the transcript forgives. 安守仁 is the place to check.
- **The gap is smaller, not gone.** The Chinese still sits 2.8 semitones under the English, and row 85's main clause stays near 128 Hz whatever marker it carries. The English shock and shout (200 Hz) are still the highest lines.
- **Row 71 did not move** in pitch with any setting; C only makes it a little slower.
- **Row 73's pause was shortened by hand** (silence and one faint mouth noise removed; no speech touched).
- Takes still vary between requests, as noted in `../review.md`.

## zh_gap_compare.mp3 (75 s)

For each Chinese line: a low tone, then the English HD line that comes before it in the scene, then the variants. No spoken labels.

| Row | English reference | v1 | A | B | C | C2 | D |
|---|---|---|---|---|---|---|---|
| 65 好！ | 0:01 (row 63) | 0:07 | 0:09 | 0:10 | 0:11 | | |
| 71 不重要—— | 0:13 (row 63) | 0:20 | 0:21 | 0:23 | 0:24 | | |
| 73 抱……退 | 0:26 (row 63) | 0:33 | 0:35 | 0:38 | 0:40 | | |
| 85 认识？… | 0:42 (row 79) | 0:46 | 0:51 | 0:56 | 1:01 | 1:06 | 1:11 |

## Listen to

In `../scene5_hdvoice_v2.mp4`:

1. 0:58 认识？你认识我？你好，我叫安守仁！ straight after the fight: same man as the "IOWA HARVEST!" at 0:41? Is 安守仁 clear, and is the accent right for a learner or too heavy?
2. 0:22 不重要—— (the other untagged line).
3. 0:16 好！ and 0:26 抱……退: livelier than v1, still Logan?

In `zh_gap_compare.mp3`: 0:42–1:15, row 85 in every variant after the English shout.

## Cost

16 HD requests (433 characters) and 21 short speech-to-text calls: cents, far under the US$1 cap. No image calls, no ElevenLabs calls.

## Files

- `zh_gap_compare.mp3`, `zh_gap_cues.json`, `zh_gap_numbers.json`
- `takes/` every take requested here, with `takes.json` (exact SSML) and `hd_stt.json` (transcripts)
- `variants/` the files in the comparison, named `<variant>_<row>.wav`
- `gap_measure.py`, `rank.py`, `make_compare.py`, `jobs_c.json`
- `v2/` the build folder for `scene5_hdvoice_v2.mp4`

## Checked (v2)

- `scene5_hdvoice_v2.mp4` and `.clean.mp4`: 75.1 s (v1: 75.0 s). Mix −16.0 LUFS.
- Frames (`v2/qc/hd_overview_0.jpg`, `v2/qc/hd_line_071.jpg`, `_073.jpg`, `_085.jpg`): captions in step with the new takes; the jab lands as 不重要 ends; the mouth opens on 抱 and on 退; the handshake appears on 你好.
- Mouth timeline: every word opens. Row 71 opens on 6 of 14 speech frames, the lowest; the others 57–80%.
