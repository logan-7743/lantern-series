# Cue sheet: v3 takes passed through speech-to-speech

Source: the 18 `eleven_v3` Liam takes in `../v3-episode/ep03_logan_v3.mp3`, unchanged. Each was sent to `eleven_multilingual_sts_v2` (voice changer) with one fixed target voice, default settings.
Times are positions in each file. A soft low tone marks each new scene or group. "Heard as" is Azure speech-to-text of the converted take; Hz is the median pitch; dB is the level the converter gave back (higher = louder).
In the reels each converted take is set back to the level of its v3 take ("gain" column), except in the `_rawlevel` reel.
"Follows v3" is how closely the pitch movement tracks the original take, 1.00 = the same melody; the number after it is how far the whole line moved up or down in semitones.

## A. `ep03_logan_v3_sts_liam.mp3` (v3 Liam → voice changer → Liam)

Length 1:15.2.

| Start | Scene.row | He says | Heard as (converted) | Heard as (v3 original) | Words kept? | Hz v3 → now | dB v3 → now | gain | Follows v3 |
|---|---|---|---|---|---|---|---|---|---|
| 0:01.5 | 1.3 | 不卖。四声。 | 不卖四神。 | 不卖四升。 | nearly: 声 heard as 神 (v3 take: 升, the same sound as 声) | 122 → 110 | -21.4 → -20.6 | -0.8 | 0.85, -1.8 st |
| 0:03.6 | 1.7 | 不卖。 | 不卖。 | 不卖。 | yes | 95 → 177 | -22.6 → -12.0 | -10.6 | 0.85, +7.6 st |
| 0:04.7 | 1.8 | And here's your free hat back. | And here's your free hat back. | And here's your free hat back. | yes | 112 → 102 | -26.7 → -19.4 | -7.3 | 0.96, -1.7 st |
| 0:07.0 | 1.17 | ……谢谢。 | 谢谢。 | 谢谢。 | yes | 89 → 123 | -29.2 → -18.1 | -11.1 | 0.98, +3.9 st |
| 0:10.6 | 2.10 | 上面……面？又是面？！ | 上面面又是面。 | 上面面。 又是面。 | yes: 上面, 面, 又是面 all heard | 163 → 132 | -21.7 → -18.9 | -2.8 | 0.96, -2.8 st |
| 0:15.3 | 2.12 | Above. 上 is up. I KNEW that one. | Above, Sheng is up. I knew that one. / as Chinese: Above shung is up。I knew that one。 | Above, Shang is up. I knew that one. | yes: 上 heard as "Sheng" | 143 → 163 | -20.5 → -19.6 | -0.9 | 0.98, +0.9 st |
| 0:20.2 | 2.15 | Iowa Harvest. Parking edition. | Iowa Harvest parking addition. | Iowa Harvest Parking Edition. | yes ("addition" for "edition" sounds the same) | 103 → 127 | -24.0 → -22.0 | -2.0 | 0.99, +2.1 st |
| 0:25.0 | 3.4 | He SLAPPED me. Who SLAPS? | He slapped me. Who slaps? | He slapped me. Who slaps? | yes | 286 → 122 | -18.6 → -20.8 | +1.1 | 0.94, -10.2 st |
| 0:28.7 | 3.8 | 右……右是哪边？！ | Bill mielsonabian。 | 没有，没有，是哪边。 | NO, worse than v3: the whole line came back as non-Chinese noise; v3 lost 右 but kept 是哪边 | 262 → 170 | -18.0 → -17.7 | -0.3 | 0.87, -7.5 st |
| 0:31.0 | 3.12 | 下面？现在不是吃面的时候！ | 下面，现在不是吃面的时候。 | 下面，现在不是吃面的时候。 | yes: 下面 and 吃面 both heard | 234 → 216 | -19.7 → -17.2 | -2.5 | 0.98, -1.8 st |
| 0:34.7 | 3.16 | …Of course you did. | Of course you did. | Of course you did. | yes | 92 → 107 | -29.2 → -20.1 | -9.1 | 0.42, +4.4 st |
| 0:37.9 | 4.1 | No lamp. No Siyu. No glasses. …Okay. Just wrestling, then. | No lamp. No, see you. No glasses. Oh, OK. Just wrestling then. | No lamp. No, see you. No glasses. OK, just wrestling then. | yes, but an extra "Oh" before "OK": the exhale may have become a voiced sound | 86 → 100 | -34.1 → -25.2 | -8.9 | 0.9, +1.2 st |
| 0:47.3 | 4.8 | 认输？这次我听懂了。 | 认输，这次我听懂了。 | 认输，这次我听懂了。 | yes: 认输 and 听懂 both heard | 105 → 111 | -29.8 → -25.5 | -4.3 | 0.94, +0.5 st |
| 0:53.1 | 5.3 | 谢谢。我的眼睛……Ummm……眼镜。 | 谢谢我的眼睛，嗯，眼睛。 | 谢谢我的眼睛，嗯，眼镜。 | NO: 眼镜 now heard as 眼睛 both times, so the joke's two words came back as one (v3: 眼睛 then 眼镜) | 108 → 99 | -23.4 → -23.6 | +0.2 | 0.91, -2.0 st |
| 0:58.5 | 5.8 | Your guy crushed it. With two fingers. Also, he's asleep. | Your guy crushed it with two fingers. Also, he's asleep. | Your guy crushed it with two fingers. Also, he's asleep. | yes | 99 → 115 | -27.6 → -22.3 | -5.3 | 0.94, +2.2 st |
| 1:03.8 | 5.13 | 丝雨……灯……死了。 | 词语动词了。 | 思雨。 冻死了。 | NO, worse than v3: 丝雨 heard as 词语, 灯……死了 as 动词了 (v3 lost only 灯) | 118 → 136 | -27.7 → -21.6 | -6.1 | 0.93, +1.5 st |
| 1:08.2 | 5.15 | 灯坏了。我们……完蛋了。 | 灯坏了。 我们。 完蛋了。 | 灯坏了。 我们。 完蛋了。 | yes: 灯 heard | 85 → 120 | -34.4 → -27.8 | -6.6 | 0.9, +5.5 st |
| 1:13.5 | 5.19 | ……下面？ | 下面。 | 下面。 | yes | 93 → 122 | -27.2 → -17.2 | -10.0 | 0.96, +3.6 st |

## B. `ep03_logan_v3_sts_harry.mp3` (v3 Liam → voice changer → Harry)

Length 1:15.2.

| Start | Scene.row | He says | Heard as (converted) | Heard as (v3 original) | Words kept? | Hz v3 → now | dB v3 → now | gain | Follows v3 |
|---|---|---|---|---|---|---|---|---|---|
| 0:01.5 | 1.3 | 不卖。四声。 | 不卖四身。 | 不卖四升。 | nearly: 声 heard as 身 | 122 → 157 | -21.4 → -20.4 | -1.0 | 0.96, +3.9 st |
| 0:03.6 | 1.7 | 不卖。 | 不卖。 | 不卖。 | yes | 95 → 139 | -22.6 → -18.4 | -4.2 | 0.77, +5.1 st |
| 0:04.7 | 1.8 | And here's your free hat back. | And here's your free hat back. | And here's your free hat back. | yes | 112 → 105 | -26.7 → -21.7 | -5.0 | 0.95, -1.3 st |
| 0:07.0 | 1.17 | ……谢谢。 | 谢谢。 | 谢谢。 | yes | 89 → 84 | -29.2 → -24.0 | -5.2 | 1.0, -1.8 st |
| 0:10.6 | 2.10 | 上面……面？又是面？！ | 上面面又是面。 | 上面面。 又是面。 | yes | 163 → 181 | -21.7 → -21.4 | -0.3 | 0.98, +2.1 st |
| 0:15.3 | 2.12 | Above. 上 is up. I KNEW that one. | Above, Sheng is up. I knew that one. / as Chinese: Above shung is up。I knew that one。 | Above, Shang is up. I knew that one. | yes: 上 heard as "Sheng" | 143 → 225 | -20.5 → -20.2 | -0.3 | 0.97, +6.8 st |
| 0:20.3 | 2.15 | Iowa Harvest. Parking edition. | Iowa Harvest. Parking addition. | Iowa Harvest Parking Edition. | yes ("addition") | 103 → 108 | -24.0 → -22.0 | -2.0 | 0.98, +2.8 st |
| 0:25.0 | 3.4 | He SLAPPED me. Who SLAPS? | He slapped me. Who slaps? | He slapped me. Who slaps? | yes | 286 → 229 | -18.6 → -25.6 | +5.4 | 0.97, -1.1 st |
| 0:28.8 | 3.8 | 右……右是哪边？！ | Miu Miu是哪边？ | 没有，没有，是哪边。 | NO: 右…右 heard as "Miu Miu"; 是哪边 kept (same level of failure as v3) | 262 → 208 | -18.0 → -20.3 | +1.1 | 0.87, -3.2 st |
| 0:31.0 | 3.12 | 下面？现在不是吃面的时候！ | 下面，现在不是吃面的时候。 | 下面，现在不是吃面的时候。 | yes | 234 → 222 | -19.7 → -21.9 | +2.2 | 0.97, -1.3 st |
| 0:34.7 | 3.16 | …Of course you did. | Of course you did. | Of course you did. | yes | 92 → 92 | -29.2 → -25.8 | -3.4 | 0.94, +1.5 st |
| 0:37.8 | 4.1 | No lamp. No Siyu. No glasses. …Okay. Just wrestling, then. | No lamp. No, see you. No glasses. OK. Just wrestling then. | No lamp. No, see you. No glasses. OK, just wrestling then. | yes | 86 → 76 | -34.1 → -28.0 | -6.1 | 0.96, -1.8 st |
| 0:47.3 | 4.8 | 认输？这次我听懂了。 | 认输，这次我听懂了。 | 认输，这次我听懂了。 | yes | 105 → 123 | -29.8 → -22.0 | -7.8 | 0.89, +1.4 st |
| 0:53.1 | 5.3 | 谢谢。我的眼睛……Ummm……眼镜。 | 谢谢我的眼睛，嗯，眼睛。 | 谢谢我的眼睛，嗯，眼镜。 | NO: 眼镜 heard as 眼睛 both times | 108 → 101 | -23.4 → -25.2 | +1.8 | 0.93, -1.4 st |
| 0:58.5 | 5.8 | Your guy crushed it. With two fingers. Also, he's asleep. | Your guy crushed it with two fingers. Also, he's asleep. | Your guy crushed it with two fingers. Also, he's asleep. | yes | 99 → 111 | -27.6 → -23.4 | -4.2 | 0.91, +1.4 st |
| 1:03.8 | 5.13 | 丝雨……灯……死了。 | Say you don't sula。 | 思雨。 冻死了。 | NO, worse than v3: whole line came back as English-sounding noise | 118 → 134 | -27.7 → -23.5 | -4.2 | 0.95, -0.8 st |
| 1:08.2 | 5.15 | 灯坏了。我们……完蛋了。 | 蒸坏了。 啊，我们完蛋了。 | 灯坏了。 我们。 完蛋了。 | NO: 灯 heard as 蒸, and the sigh became a voiced 啊 | 85 → 86 | -34.4 → -27.7 | -6.7 | not measurable (the pitch tracker slipped on this very low, creaky line) |
| 1:13.5 | 5.19 | ……下面？ | 下面。 | 下面。 | yes | 93 → 180 | -27.2 → -22.2 | -5.0 | 0.93, +11.4 st |

## C. `ab_compare.mp3`: original, then converted, six lines from quiet to shouted

Length 1:04.8. For each line: the v3 take as it is in the episode stream, then the same take after conversion to Liam (level set back to match). A tone between lines.

| Start | Line | Which | Hz | dB as delivered |
|---|---|---|---|---|
| 0:01.5 | 灯坏了。我们……完蛋了。 | v3 original | 85 | -34.4 |
| 0:06.9 | 灯坏了。我们……完蛋了。 | converted to Liam | 120 | -27.8 |
| 0:13.7 | 认输？这次我听懂了。 | v3 original | 105 | -29.8 |
| 0:18.9 | 认输？这次我听懂了。 | converted to Liam | 111 | -25.5 |
| 0:24.7 | 谢谢。我的眼睛……Ummm……眼镜。 | v3 original | 108 | -23.4 |
| 0:30.1 | 谢谢。我的眼睛……Ummm……眼镜。 | converted to Liam | 99 | -23.6 |
| 0:37.0 | 上面……面？又是面？！ | v3 original | 163 | -21.7 |
| 0:41.7 | 上面……面？又是面？！ | converted to Liam | 132 | -18.9 |
| 0:47.9 | He SLAPPED me. Who SLAPS? | v3 original | 286 | -18.6 |
| 0:51.7 | He SLAPPED me. Who SLAPS? | converted to Liam | 122 | -20.8 |
| 0:56.9 | 下面？现在不是吃面的时候！ | v3 original | 234 | -19.7 |
| 1:01.1 | 下面？现在不是吃面的时候！ | converted to Liam | 216 | -17.2 |

## D. `settings_test.mp3`: three lines, six versions each

Length 1:21.3. Target voice Liam every time. A tone between lines.

| Start | Line | Version | Heard as | Hz | dB as delivered | Voice-print match to the 18 converted lines |
|---|---|---|---|---|---|---|
| 0:01.5 | 下面？现在不是吃面的时候！ | v3 original | 下面，现在不是吃面的时候。 | 234 | -19.7 | 0.34 |
| 0:05.7 | 下面？现在不是吃面的时候！ | default settings | 下面，现在不是吃面的时候。 | 216 | -17.2 | 0.74 |
| 0:09.4 | 下面？现在不是吃面的时候！ | stability 0.9, similarity 0.95 | 下面，现在不是吃面的时候。 | 260 | -17.1 | 0.69 |
| 0:13.1 | 下面？现在不是吃面的时候！ | stability 0.5, similarity 1.0 | 下面，现在不是吃面的时候。 | 234 | -18.0 | 0.73 |
| 0:16.7 | 下面？现在不是吃面的时候！ | stability 0.2, similarity 0.75 | 下面，现在不是吃面的时候。 | 239 | -16.6 | 0.71 |
| 0:20.4 | 下面？现在不是吃面的时候！ | newer model `eleven_voice_changer_v2`, default settings | 下面，现在不是吃面的时候。 | 160 | -19.8 | 0.6 |
| 0:25.5 | He SLAPPED me. Who SLAPS? | v3 original | He slapped me. Who slaps? | 286 | -18.6 | 0.27 |
| 0:29.2 | He SLAPPED me. Who SLAPS? | default settings | He slapped me. Who slaps? | 122 | -20.8 | 0.72 |
| 0:33.0 | He SLAPPED me. Who SLAPS? | stability 0.9, similarity 0.95 | He slapped me. Who slaps? | 142 | -19.9 | 0.73 |
| 0:36.7 | He SLAPPED me. Who SLAPS? | stability 0.5, similarity 1.0 | He slapped me. Who slaps? | 161 | -20.0 | 0.77 |
| 0:40.4 | He SLAPPED me. Who SLAPS? | stability 0.2, similarity 0.75 | He slapped me. Who slaps? | 148 | -21.8 | 0.71 |
| 0:44.1 | He SLAPPED me. Who SLAPS? | newer model `eleven_voice_changer_v2`, default settings | He slapped me. Who slaps? | 133 | -22.1 | 0.64 |
| 0:49.3 | 灯坏了。我们……完蛋了。 | v3 original | 灯坏了。 我们。 完蛋了。 | 85 | -34.4 | 0.17 |
| 0:54.7 | 灯坏了。我们……完蛋了。 | default settings | 灯坏了。 我们。 完蛋了。 | 120 | -27.8 | 0.58 |
| 1:00.0 | 灯坏了。我们……完蛋了。 | stability 0.9, similarity 0.95 | 灯坏了。 我们。 完蛋了。 | 119 | -27.2 | 0.59 |
| 1:05.3 | 灯坏了。我们……完蛋了。 | stability 0.5, similarity 1.0 | 灯坏了。 啊我们。 完蛋了。 | 92 | -25.4 | 0.62 |
| 1:10.6 | 灯坏了。我们……完蛋了。 | stability 0.2, similarity 0.75 | 顶坏了。 啊我们。 完蛋了。 | 105 | -25.8 | 0.46 |
| 1:16.0 | 灯坏了。我们……完蛋了。 | newer model `eleven_voice_changer_v2`, default settings | 扔坏了。 我们完蛋了。 | 121 | -24.4 | 0.52 |

## Tone check by pitch (rough: uses the character timings of the v3 take, which the converted take shares)

| Syllable | v3 original | → Liam | → Harry |
|---|---|---|---|
| 眼睛 jing, light and neutral | 110 → 131 Hz (+3.0 st) | 111 → 120 Hz (+1.3 st) | 106 → 118 Hz (+1.8 st) |
| 眼镜 jìng, should fall | 136 → 82 Hz (-8.8 st) | 127 → 85 Hz (-7.0 st) | 114 → 81 Hz (-6.1 st) |
| 灯 dēng, should stay high and level | 119 → 97 Hz (-3.5 st) | 162 → 159 Hz (-0.3 st) | 124 → 129 Hz (+0.8 st) |
| 上 shàng, should fall | 195 → 123 Hz (-8.0 st) | 194 → 135 Hz (-6.3 st) | 292 → 196 Hz (-6.9 st) |
| 下 xià, should fall | too short to measure | too short to measure | too short to measure |
| 输 shū, should stay high and level | 151 → 172 Hz (+2.3 st) | 176 → 196 Hz (+1.9 st) | 190 → 217 Hz (+2.3 st) |
