# Episode 8, scene 7 (假戏真做): review

Rows 1 to 3 use the drawings the owner chose on January 1, 2027: `ep08/cand/fall_B`, `fall_C`, `fall_D`. No image call was spent on them.

Length 61.29 s, 29 shots, 1920x1080, 24 fps.

## How rows 1 to 3 are cut
- He flies to the viewer's right in B and to the left in C. C is not mirrored. The last three frames of B whip to the right, then come one black-and-white frame and one white frame, and C opens close on 石脸's back and pulls back fast: the camera is now behind him.
- The gap between glove and jaw in B is clear of effects from 0.30 to 0.63 s.
- The two dummies in C are painted out in code. The floor patch was redone; the first one left a visible vertical edge.

## Glasses
Scene 6 has 丝雨 catch them with her RIGHT hand. Right hand in the kneeling shot and the wide scream shot, moved to the left while the right swings the pillowcase, back under the right hand when she sits. In the last shot she pulls with both hands and no glasses are seen.

## Departures from the script
- 雷总 has two shots of his own (straightens up, back goes again) and is not in the wide scream shot. 陆野 is not in that shot either.
- The stream going off is shown only on the phone: the picture goes black with a small click. No words.
- Row 7: the second sentence is heard over 石脸's face, which is already horrified. His face changes once only, in 7.6.
- Rows 4 to 9: no music, no background bed. What is heard is only the voices, the sheet, the hand, bare feet running away and the click.
- 大妈's shout is one drawing with the mouth held open.

## Weak spots
- The silence in rows 4 to 9 is digital zero, the longest stretch 5.46 s (11.99 to 17.45). All nine stretches are inside rows 4 to 9, where the script asks for silence, so no room tone was added. On a phone it can be mistaken for a sound fault.
- Wide scream shot: the glasses are small and hard to read; the pillowcase looks stuffed. The pillowcase colour, the cap colour and a wrong moustache on 白师父 were corrected in code (`scripts/fix_scream.py`). 瘦哥's cap has an unclear shape.
- Last shot: the drawing had Logan pulling with his right arm; it is mirrored in code, so he is now on the left of the picture and 丝雨 on the right, the other way round from the wide scream shot. A potted plant that is not on the set shows at the edge.
- 白师父's thumb and finger show a gap of more than one centimetre.
- B: 石脸's arm is nearly straight and the glove is behind the jaw. 白师父 has a faint moustache there.
- Phone insert: a blurred onlooker with silver hair stands behind the phone.
- The poster in the doorway shot is smaller than on the set drawing.
- The screams in row 11 are synthesised.
- Motion is camera, cuts and effects on still drawings.

## Image calls
26 paid calls, US$1.886 of US$2.50; US$0.614 left. 23 planned drawings, 2 redraws (`scream2` is used, `si_knee2` is not) and 1 mouth sheet. One request timed out and was sent again; if the service charged for the timed-out one, it is not in this sum.

## Checks on the final files (January 1, 2027)
- 61.29 s, 1471 frames, 1920x1080, 24 fps, h264 and aac 48 kHz stereo. Decode errors: 0 in both files. freezedetect (-60 dB, 0.5 s): none.
- check_scene.sh: voices -14, gaps -62, floor -69, no flags (pass).
- Loudness -16.0 LUFS, true peak -3.3 dBFS. No music under any line.
- card_overlap.py: 0 overlaps (the card for 7.17 was moved up; it touched the caption before).
- silence.py: every stretch of digital zero is inside rows 4 to 9.
- 119 frames from the encoded file in `qc/fin_*.jpg`, three or more for each shot. The first render had the caption on top of the comment wall (7.15); the wall now fades out above it.
- Lines: Azure transcription returned the right words for all 10 lines and the Bilibili line. Line 13 came back empty once and right on the repeat. Pitch tracking is unreliable on 白师父's voice. Nobody has listened.
- No home-folder paths in scripts or job files.
