# Episode 7, scene 6 (站): review

`scene6.mp4` (captions) and `scene6.clean.mp4` (no captions). 64.1 s, 33 shots. Both files decode with 0 errors. No frozen stretch of 0.4 s or more. Checked in the encoded file: the start, middle and end of every shot, open mouths, and every card.

## Shots

| Start (s) | Row | Shot | Line or card |
|---|---|---|---|
| 0.0 / 2.7 | 1 | knee on belly lands; press | 我在上面！ / 浮固 card |
| 3.6 | 2 | his view, the arm lit, status corner | 建议：十字固 94% |
| 6.3 / 8.1 | 3 | Logan with the wrist; 陆野 below | 打断？ |
| 9.4 | 4 | he folds the arm back and pats it twice | ……不打断。 |
| 11.5 / 14.2 | 5 | 刘丝雨 at the ropes; Logan | 上面不算！站着才算！站！ / 才 card |
| 15.4 / 16.8 | 6 | the ankle is grabbed; he falls | none |
| 18.5 / 21.5 | 7 | gift belt on the wall; 陆野 lit gold | none |
| 23.1 / 24.4 | 8 | 白师父; technical stand-up | 站。 |
| 27.1 | 9 | his view, the leg comes | status corner |
| 29.5 / 30.5 | 10 | 刘丝雨; the wind of the kick | 守仁！！ |
| 31.1 to 39.9 | 11-13 | the foot stops; 陆野, his arm, Logan, the planted foot | silence |
| 40.9 to 44.3 | 13-14 | silence breaks, hips, leg back, up on the bell | none |
| 47.3 / 49.1 | 15 | face to face; 陆野 | ……你又没躲。 |
| 51.1 | 16 | Logan | 你也没踢。 / 又, 也 card |
| 54.0 / 56.7 | 17-18 | the fist; one second of nothing, then the wall | 我……硬了！！ / 建议改名：硬哥 |
| 60.8 / 62.6 | 19 | 陆野 backs off; 白师父 and his paper | ……离我远一点。 |

## Departures from the script

- The clock runs slower than real time, so that it shows the script's value in every row. It never goes backward and reaches 0:00 on the bell.
- Added shots: the press, 陆野 after 打断？, Logan's face after 站！, 陆野 lit gold, the wind of the kick, the two standing face to face. Without them single framings ran past four seconds.
- The wrist shot shows Logan and the hand only. The image service refused every version with 陆野 lying in it, so he follows in his own shot.
- The frozen kick (31.1 s) is seen from behind Logan's right shoulder, the view of row 9. It starts close on the elbow and the stopped foot, with dark air between them, and pulls back until 陆野's face is in. An earlier side view looked like a kick that had landed.
- The 才 card runs over the cut from 刘丝雨 to Logan, to stay up long enough.
- The ring is drawn without ropes in most fight shots.

## Weak spots

- 陆野's raised arm (3.6 s) and the arm Logan folds onto his chest (9.4 s) are assembled in code from separate drawings, because the service refused the poses. The folded hand has a harder outline than the rest, and its forearm is hidden behind Logan's gloves.
- In the wrist shot the hand comes up from below the frame. Which way the arm runs is only clear from the shots around it.
- At 47.3 s Logan holds his right ribs with his left hand. That is the right side, but it is easy to misread in profile.
- The frozen kick is built from several edits: 陆野's kicking leg was turned at the hip in code, then the shorts were redrawn where it joins. His gloves have mint edges that the other shots do not, and the slit in his eyebrow is missing.
- 24.4 to 27.1 s is one drawing of the stand-up with only camera movement.
- The grabbed ankle is Logan's right one, held with 陆野's upper arm.
- All motion is camera, cuts, shake and effects on still drawings. The stand-up is four poses, not continuous movement.

## The shout, 54.5 s

Three mouths, timed to the recording: open on 我, closed teeth in the pause, then half open, wide, half open and wide through 硬了. The grin comes back when the voice ends at 55.8 s; the caption stays until 56.5 s.

## Sound

- Encoded file: -16.1 LUFS, peak -3.0 dBFS. Loudest tenth of a second: voices -9.1 dB, effects -13.3 dB. No music under any line. No hit on a word.
- 31.1 to 39.9 s is digital silence. The two loudest single breaths are 12.5 dB under the voices, all others 18 dB or more.
- Background check passed: `scene 1 0:00.0 voices -13 gaps -44 floor -58`, no flags. It first flagged 24.9 to 29.4 s and 42.2 to 47.5 s. To pass, the heartbeat before the kick, the footsteps of the stand-up and the tail of the bell are quieter, so the stand-up has less weight in sound than the knee and the fall.

Nobody has listened to this. Transcription gives every line back exactly, except 守仁 heard as 守人 (same sounds). It was run on the voices before the last change to the effects; the voices themselves did not change. Listen to:

- 05 at 11.6 s, three short shouts in a row.
- 08 at 23.6 s, a single 站 (fourth tone).
- 10 at 29.5 s, 守仁 shouted.
- 17 at 54.5 s, 硬 (fourth tone).
- `audio/bili/`, row 17: 鹰 is heard with a level tone, but as 阴 (yīn), so the final -ng is not confirmed. Row 19 is exact.

## Milder Bilibili version

`BILI = True` at the top of `scripts/render.py` (or `--bili`) turns the blood off and changes the wall comment to 鹰哥. Rows 17 and 19 change voice and caption (`subs.py OUT.json --bili`, voices in `audio/bili/`). Stills in `qc/bili/`.

## Pictures and cost

41 paid image calls, US$3.00 of the US$3.21 cap. The last five are the new frozen kick (four) and a half-open mouth for the shout at 54.5 s (one).
