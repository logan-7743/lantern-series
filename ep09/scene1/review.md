# Episode 9, scene 1 (豆腐): review

`scene1.mp4` (captions) and `scene1.clean.mp4` (no captions). 49.35 s, 17 shots, script rows 1-14.

Shared drawing for scenes 3 and 5: `gen/shared/belt_press.png` (blank plate), `belt_quad.json`, `belt_press_gfc.png` (plate already printed) and the marker `gen/shared/READY`. Use the printed one, or `scripts/belt_print.py`, so the plate looks the same everywhere: the engraved ring in `ui9.belt_on` cuts through the letters, and this scene prints without it.

## Shots

| Start (s) | Row | Shot | Line |
|---|---|---|---|
| 0.00 | 1 | Logan in the street door, arms wide, giant caption | 你好！我来挨打！ |
| 2.28 | 2 | 铁妈, cleaver up, smiling | ……吃了吗？ |
| 4.55 | 3 | the whole shop, sign, belt; money and visa line; 训练基地·到了 | none |
| 7.80 | 4 | Logan, 刘丝雨, 白师父 | 冠军……住在豆腐店？ |
| 10.64 | 5 | the belt on the press, dripping; card 豆腐 | 冠军也要三点起床，磨豆子。 |
| 14.39 | 6 | hand on heart; her eyes open | 太好了！我最爱吃铁兰的豆腐！ |
| 18.27 | 7 | the cleaver stops; 铁兰 in the back door; silence and one drip | none |
| 20.82 | 8 | the whisper; card with and without 家 | “吃她的豆腐”……是占她便宜。用手。 |
| 24.93 | 8 | he looks at his hands | none |
| 26.38 | 9 | palms out | 我没吃过！一口都没吃过！ |
| 29.20 | 10 | the bowl, then the two faces; card 亏 | ……那你亏了。 |
| 32.84 | 11 | the sacks with a blanket | 床。 |
| 35.54 | 12 | 铁兰 winds the wrap | 规矩：我打，你说。 |
| 38.45 | 13 | her fist and face; card 声调 | 说错一个声调，挨一下。 |
| 41.93 | 14 | he mutters over the bowl | ……I'm gonna die in a tofu shop. |
| 45.00 | 14 | he tastes it | none |
| 46.45 | - | title | none |

## Departures from the script

- 49 s against the 58 s estimate. The lines are short.
- Row 6: he lays his right hand on his heart, not the left, and at chest height.
- Row 7: the picture holds 铁妈 and 铁兰. 刘丝雨's wide eyes come just before it, at the end of row 6.
- Row 8: one silent shot is added after 用手: he looks at his own hands.
- 磨 is spoken mò, as `ep09/ref/README.md` settles it; the script's pinyin says mó.
- 床 is said off screen over the sacks.

## Weak spots

- 刘丝雨's hand covers her mouth in the whisper, so no lips move there.
- The drawing had ten sacks. The eleventh is one of them pasted on top by code, as a pillow.
- The shop is not one measured set: shelves, pots and the back door sit a little differently in the closer shots. The press has no belt in the row 7 drawing, so the camera leaves the press out.
- Corrections made in code: the gold barrel on the wrong side of his glasses, 铁妈's navy blouse in row 9, a lit street behind the curtain in row 12, green garnish in the last bowl.
- His raised fingertips are cut by the top of the frame in the first shot.
- The taste reads as pleasantly surprised more than amazed.
- 铁兰 has a slight frown at 35.5 and 38.5 s where the script wants no expression.
- Captions cross part of the bowl at 31 and 43 s; the tofu shows above them.
- Open mouths are one patch per face, so speech is open or closed only. The drawn steam does not move; only the wisps added in code do.
- 铁妈's voice is high for her age (median 292-345 Hz).

- The tofu is one slab at 43 s and cubes with beans at 45 s. The corner where he mutters shows a lit street at the right; the tasting shot has a window there.

## Checks

- 1920x1080, 24 fps, 1184 frames, h264, AAC 48 kHz stereo, both files. Full decode: 0 errors. 15 hard cuts found; the title comes in over the tasting shot.
- `freezedetect` (noise 0.0003, 0.5 s): nothing frozen.
- `check_scene.sh`: voices -13, gaps -34, floor -49, exit 0.
- Loudest 0.1 s: during lines -9.9 dBFS at 21.6 s; outside lines (effects and dialogue stem) -17.3 dBFS at 46.5 s, the title. Loudest effect is 3.2 dB under the voices' loud level.
- Mix -15.8 LUFS, peak -3.6 dBFS. Room sound 45.6 dB under the voices. Music at least 17.1 dB under every line.
- Cards against captions: 0 overlaps, also with `BILI` on.
- All 12 lines and the Bilibili line were transcribed back and match. Tones of 挨, 打, 磨, 亏, 床 checked by pitch. Nobody has listened to the sound: the checks are measurements.
- Full-size frames from the final file were looked at for every shot.
- Bilibili: row 8 is the only changed row: `qc/bili/row08.jpg`, `audio/bili/08.mp3`. No Bilibili video was rendered.

## Spending

US$1.62 of 1.85: 16 drawings and 2 sheets of mouth and eye patches. No drawing was redrawn.

## Lines to listen to

- 0.0 s 你好！我来挨打！ and 3.1 s ……吃了吗？ (very short)
- 11.1 s 磨豆子: mò
- 18.3 s: the chopping must stop dead, then one drip
- 20.9 s the whisper, and 用手 at its end
- 30.0 s ……那你亏了。
- 42.5 s the English line
