# v3 takes through the voice changer: does Logan become one person? (Dec 28)

The 18 `eleven_v3` takes from `../v3-episode/ep03_logan_v3.mp3` were not regenerated. Each one was sent as audio to ElevenLabs speech-to-speech (the "voice changer", `eleven_multilingual_sts_v2`) with one fixed target voice. Free tier, so everything here is for listening only, not for a published episode.

I can't hear. The numbers below say the voice print got steadier and the performance got flatter. Whether the result sounds like one man, and whether the acting you liked is still there, only your ear can say.

## Listen in this order

Open `cues.md` beside the player.

1. **`ab_compare.mp3` (1:05).** Six lines from quiet to shouted. Each is the v3 take, then the same take converted to Liam. This is the quickest way to hear what the converter keeps and what it takes away. Listen hardest to "He SLAPPED me" at 0:48 and 0:52.
2. **`ep03_logan_v3_sts_liam.mp3` (1:15).** All 18 lines converted to Liam. Play `../v3-episode/ep03_logan_v3.mp3` straight after it. Question: one man now?
3. **`ep03_logan_v3_sts_harry.mp3` (1:15).** The same 18 takes converted to Harry, the other young American stock voice (rougher; Will was left out because he tested flat).
4. **`settings_test.mp3` (1:21).** Three lines, six versions each: original, default, three settings, and the newer converter model.
5. `ep03_logan_v3_sts_liam_rawlevel.mp3` only if you are curious: the Liam reel with the converter's own loudness left in (see "Loudness" below).

The reels are 3 seconds shorter than the v3 stream. Line order, gaps and tones are the same and each take is the same length; the difference is quiet sound at the edges of takes that the trim now removes. That may mean breaths at the start or end of lines got thinner. Listen for it.

## Same person? The numbers say yes for Liam, barely for Harry

A speaker-recognition model (SpeechBrain ECAPA) turns each line into a voice print. The score compares two lines: 1.0 is the same print, around 0 is unrelated. Average over every pair of the 18 lines:

| | All 18 lines | Worst pair | Only the 11 lines of 2.5 s or more | One print per scene (5 scenes) |
|---|---|---|---|---|
| v3 Liam, as you heard it | 0.22 | -0.01 | 0.25 | 0.50 |
| **v3 → voice changer → Liam** | **0.48** | 0.18 | **0.55** | **0.80** |
| v3 → voice changer → Harry | 0.28 | -0.05 | 0.32 | 0.62 |
| For scale: v3 Will, his own 18 lines | 0.25 | -0.07 | 0.33 | 0.56 |
| For scale: a v3 Liam line against a v3 Will line | 0.13 | | | |

- Your ear was right about v3. Two Liam lines score 0.22 with each other; a Liam line against a Will line scores 0.13. Line to line, v3 Liam is only a little closer to himself than to a different voice.
- Converting to Liam roughly doubles the score, and the worst pair goes from "unrelated" to clearly related. Every one of the 18 lines moved closer to the group.
- Converting to Harry helped much less.
- Limits: the lines are short (seven are under 2.5 s), and short clips give noisy prints. This model also reacts to shouting and whispering, not only to who is speaking. So part of Liam's gain comes from the converter pulling shouts and murmurs toward a normal speaking voice, which is the cost described next.

A cruder check with no model (distance between average spectral shape) points the same way: 5.0 for v3, 3.8 for Liam, 4.3 for Harry, lower is closer.

## Emotion: the melody inside each line survives, the extremes do not (Liam)

| | v3 | → Liam | → Harry |
|---|---|---|---|
| Lowest to highest line, median pitch | 85 to 286 Hz, **21.0 st** | 99 to 216 Hz, **13.5 st** | 76 to 229 Hz, **19.1 st** |
| Pitch movement inside a line (average) | 10.3 st | 11.6 st | 10.8 st |
| Converted line follows the original's melody (1.0 = same) | | 0.94 | 0.95 |
| Loudest to quietest line, as the converter returns it | 16.4 dB | 15.8 dB | 9.6 dB |
| Does that loudness order match v3's (1.0 = same) | | 0.58 | 0.64 |

- Within a line, the rises and falls are copied closely in both voices.
- Between lines, Liam's converter pulls everything toward his normal pitch. "He SLAPPED me" drops from 286 to 122 Hz (10 semitones). 右……右是哪边 drops from 262 to 170. The quiet 灯坏了 rises from 85 to 120. Only the shouted 下面 stays up (234 to 216).
- In v3 the three loud scene 3 lines stood far above everything else. After conversion to Liam, a calm 不卖 (177 Hz) sits higher than two of them.
- Harry keeps the highs (229, 208, 222 Hz for the three loud lines), which fits his lower identity score. On these 18 lines, the more of the performance the converter kept, the less it unified the voice.

**Loudness.** The converter evens out volume: the calm 不卖 came back as the loudest line of all (-12 dB) and the quietest lines came back 6 to 9 dB louder. That is easy to undo, so in the main reels each converted take is set back to the level of the v3 take it came from. One volume change per take, nothing else. The `_rawlevel` reel shows what the converter returns on its own.

## Words: slightly worse than v3

Azure speech-to-text on every converted take. v3 had 2 lines with a lost word. Liam-converted has 3 (plus one near miss), Harry-converted has 4.

| Line | v3 | → Liam | → Harry |
|---|---|---|---|
| 右……右是哪边？！ | 右 lost, 是哪边 kept | whole line unrecognisable | 右 lost, 是哪边 kept |
| 丝雨……灯……死了。 | 灯 lost | 丝雨 and 灯 both lost (词语动词了) | whole line unrecognisable |
| 灯坏了。我们……完蛋了。 | kept | kept | 灯 heard as 蒸, sigh became 啊 |
| 我的眼睛……Ummm……眼镜。 | 眼睛 then 眼镜 | 眼睛 both times | 眼睛 both times |
| 不卖。四声。 | 四升 (same sound) | 四神 | 四身 |
| 上面……面？又是面？！ | kept | kept | kept |
| 下面？现在不是吃面的时候！ | kept | kept | kept |
| 认输？这次我听懂了。 | kept | kept | kept |
| ……下面？ | kept | kept | kept |

- The converter did not repair either line v3 got wrong, and made both a little worse.
- 眼镜: the transcriber no longer tells it from 眼睛, but by pitch the last syllable still falls 7.0 semitones for Liam and 6.1 for Harry (8.8 in v3), and 睛 stays level. So the fourth tone is probably still there and slightly softened. This one needs your ear.
- The other tones measured (上 falling, 灯 level, 输 level) kept their shape. Table at the bottom of `cues.md`.
- "No lamp…" converted to Liam picked up an extra "Oh" before "Okay". The exhale may have turned into a voiced sound. The sigh in 灯坏了 did the same in some versions.
- All the English lines kept their words.

## Settings did not matter much

Three lines, target Liam. "Match" is the voice-print score against the other converted lines.

| Version | 下面 shout: Hz, match | SLAPPED: Hz, match | 灯坏了: Hz, match |
|---|---|---|---|
| v3 original | 234, 0.34 | 286, 0.27 | 85, 0.17 |
| Default | 216, 0.74 | 122, 0.72 | 120, 0.58 |
| Stability 0.9, similarity 0.95 | 260, 0.69 | 142, 0.73 | 119, 0.59 |
| Stability 0.5, similarity 1.0 | 234, 0.73 | 161, 0.77 | 92, 0.62 |
| Stability 0.2, similarity 0.75 | 239, 0.71 | 148, 0.71 | 105, 0.46 |
| Newer model `eleven_voice_changer_v2` | 160, 0.60 | 133, 0.64 | 121, 0.52 |

- Higher stability or similarity did not raise the match in any clear way, and did not flatten more than the default already does. No setting brought "SLAPPED" back above 161 Hz.
- Similarity 1.0 looks marginally best (highest match on two lines, and the quiet line stayed low at 92 Hz). One take per cell, so treat that as a hint.
- Low stability hurt the quiet line (match 0.46, 灯 heard as 顶).
- The newer converter model works on the free tier but scored lower here, pulled the shout down further (160 Hz) and lost 灯. The docs list `eleven_multilingual_sts_v2` as deprecated in favour of it, so the model used for these reels may not be offered for long.

## What I would take from this

- If the Liam reel sounds like one man to you and the A/B still has the acting, the two-step method works and the remaining job is the loud lines: for those, try similarity 1.0, or leave them unconverted and use the v3 take as it is.
- If the A/B sounds flattened, the numbers agree with you, and the converter is trading away the thing v3 was good at.
- Not tested: a custom or cloned target voice, which needs a paid plan.

## Cost of the two-step method

- Voice changer: 1,000 credits per minute of audio sent in (27 credits for a 1.6 s line), whatever the model or settings. Logan's 18 lines are 66 s, so **1,095 credits per target voice**.
- v3 for the same lines was 844 credits a pass, about 2,500 to 3,000 with retakes.
- Together: roughly **3,600 to 4,100 credits for Logan's part of an episode**, if only the takes you keep are converted. A converted retake costs the conversion again.
- Credits here: 5,740 before, 2,746 after (2,994 used: 1,095 Liam, 1,095 Harry, 804 on the settings test). Nothing was paid for.

## Files

- `cues.md`: start times for every reel, what each take was heard as, pitch and level before and after
- `takes/`: `liam_<take>.mp3` and `harry_<take>.mp3` are the conversions; `liam_stab…`, `liam_vc2_…` are the settings test. Source takes stay in `../v3-episode/takes/`
- `requests.json`: each request and its credit cost
- `identity.json`: voice-print scores, per line and per set
- `measurements.json`, `stt.json`: pitch, level, tone check and transcripts
- `tools/`: `sts.py` converts, `spk.py` scores identity (needs a Python with torch and speechbrain), `stt.mjs` transcribes, `build.py` makes the reels and `cues.md`
