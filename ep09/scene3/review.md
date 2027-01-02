# Episode 9, scene 3 (替身): review

`scene3.mp4` (captions), `scene3.clean.mp4`, `scene3.subs.json`. 56.9 s, 1920x1080, 24 fps, AAC 48 kHz. 24 shots plus one punch-in.

## Shots
| Row | Shots | Start |
|---|---|---|
| 1 | the glove wall; 刘丝雨 asks | 0.0, 1.5 |
| 2 | 铁兰 with a broom; twelve messages, card 感冒 | 2.9, 4.7 |
| 3 | the note in the tofu box (no voice) | 8.2 |
| 4 | 陆野, full bowl, spoon up, card 左撇子 | 11.8 |
| 5, 6 | 铁兰 flat; 陆野 holds out an empty bowl | 15.2, 17.1 |
| 7 | 铁兰 with the poster, card 对手; the poster alone | 19.7, 22.2 |
| 8, 9 | his scream at the paper; his view with the HUD (98 / 9); "fourteen", hand at chest height | 24.1, 25.3, 28.3 |
| 10 | 铁兰 looks up at him; he takes it as an honour | 30.5, 33.2 |
| 11, 12 | 刘丝雨; 铁兰; the belt on the press (scene 1's drawing), card 合同 / 腰带 | 35.6, 37.8, 39.7 |
| 13 | 白师父 frames him; walks round him; frames him again, card 替身 | 42.5, 44.1, 45.5 |
| 14 | "I'm a WOMAN?" | 48.4 |
| 15 | poster beside his head; punch-in on the two heads of hair; the poster on the yard wall | 51.1, 53.2, 55.2 |

## Spending
19 image calls (16 drawings, 3 mouth sheets), US$1.39 of 1.85. No drawing was redone.

## Departures from the script
- 56.9 s, not about 62: the lines are short and nothing was padded.
- Added: the poster alone for 1.9 s with its own caption, and a last shot of the poster on the yard wall, which puts it there for later scenes.
- 铁兰 holds a broom in row 2. The note and the poster have captions but no voice.
- 07 was recorded as 我的对手，她会 and 她 was cut out, because 会 alone was transcribed as 贵.

## Corrected in code
- Gold on the wrong temple arm (lg_nose, tl_up, lg_fourteen, lg_solemn, bai_hair) painted frame grey.
- The bean redrawn where it looked like sweat (lg_fourteen, lg_woman, bai_round). Originals in `gen/raw/`.

## Checks
- Decode errors: 0 in both files. freezedetect (-60 dB, 0.5 s): nothing.
- Background check: voices -14, gaps -37, floor -50; exit 0.
- Loudest 0.1 s: voices -9.9 dBFS (4.75 s), effects -23.6 dBFS (22.22 s). Mix -15.8 LUFS, peak -3.4 dBFS. Music at least 19.4 dB under every line.
- card_overlap.py: 0 overlaps. Shortest card 2.60 s.
- Voices checked by transcription and pitch only, not by ear. All match except 10, where 摔 is transcribed as 帅 (the pitch is high and level, as it should be).
- Pictures: seven contact sheets of 108 frames from the final file (`qc/fin_*.jpg`); one frame per shot at 1280x720; notes, circling and hair shots at 1920x1080.

## Weak spots
- The gloves behind people are not always twelve: two or three pairs behind 刘丝雨, eight or nine behind Logan. Only the first shot and the last can be counted, and the last is cropped.
- 白师父's framing drawing has no gloves on the left wall; the camera is cropped in to hide most of that wall.
- The gold barrel is hard to see or absent on his right temple in several drawings.
- His eyes are grey in some drawings and blue in others.
- People are held drawings with a slow camera and two mouth shapes.
- Captions in rows 7 and 15 cross the edge of the poster. Readable, but busy.

## Lines to listen to
07 (the cut before 会), 10 (摔), 13 (替身), 14 (the question on 的), 15, and the English 08 and 09.
