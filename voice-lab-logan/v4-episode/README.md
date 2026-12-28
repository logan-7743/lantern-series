# Logan's Episode 3 lines on ElevenLabs v4 (Dec 28)

The same 18 lines, the same tags and the same stock voice (Liam) as `../v3-episode/`, sent to the newer model `eleven_v4`. Stability 0.5, one request per line. Every take in the episode stream is the first one generated; nothing was picked.

Free tier, so everything here is for listening only, not for a published episode.

I can't hear. The numbers say v4 repeats itself far better than v3, is only a little steadier from one emotion to the next, and has a slightly narrower range. Whether it sounds like one man, and whether the acting is as good, only your ear can say.

## Listen in this order

Open `cues.md` beside the player.

1. **`v3_vs_v4.mp3` (1:01).** Six lines from quiet to shouted, the v3 take and then the v4 take. Same six as `../v3-sts/ab_compare.mp3`. Listen hardest to "He SLAPPED me" at 0:45 (v3) and 0:49 (v4): v4 came out 5 dB quieter and lower.
2. **`ep03_logan_v4.mp3` (1:12).** All 18 lines in story order, same gaps and scene tones as `../v3-episode/ep03_logan_v3.mp3` (1:18). Play that one straight after. Question: one man now?
3. **`checks.mp3` (1:34).** The shouted line three times, the quiet line twice, 右 and 灯 with and without a pronunciation aid, and scenes 3 and 5 with and without request stitching.

## Same person? Much better take to take, a little better line to line

Same voice-print measure as `../v3-sts/` (SpeechBrain ECAPA; 1.0 is the same print, around 0 is unrelated). Average over every pair of the 18 lines:

| | All 18 lines | Worst pair | Only the 11 lines of 2.5 s or more | One print per scene |
|---|---|---|---|---|
| v3 Liam | 0.22 | -0.01 | 0.25 | 0.50 |
| v3 → voice changer → Liam | 0.48 | 0.18 | 0.55 | 0.80 |
| **v4 Liam** | **0.29** | -0.02 | **0.35** | **0.58** |
| For scale: a v3 Liam line against a v3 Will line | 0.13 | | | |

- Across the episode v4 is a step up from v3, and well short of the voice changer. The worst pair is still "unrelated".
- The same request made twice is where v4 is clearly different:

| Identical request, repeated | v3 | v4 |
|---|---|---|
| Shouted 下面？现在不是吃面的时候！ voice print between takes | 0.55 | 0.83 |
| Same line, median pitch of each take | 222, 302, 234 Hz (5.3 st apart) | 286, 291, 291 Hz (0.3 st apart) |
| Quiet 灯坏了。我们……完蛋了。 voice print between takes | 0.60 | 0.80 (two takes) |
| Same line, median pitch | 82, 84, 85 Hz (0.6 st) | 103, 101 Hz (0.3 st) |

- So on v4 a line comes back as the same voice each time. What still moves the print is the change of emotion between lines.
- Limits, as before: this measure also reacts to shouting and whispering, not only to who is speaking, and seven lines are under 2.5 s. Part of the voice changer's 0.48 came from flattening the shouts. v4's 0.29 comes with the shouts still in.
- v4 Liam is not the same print as v3 Liam: the same line on the two models scores 0.35. Expect him to sound somewhat different from the v3 reel overall.
- Three takes of one line is a small sample.

## Emotion: nearly v3's range, with the quiet end raised

| | v3 | v4 |
|---|---|---|
| Lowest to highest line, median pitch | 85 to 286 Hz, **21.0 st** | 96 to 286 Hz, **18.9 st** |
| Loudest to quietest line | **16.4 dB** | **12.9 dB** |
| Pitch movement inside a line (average) | 10.3 st | 9.8 st |
| The three loud scene 3 lines | 286, 262, 234 Hz | 235, 246, 286 Hz |
| Scenes 4 and 5 | 85 to 118 Hz | 96 to 139 Hz |
| Total speech | 56.5 s | 53.0 s |

- The highs are still there. Lines sit in the same order as v3 (pitch agreement 0.95, level 0.84).
- The lost range is at the bottom. The quietest lines are 3 to 4 dB louder than v3's and 2 st higher (灯坏了: 85 → 103 Hz; "No lamp…": 86 → 98 Hz, and 2 s shorter). Listen for whether the beaten, quiet scenes still sound beaten.
- "He SLAPPED me" is where v4 gives most away: 286 → 235 Hz and 5 dB quieter. The shouted 下面 went the other way (234 → 286 Hz).
- 认输？ rose from 105 to 139 Hz. The tag asks for a low voice.
- For comparison, the voice changer cut the range to 13.5 st.

## Words

Azure speech-to-text on every take.

| Line | v3 | v4 |
|---|---|---|
| 右……右是哪边？！ | 右 lost (没有, 米米) | 右 lost on both plain takes (尿尿, 庙庙). **Fixed with IPA**, see below |
| 丝雨……灯……死了。 | 灯 lost both times | **灯 kept** on both takes |
| 灯坏了。我们……完蛋了。 | kept on 2 of 3 | kept on 3 of 3 |
| 我的眼睛……Ummm……眼镜。 | 眼睛 then 眼镜 | 眼睛 then 眼镜. 镜 falls 7.4 st (v3: 8.8) |
| 上面……面？又是面？！ | kept | kept |
| 下面？现在不是吃面的时候！ | kept | kept, all 4 takes |
| 认输？这次我听懂了。 | kept | kept |
| 不卖。四声。 | 四升 (same sound) | 四升 (same sound) |
| 不卖。 | kept | **only 不 heard.** The take is as long as v3's (0.44 s). Not sure; listen |
| ……谢谢。 | kept | heard as 谢谢，谢谢, and the take is 1 s longer. He may say it twice. Listen |
| "上 is up" | "Shang" | "sound". By pitch 上 falls 9.3 st, which fits. Not sure; listen |

All other English lines came back word for word.

**Pronunciation aid.** The v4 docs say IPA between forward slashes is understood. I swapped the character for Mandarin IPA with tone letters.

- 右 as `/joʊ˥˩/`: heard as 又又是哪边 on two takes out of two. 又 is the same sound as 右, so this is the first time that line has come back right in any test. The plain text failed on two v4 takes, on a stitched take, and on every v3 take.
- By pitch the fourth tone is less certain: the first 右 falls in one IPA take and rises in the other. The line is panicked and very high (290 to 314 Hz), so your ear has to judge the tone.
- 灯 as `/tɤŋ˥/`: worse. Heard as 曾, while plain 灯 was right both times. Don't use IPA where the plain character already works.
- IPA costs more characters (32 against 20 for that line).

## Request stitching: accepted, no clear gain

v3 refused these fields. v4 accepts both `previous_text` / `next_text` and `previous_request_ids` with no error. One take each, scenes 3 and 5:

- Stitched lines did not match the rest of the episode better than unstitched ones. 右 line: 0.50 and 0.46 plain, 0.44 stitched, 0.41 with text context. Shouted 下面: 0.47, 0.50, 0.47 plain, 0.51 stitched. 灯坏了: 0.57 and 0.64 plain, 0.61 stitched. The last 下面？ dropped from 0.42 to 0.29.
- Stitching did not fix 右 either (没有，没有 again; with text context, 哟，又是哪边).
- Pitch and level of the stitched takes are within the normal spread. Whether the joins flow better is for your ear: `checks.mp3` from 0:47 and from 1:12.

## Cost

- v4 charges one credit per character, tags included, the same as v3. Logan's 18 lines are **844 credits a pass**.
- v3 needed about three takes of each shouted line to pick a matching pitch, so 2,500 to 3,000 an episode. On v4 the takes repeat, so I'd budget **about 1,000 to 1,300** for his part of an episode: one pass plus retakes for the few lines that lose a word.
- `eleven_v4_turbo` is listed at half price. Not tested.
- Credits here: 2,746 before, 1,508 after (1,238 used: 844 episode, 100 repeat takes, 157 on 右 and 灯, 137 on stitching). Nothing was paid for.

## Not done

- Stability other than 0.5, the Similarity setting, and `eleven_v4_turbo` were not tried.
- No retakes were made for 不卖 or ……谢谢. Each is one take.
- The Will voice was not run on v4.

## Files

- `cues.md`: start times for all three reels, text sent, heard-as, Hz and dB, v3 beside v4
- `takes/`: `s<scene>r<row>.mp3` is the episode; `con_` repeat takes, `ipa_` pronunciation aid, `st_ids_` / `st_text_` stitching, `_b` a second plain take
- `requests.json`: each request and its credit cost
- `timestamps.json`: character timings from the API (tag text included, to be skipped for mouth shapes)
- `identity.json`, `identity_extra.json`: voice-print scores
- `measurements.json`, `stt.json`: pitch, level, tone check and transcripts
- `tools/`: `el4.py` makes a take, `run1.py` and `extra.py` hold what was requested, `spk_v4.py` scores repeat and stitched takes (the 18-line scores come from `../v3-sts/tools/spk.py`), `stt.mjs` transcribes, `build.py` makes the reels and `cues.md`
