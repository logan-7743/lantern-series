# Episode 6, scene 5: 反应, build review

- `scene5.mp4`: captions, 1920x1080, 24 fps, 92.9 s (script estimate about 97 s), 43 shots
- `scene5.clean.mp4`: same, no captions. `scene5.subs.json`: 23 cues
- `audio/scene5.wav` (mix), `audio/scene5.sfx_dialogue.wav` (music-free stem), `audio/scene5.music.wav`
- `gen/` drawings and patches (`gen/raw/` before code repairs), `scripts/`, `prompts/`, `qc/fin_*.jpg` (contact sheets of the final file)
- Final drawing, for scene 6: `gen/bai.png`

I cannot hear. Every audio statement comes from transcription, pitch tracking and level meters.

## Shots
| time | row | shot |
|---|---|---|
| 0.0 | 1 | 老六 on the roof ridge, one move down the last flight to Logan. Card 山顶 |
| 4.7 | 2 | His view of the sign, bare blur, then the sign sharp. Card 台阶 / 级 |
| 8.9 | 3 | She passes him three times: 第六趟, 第七趟, 第八趟. Card 趟 |
| 14.2 | 4 | Logan at paving height, her shoes; tilt up to the shadow-boxing. Card 铁兰 |
| 19.9 | 5 | 你好……我……Ummm…… (wide), 我有反应了 (close), 2 s of wind and one leaf |
| 26.9 | 6 | 离我远一点, then her back foot is out and the monkeys are at the rail |
| 30.8 | 7 | 丝雨. Card 高原反应 / 我有反应了 |
| 34.7 | 8 | Both palms up, snap push on 我对你 |
| 39.3 | 9 | 铁兰 close, one eyebrow |
| 42.2 | 10-11 | 冠军, the palm on the lens, the black live picture and chat. Cards 冠军, 训练 |
| 49.3 | 12 | He points left-handed; blur of the eave |
| 53.2 | 13 | 铁兰 looks up; the eave; music in. Card 牙套 / 追不上 |
| 58.4 | 14 | 丝雨, then the three-way with whip pans: spies, banana, monkey, Logan |
| 62.6 | 15 | The monkey's view, HUD |
| 66.1 | 16-18 | Phone up, the grab, the finger on 预订, 别按, passport page, the bite. Card 按 |
| 73.6 | 19 | Net, white frame, burst, 瘦哥 on the pole, 胖哥 in the burner |
| 77.1 | 20 | 在哪儿, blue-white blur, the glasses going out over the clouds |
| 81.0 | 21 | Chopsticks, one click, gold glint |
| 84.1 | 22 | Phone in the noodles, splash, ripples, two red drops. The held note stops |
| 87.3 | 23 | From the glasses along the arm to 白师父 from behind |

## Departures
- Row 2: his nose on the sign is not shown; it goes from blur to a sharp sign.
- Row 11: 我在训练 is heard over the black chat picture, so her face is not seen for either line.
- Row 13: the glasses are already in 老六's hand being chewed, not first on his face.
- Row 14: Logan is seen from behind. In a front view the model kept raising his right arm.
- Row 15: only the fat hand and the banana are seen, not 胖哥 himself. No status corner.
- Row 19: the banana is not in the net drawing. 瘦哥 and 胖哥 are two halves of one drawing joined by a whip.
- Rows 7, 10, 13 and 18: cards stay up across a cut so that they last 2.5 s.
- Small English glosses on the sign card, HUD, chat and phone pages. A number pad is drawn under 请输入护照号码.

## Weak spots
- 73.6 to 74.3: the net comes down beside and behind the monkey's head; the catch itself is the white frame.
- 81.0: the chopsticks grip the rim next to the bridge, one in front and one behind, not the exact middle of the bridge.
- 77.9: the first half second of the blur is plain blue.
- 68.9: the phone behind the finger is a code drawing in front of a blurred set, not 老六's own hand holding it.
- Shadow-boxing is one drawing: the punches are jolts, air lines and sound, not new arm poses.
- The run past him is one drawing per lap; her legs do not cycle.
- Code repairs on drawings: slap mark placement, gold hinges, 胖哥's ash, 铁兰's eyebrow.

## Lines to listen to
- 03 第六趟: transcription hears 第六套 in every take. The tone falls correctly; check that 趟 has its -ng.
- 11 我在训练: the voice file alone transcribes as scripted; cut from the final mix the 在 is dropped.
- 05 and 08 反应: 反 is low (about 90 to 105 Hz) and 应 peaks and falls. 07: 应 peaks and only falls slightly before the pause.
- 18 按 falls (182 to 100 Hz).
- 10 is cut off on 家人们 by the slap on purpose.

## Checks
- Both files decode with 0 errors. freezedetect at n=0.001 and 0.003, 0.5 s: no holds anywhere.
- -16.1 LUFS, true peak -1.7 dBFS. No music before row 13; from there it is at least 13 dB under every line.
- No all-capital words in the text sent to the English voice; GFC (row 10) goes to the Chinese voice as letters.
- Lines cut from the final mix transcribe as scripted, except 03 and 11 above and same-sound characters (铁栏 for 铁兰, 他 for 它).
- 181 frames taken from the encoded file (start, middle and end of every shot) checked on contact sheets, about 25 of them at half size.

Images: 39 calls, US$2.98 of 3.20.
