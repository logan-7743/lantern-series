# Ep06 scene 3 (低头): review notes

`scene3.mp4` (captions) · `scene3.clean.mp4` (no captions) · `scene3.subs.json` · 67.0 s, 1920x1080, 24 fps, 39 shots, script rows 1 to 25. 35 drawing calls (two of them replacements in v2) and one mouth sheet, 160 BPM, every shot starts on a beat.

## v2: row 25 matched to scene 4
The previous files are `scene3.v1.mp4` and `scene3.v1.clean.mp4`; the previous drawings are in `gen/v1/`. Sound, timing and captions are unchanged.
- station (63.0): both gondolas recoloured from red to white in code (`scripts/fix_station.py`); 老六 stays on the roof.
- dive (65.3): was red with snowy peaks too, so it was also redrawn: white cabin, clear glass, green misty forest. Same pose and camera.
- shut (66.4): redrawn from the new dive with `set_gondola.png` and scene 4's `mpov.png`. Doors closed; Logan's soles, jeans and jacket show on the cabin floor. The view is lower and wider so that he is in frame.

## Shots
| Row | Start | Shot (drawing) |
|---|---|---|
| 1 | 0.0 | wide1, one push from the whole line onto Logan and 老六 |
| 2 | 3.0 | his POV: blur, bouncing blob, gold glint (code over set_steps) |
| 3 | 4.9 | mpov: the monkey's view, HUD, ghost net |
| 4 | 7.9 | net_miss; 9.0 net_logan |
| 5 | 10.5 | sorry, jump cut in on 不是 |
| 6 | 12.8 | his POV (blur of sorry); 13.5 give; 15.0 left |
| 7 | 16.1 | flight_bun |
| 8 | 18.0 | beam_low |
| 9 | 19.1 | turn |
| 10 | 21.0 | bonk (white frame); 21.4 logan_on_back + card; 24.4 bai_back |
| 11 | 25.9 | tielan |
| 12 | 27.8 | sway; 29.3 his POV (blur of 胖哥 from shou_beam) |
| 13 | 30.0 | sprawl (the owner's choice, face edit only) |
| 14 | 32.6 | oh, closer on "glasses" |
| 15 | 35.3 | pat |
| 16 | 37.1 | finger, 瘦哥 writing, finger; 40.1 cob; 41.3 roof |
| 17 | 42.8 | run17; 43.5 duck + ear card + counter (ticks at 44.6) |
| 18 | 46.5 | impact; 46.9 shou_beam |
| 19 | 48.8 | luye_show, closer on 我 |
| 20 | 51.4 | his POV: blur, one clean ring |
| 21 | 52.5 | leap; 53.6 landed |
| 22 | 54.8 | luye_face |
| 23 | 56.3 | arrive; 57.0 down + bill |
| 24 | 60.0 | scream, two cuts in, one per phrase |
| 25 | 63.0 | station; 65.3 dive; 66.4 shut: music dead at 66.375, one beat into a bar |

## Departures from the script
1. 67.0 s against about 84 s: the short rows are cut to one to three seconds on the beat.
2. Row 9: Logan turns toward HIS RIGHT shoulder, not his left. On the set the ledge and the voice are on his right; this also shows the slap mark.
3. Row 13: his near (left) hand is on the ground and the other forearm is folded across 胖哥's back. That is how the chosen drawing is; only 1,812 px of the face were changed.
4. Row 10 has a side-on drawing of the hit (bonk), lifted to white, and row 25 has an extra one (shut, doors closed, Logan on the floor inside).
5. Row 16: 瘦哥 gets his own one-second cut while 胖哥 gives his weight.
6. Row 12: 胖哥 in the blurred view is a crop of the row 18 drawing, so he is running, not diving at the knees.
7. The 直播 mark is on two shots only (15.0 and 35.3), the ones that could be her picture. Not scripted.
8. Row 25: 老六 is already sitting on the gondola, not landing. The doors are shown open, then shut.

## Weak spots
- shut: the cabin faces us squarely, while in dive it stands side-on. The two spies, whose boots are beside him when scene 4 opens, are not in the cabin; the benches are visibly empty for 14 frames.
- The old gate stands in the background of several places that should be further up or down (rows 5, 6, 16, 19, 21 to 24).
- Row 24 has no lip movement (mouth drawn open; two cuts in instead). Row 25 has none either; he is tiny.
- Row 18: 瘦哥's forehead is a little below the beam and beside it, not across it. The impact frame reuses the row 18 drawing.
- Row 10: the impact drawing has three visible finger marks, the others four. The marks differ slightly in shape from drawing to drawing.
- Row 17 duck: his face points down, so the slap mark cannot be seen.
- Row 11: 铁兰 has her back to us, so 让一下 has no visible speaker's mouth. One macaque's tail is too long.
- Row 1: 老六's scar and bald patch do not show. The net in row 16 was recoloured in code from brown.
- Row 14: the caption is Chinese while the voice is English, as scripted.

## Checks
- Both files decode end to end with 0 errors, 1,607 frames. freezedetect finds no hold of 0.4 s or more, at -45 dB and at -35 dB.
- Mix -16.5 LUFS, true peak -2.0 dBFS. Music at least 13 dB under every line. It enters on bar 9 at scene 2's level (0.2946 against 0.2943) with scene 2's ring-out under it.
- Speech-to-text on the finished mix returned every Chinese line. 低头 in row 8 is recognised in context, but not when cut out alone from the mix. The English line was read as "Didn't need the glasses for that", without "Huh".
- Pitch, on the voice files alone: 低 96 to 108 Hz, close to level; 地 falls 177 to 134 and 157 to 106 Hz; 灯 level, about 155 Hz.
- No English word was sent to the voice in capitals.
- Nobody has listened to it.

## For scene 7
`gen/logan_on_back.png`: Logan on his back at the foot of the twelve steps, lump and slap mark in place.

36 image calls, US$2.90 of 3.20 (`gen/spend.log`).
