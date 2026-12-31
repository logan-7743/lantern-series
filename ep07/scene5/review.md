# Episode 7, scene 5 (地图): review

Script rows 1 to 21. Clock 1:31 to 0:21. Length 58.54 s (1405 frames).

## Checks on the final encoded file
- 1920x1080, 24 fps, 48 kHz stereo AAC; full decode of scene5.mp4 and scene5.clean.mp4: 0 errors.
- Background: `scene 1 0:00.0  voices -13  gaps -25  floor -42`, no flag, exit 0.
- Loudness -16.1 LUFS, range 9.7, true peak -3.1 dBFS. Music at least 14.5 dB under every line, breath 18.7 dB under.
- freezedetect (n=0.0015, d=0.5, on the clean video with the timer and REC dot cropped out): no still stretch over 0.5 s.
- Frames: 165 pulled from the final file, start/middle/end of all 43 shots plus mouths and cards, read on contact sheets; 12 fight frames read larger.
- Speech to text: all 15 lines read back as written. Pitch: tones of the shouted words and of 打断 go the right way.
- Images: 42 calls, US$3.19 of 3.71.


## Departures from the script
- Length 58.5 s, not 75 s. The rows are one or two shouted words each; holding them longer would have made still pictures.
- Row 9: the code card (地图 / 面 / 胸毛) sits on the body lock of row 10, not on Logan's thinking face, because it needs 3.7 s to be read and that face lasts 0.75 s.
- Row 12 is split: 陆野's face through Logan's eyes, then a two-shot of 陆野 warning him under his breath for 打断.
- Rows 13 and 14: close shot over 陆野's shoulder, because body lock C hides Logan's mouth.
- Row 10 has an added insert of the grip (palm to palm at the small of the back).
- Row 19 opens with a shot from behind 陆野, between his legs, as Logan shoots. It is there to carry the switch of sides: single leg D has Logan on the viewer's right.
- Row 17: 抱腿 blinks in the HUD, brackets on 陆野's RIGHT leg. The drawing came with the left leg forward; his figure was mirrored in code, Logan untouched.
- Row 6: the overhead left in the gold prediction was also mirrored in code.
- Row 7 adds a third picture (teeth bared, right elbow on the rib), as the text describes it.

## Fight positions
- Row 4: squat under a left round kick, both gloves at the temples, clear air over the hair.
- Row 7: LEFT overhand on Logan's RIGHT forearm, then Logan's LEFT straight on the nose.
- Row 10: body lock C, unchanged. Row 19: single leg D, unchanged.
- Row 21: Logan's right foot hooked behind the standing heel (confirmed by the owner), then the fall, then flat on his back, head to the right, as scene 6 starts.

## Weak spots
- Nobody has listened to the sound.
- The shouted words (地图, 面面, 胸毛, 退退, 说人话, 不可以, 他要退) use one open-mouth drawing each; the mouth does not close between syllables.
- Hook insert: the standing foot can be read as a right foot from its toes.
- Duck close-up: he looks at us, not up at the foot, and the foot fills the top of the frame.
- The grip insert is lighter in tone than the shots round it.
- 陆野's red cheek from the straight left is only in 说人话.
- The gold prediction figures do not line up exactly with 陆野's real body; they stand half beside him.
- Row 4: Logan's feet leave the bottom of the frame at the end of the wide shot.
- Row 19: the top of 陆野's hair is cut by the frame edge in the wide shot.
- Whispered lines 12 and 15 have a synthetic breath under the voice.

## Bilibili
Switch: `render.py --bili`, `subs.py --bili`. It removes the blood. Stills in `qc/bili/`. Row 14 has its own voice (`audio/bili/14.wav`) and caption 哦，不; the card is the same in both.

## Fix after the coordinator's review (row 12 two-shot, 34.7 to 36.5 s)
It read as a kiss on the ear. New drawing (`gen/whisper3.png`): dark gap between ear and lips, eyes open and glancing past the camera, and three mouth states (open, half, closed) that change every two frames while he speaks; half open before and after. Timing unchanged, audio stream identical (same MD5). Checks above were run again on the new files with the same results.
- The gap is a little wider than two fingers.
- The mouth follows a fixed rhythm of about one syllable per cycle, not the exact sounds.
