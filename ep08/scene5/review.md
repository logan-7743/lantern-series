# Episode 8, scene 5 (上来): review

`scene5.mp4` (captions) and `scene5.clean.mp4` (no captions). 66.1 s, 32 shots, 28 pictures from 24 drawings, hard cut at both ends.

## Shots

| Start (s) | Row | Shot | Line |
|---|---|---|---|
| 0.0 | 5.1 | the yellow notice is taped to the street door | none (printed) |
| 3.0 / 5.2 / 6.2 | 5.2 | the queue and the sheet; 刘丝雨 waves; nine floors of people, 小孩 on his father's shoulders | 家人们！灯先说，你再打！ |
| 9.1 / 11.3 | 5.3 | the rider; the sheet predicts | 快点。我只有两分钟。 |
| 13.1 / 14.2 / 15.6 | 5.4 | nobody there; he reads his phone; the queue: OHHH | none |
| 17.0 / 19.1 | 5.5 | 大妈 rolls up her sleeve; the sheet | 我早就想打他了。 |
| 20.4 / 21.4 | 5.6 | Logan shouts, ducks, gold spark | 低头！ |
| 23.7 / 24.6 | 5.7 | ？？？; the second hand | none |
| 25.6 / 26.9 | 5.8 | two fingers; Logan counts one | 两下。年轻人，只会算一下。 |
| 29.4 | 5.9 | four comments, 300万 to 410万 | none (printed) |
| 33.3 / 36.1 / 37.4 / 38.8 | 5.10 | 雷总 at the doorway; fists; the sheet; his back | 九楼……没电梯？！我自己来！ |
| 41.9 / 44.0 | 5.11 | flat on the floor with the envelope; 钱够 0 to 100 | 灯，是真的。我付钱。今天。 |
| 47.6 / 49.2 | 5.12 | arms wide; she hugs the envelope | 一百天！！ |
| 51.5 / 53.3 | 5.13 | contract signed on his back; the address | 公司地址……天台。 |
| 56.0 / 58.2 / 60.1 / 62.5 | 5.14 | silence; 088; 石脸; the red sheet | none |

## Departures from the script

- 66.1 s against the 53 s estimate: the printed predictions, cards and comments need reading time.
- A plain English line stands under the notice, the sheet and the comments when nobody speaks.
- Added pictures: the stairwell, Logan counting one finger, 刘丝雨 at the tripod, the two of them staring at the envelope, and a wide of 石脸 between his hand and the red sheet.
- Before the first prediction the sheet shows the counter and a lantern mark.
- The counter 直播中 is left out of the shots where a head or hand fills that corner.
- On the red sheet the English comes on line by line with the Chinese; the full text then stays 2.5 s (the scene is 0.5 s longer for it). The strip is part of the picture, so the clean version has it too.
- The dummies are framed out: the sheet drawing shows all three whole, and the left one has had an arm off since scene 3.
- The contract is ui8's own print with its blocks moved closer (in `scripts/shots.py`), because the drawn sheet is nearly square; its grey filler lines are left out so that the caption has room.

## Painted in by code

- The gold barrel on Logan's right temple in four drawings; 刘丝雨's red band in the wide queue shot.
- The door leaf behind 石脸 is painted out; the empty hinges stay.
- Graded by code: the quiet queue to deep dusk (the bulb over the door keeps its light), the red sheet's surroundings to the blue night of 088 and 石脸.
- 雷总's moustache: the model's open mouths wiped it out, so only the mouth itself is used.

## Weak spots

- The light drops quickly: 53.3 s is still orange sunset, 56.0 s deep violet dusk, 58.2 s night.
- 088 is already lying on the door when the shot starts; the hand does not move.
- Logan's face at 20.4 s is tense rather than startled, and 雷总 looks angry rather than exhausted.
- The right wall of the stairwell is the drawing's own mirror image in shadow, to make room for the card.
- The slap's star strokes cross his closed eye for a third of a second.
- All pictures are held drawings with camera moves; only mouths change.
- All sounds are synthesized.

## Sound

- `check_scene.sh`: voices -11, gaps -27, floor -39 dB (floor 28 dB under the voices), exit 0. Loudness -15.9 LUFS, peak -1.7 dBFS.
- Music is at least 18.2 dB under every line. No wind or hiss bed.
- Decode of both files: 0 errors. freezedetect: none.
- `scripts/overlap_check.py`: 557 captioned frames, no card, counter, comment or English strip touches a caption; smallest gap 20 px.
- Lines were checked by transcription and pitch only, not by ear. Listen to 低头 (20.9 s: must not sound like 地图), 灯先说 (6.3 s) and 灯，是真的 (42.3 s): the transcriber wrote homophones for 灯先, 再 and 灯.

## Cost

27 image calls, US$1.98 of the US$2.65 cap. One drawing was redone (the contract insert: his body bent the wrong way).

## Bilibili

`BILI = False` at the top of `scripts/render.py`. Only 5.1 changes (来打鹰哥); still in `qc/bili/5.1_poster_bili.jpg`.
