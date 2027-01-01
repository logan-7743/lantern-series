# Episode 8, scene 1 (火了): review

Length 44.9 s, 21 shots, 1920x1080, 24 fps. Script length was about 46 s.

| Start | Shot | Script row |
|---|---|---|
| 0.00 | 丝雨 upside down, 你火了！！ | 1 |
| 1.29 | Logan in a panic slaps his own chest, 火？！哪儿？！ | 2 |
| 3.11 | He sees the bucket (added) | 2 to 3 |
| 3.61 | Bucket over his own head | 3 |
| 4.53 | Both dripping, 白师父 still in horse stance | 3 to 4 |
| 6.28 | 白师父 opens one eye, ……下雨了？ | 4 |
| 8.51 | Phone, 火 / 火 card | 5 |
| 12.39, 13.69, 14.93 | The clip, three predicted kicks | 6 |
| 16.33 | Comments | 7 |
| 19.80 | ……硬哥是谁？ | 8 |
| 22.11 | Dripping glasses | 9 |
| 24.43 | Rice | 9 |
| 26.11 | Breakfast, 师父，门呢？ | 10 |
| 29.04, 30.84 | 你在上面吃饭, then the door from above | 11 |
| 32.94 | 白师父 beside the poster | 12 |
| 37.07 | Marker and walking phone | 13 |
| 40.92, 42.27 | Her smile, title | 13 |

## Departures from the script
- Half a second added at 3.11 where he sees the bucket; without it the water comes from nowhere.
- The clip fills the frame as a player with a view counter that runs up to 4100万, not a phone held in shot.
- Row 12 holds 白师父 and the whole poster, then the camera rises a little for 没人来收.
- Row 13 is one view from above: the marker numbers and scene 4's drawn phone with 7:04 and 37 未接来电 on its glass.

## Weak spots
- 白师父's 下雨了？ falls in pitch and may sound like a statement.
- In the breakfast wide Logan looks away over the roof, not at the empty doorway, and his mouth does not move on 师父，门呢？
- Bowls do not match from shot to shot: four in the wide, three from above; 白师父's bowl is full at 29.0 and empty at 32.9. The rice bowl with the glasses is not on the door.
- He carries the bucket in his right hand, though his good hand is the left. A second bucket stands under the tank in later shots.
- On 八六年，拍电影，租了三天 the top of his bun is out of frame, so that the year on the poster stays readable just above the caption.
- In the panic drawing the inner ends of his eyebrows still dip, so there is a trace of a frown over the wide eyes.
- The glasses drawing hid the gold barrel under her fingers; a small one was added in code where the arm comes out of her grip.

## Drawings
19 calls, US$1.648 (cap 1.90): 16 drawings (one no longer used: the first, calm row 2), 3 mouth sheets.
Code repairs: clouds removed from the first sky; gold barrel moved to the wearer's right in the rice shot and added in the glasses shot; brass knob added to the door-table in the wide.

## Voices
Transcription matched the script on every line except two homophones: 眼镜录 heard as 眼睛露, and the Bilibili 鹰哥 heard as 英哥. Pitch: 硬 falls (4th tone), 鹰 is level (1st tone).

## Bilibili
`qc/bili/row07_comments.jpg`, `qc/bili/row08_caption.jpg`, `audio/bili/08.mp3`, `08.wav`, `lines2.json` (timings for the wav). `BILI=1` switches the comment, the caption and the voice text.

## Checks on the final file
- Decode errors: 0 in both videos. No freeze of 1 s or longer. h264 1920x1080 24 fps, aac 48 kHz stereo.
- `check_scene.sh`: `scene 1 0:00.0  voices -13  gaps -31  floor -45`, no flag, exit 0. An earlier render was flagged for the phone buzzing at 36.9 to 40.0; the buzz was turned down.
- City bed 36.9 dB under the voices; loudest effect 2.5 dB under voice level; music at least 16.3 dB under every line; -16.1 LUFS, peak -3.0 dBFS.
- Card, player bar, comments, door text, phone and title were compared with all 13 captions by time and position: no overlap. 没人来收 used to run 0.25 s into the door shot; the shot now starts later.

## Changes after the first review
- Row 2 redrawn as panic: two poses that swap on each slap (1.95, 2.68, 2.87), each with a jolt of the whole frame and a slap sound. The first falls in the gap between the two words, the others after the line; they measure 4 to 8 dB under his words. The shot is 0.4 s longer for it.
- Row 12 reframed: 一九八六年 is readable throughout and no caption touches it.
- Row 13: scene 4's drawn phone with its metal edge, a shadow to the lower right like the bowls' shadows, and warm light on the glass.
- Left over: for about 0.15 s at 2.7 one small impact mark touches the speaker name over the caption. It is already removed in `scripts/shots.py`; the next run of `render_all.sh` applies it (the render hold was on).
