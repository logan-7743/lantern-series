# Episode 8, scene 3 (三招): review

`scene3.mp4` (captions) and `scene3.clean.mp4` (no captions). 74.79 s, 30 shots, 1920x1080, 24 fps.

## Shots

| Start (s) | Shot | Line |
|---|---|---|
| 0.0 | the red towel, glasses off | 红，是别人给的。站，是自己的。 |
| 4.1 / 5.7 | along the three dummies to 白师父 | 三个木人。一个是真的，两个是道具。哪个是真的？ |
| 9.4 / 10.6 | flick; the LEFT dummy's upper arm falls off | none |
| 12.6 / 13.6 | kick; Logan on the ground | Middle one's real. |
| 16.7 / 18.7 | glasses on; lantern view | HUD: 钱够 0天, 签证 40天 |
| 22.1 / 24.4 / 25.7 | first technique; feint; belly tap | 第一招：打草惊蛇。 |
| 28.4 / 30.8 / 35.1 | second technique; the pig; the tree | 第二招：守株待兔。/ 守猪？我会！我叔叔有农场！/ 是树。没有猪。 |
| 39.2 / 41.3 / 43.2 | waiting: noon, four o'clock, sunset | 你等。他来。你打。 |
| 44.8 / 46.8 / 48.3 | sheet swung; slip; LEFT fist stops at the nose | 让开！收衣服！ |
| 49.8 / 51.5 | 白师父 amazed; the rabbit | 嗯。兔子。 |
| 54.1 / 56.6 / 58.6 - 63.7 | night noodles; the third technique | 第三招呢？/ 假戏真做。你太年轻。要先摔四十年。/ 我打了四十年。……没真的打过一次。 |
| 68.1 / 71.5 | Logan; 白师父 stops chewing | 可是，你真的摔了。 |

## Departures from the script

- 74.8 s against about 72 s.
- Row 2 is one unbroken move along the dummies to 白师父.
- Row 10's line plays over the three waiting pictures, not on 白师父. Crows added: one, three, then one on Logan's head.
- The 假戏真做 card comes up on the two-shot about 1 s after he says it, so it does not cover the poster. The second half of row 15 is on that two-shot too.
- Row 14: only the one bulb is lit; the string lights are off. They sit on the front parapet so the poster is behind 白师父.
- The LEFT dummy loses its UPPER arm. The lower one stays. Later scenes must match.
- Added captions: the HUD text, the arm falling, and the miss （呼——）.
- The 守株待兔 card is set slightly smaller.
- The caption 第一招：打草惊蛇。 ends at 25.63 s, on the cut, because its card comes up in the lower right at 25.77 s. `scripts/card_overlap.py` checks every card and the lantern view against the captions: no overlap.

## Weak spots

- Slip and fist close-up were drawn right-handed and mirrored in code. The thumb in the close-up points a little down.
- Most drawings showed the LEFT dummy whole. The arm was removed and the loose arm laid down in code: a plain painted stick, whose place varies a little between shots, with a faint smudge on the night skyline.
- In the flick close-up the dummy's arms point the other way, and the socket is square. Elsewhere it is a round pale dot.
- The third dummy is missing or cropped in some backgrounds.
- 白师父's irises in the last shot were moved in code; the drawing looked at the door.
- The poster in the sunset "amazed" shot is printed on bare wall in code. His fist there is held up, not stretched out.
- The gold barrel on the glasses is tiny or not visible in the feint, pig and wide night shots.
- The rice grain on the lens is drawn in code.
- Two night drawings are used twice. Four shots hold for 4.0 to 4.4 s, with the camera moving.
- Kick, cloth and crow sounds are synthesized.

## Sound

- Background check passes: voices -16, gaps -40, floor -50. Bed 36.8 dB under the voices; no wind, hiss or breaths.
- Music at least 17.5 dB under every line. Loudest effects: kick 3.9 dB and slip 4.1 dB under the loud parts of the voices.
- -16.3 LUFS, peak -2.9 dBFS in the encoded file. Both files decode with 0 errors; no freezes over 1.5 s.
- Transcribed from the finished file: all 14 lines right except same-sound characters (战 for 站, 牧人 for 木人, 守株 for 守猪, which is the joke).

Nobody has listened to this. Listen to:

- 收衣服, 44.9 to 46.7 s: transcription heard 烧衣服 until the cloth sound was moved and the take changed.
- 摔 at the end of the last line, about 70 s: pitch is high and level.
- 守猪 at 31 s against 守株 at 29 s: both 猪 and 株 are high and level.
- The long gaps in 你等。他来。你打。, 39.7 to 44.1 s.
- "Middle one's real.", 14.7 s.
- The kick, 12.6 s.

## Milder Bilibili version

Nothing changes in this scene.

## Pictures and cost

29 image calls, US$2.44 of US$2.65 (`gen/spend.log`). Two kick drawings rejected (`gen/rejected/`).
