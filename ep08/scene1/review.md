# Episode 8, scene 1 (火了): review

Length 44.5 s, 21 shots, 1920x1080, 24 fps. Script length was about 46 s.

| Start | Shot | Script row |
|---|---|---|
| 0.00 | 丝雨 upside down, 你火了！！ | 1 |
| 1.29 | Logan pats his chest, 火？！哪儿？！ | 2 |
| 2.71 | He sees the bucket (added) | 2 to 3 |
| 3.21 | Bucket over his own head | 3 |
| 4.13 | Both dripping, 白师父 still in horse stance | 3 to 4 |
| 5.88 | 白师父 opens one eye, ……下雨了？ | 4 |
| 8.11 | Phone, 火 / 火 card | 5 |
| 11.99, 13.29, 14.53 | The clip, three predicted kicks | 6 |
| 15.93 | Comments | 7 |
| 19.40 | ……硬哥是谁？ | 8 |
| 21.71 | Dripping glasses | 9 |
| 24.03 | Rice | 9 |
| 25.71 | Breakfast, 师父，门呢？ | 10 |
| 28.64, 30.44 | 你在上面吃饭, then the door from above | 11 |
| 32.54 | Poster, then 白师父 | 12 |
| 36.67 | Marker and walking phone | 13 |
| 40.52, 41.87 | Her smile, title | 13 |

## Departures from the script
- Half a second added at 2.71 where he sees the bucket; without it the water comes from nowhere.
- The clip fills the frame as a player with a view counter that runs up to 4100万, not a phone held in shot.
- Row 12 starts close on the poster and pulls out to 白师父.
- Row 13 is one view from above: the marker numbers and a phone drawn in code (7:04, 37 未接来电).

## Weak spots
- 白师父's 下雨了？ falls in pitch and may sound like a statement.
- In the breakfast wide Logan looks away over the roof, not at the empty doorway, and his mouth does not move on 师父，门呢？
- Bowls do not match from shot to shot: four in the wide, three from above; 白师父's bowl is full at 28.6 and empty at 32.5. The rice bowl with the glasses is not on the door.
- He carries the bucket in his right hand, though his good hand is the left. A second bucket stands under the tank in later shots.
- On 八六年，拍电影，租了三天 (32.8 to 35.5) the caption sits over the small date 一九八六年 printed at the foot of the poster. The poster title is clear.
- The missed-calls phone is plainly a flat cutout beside the painted door.
- The glasses drawing hid the gold barrel under her fingers; a small one was added in code where the arm comes out of her grip.

## Drawings
17 calls, US$1.488 (cap 1.90): 14 drawings, 3 mouth sheets.
Code repairs: clouds removed from the first sky; gold barrel moved to the wearer's right in the rice shot and added in the glasses shot; brass knob added to the door-table in the wide.

## Voices
Transcription matched the script on every line except two homophones: 眼镜录 heard as 眼睛露, and the Bilibili 鹰哥 heard as 英哥. Pitch: 硬 falls (4th tone), 鹰 is level (1st tone).

## Bilibili
`qc/bili/row07_comments.jpg`, `qc/bili/row08_caption.jpg`, `audio/bili/08.mp3`, `08.wav`, `lines2.json` (timings for the wav). `BILI=1` switches the comment, the caption and the voice text.

## Checks on the final file
- Decode errors: 0 in both videos. No freeze of 1 s or longer. h264 1920x1080 24 fps, aac 48 kHz stereo.
- `check_scene.sh`: `scene 1 0:00.0  voices -13  gaps -31  floor -46`, no flag, exit 0. An earlier render was flagged for the phone buzzing at 36.9 to 40.0; the buzz was turned down.
- City bed 37 dB under the voices; loudest effect 2.2 dB under voice level; music at least 16.3 dB under every line; -16.0 LUFS, peak -2.6 dBFS.
- Card, player bar, comments, door text, phone and title were compared with all 13 captions by time and position: no overlap. 没人来收 used to run 0.25 s into the door shot; the shot now starts later.
