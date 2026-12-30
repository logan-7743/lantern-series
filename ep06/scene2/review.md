# Ep06 scene 2 (抢): review notes

`scene2.mp4` (captions) · `scene2.clean.mp4` (no captions) · `scene2.subs.json` · **94.25 s** (version 2), 1920x1080, 24 fps, 41 shots, script rows 1 to 23. The first cut (96.9 s) is kept as `scene2.v1.mp4` / `scene2.v1.clean.mp4`.

## Version 2 (owner's notes)
- Row 8: the voice spelled S-H-I-T because the text was sent in capitals. New take of "You little shit!", stressed with rate, pitch and volume. The caption keeps its capitals. The spelled take is `audio/alt/08.v1_spelled.mp3`.
- Rows 8 to 10 re-cut: glare to tumble took 7.5 s (26.5 to 34.0) and now takes 4.8 s (26.5 to 31.3). One new drawing (`reach`, the hairy hand coming in) and a hand-free plate of it, so the hand moves as one rigid cutout (`scripts/prep_reach.py`). Riser from 29.2 s, cut dead by the impact at 30.6 s; two white frames, a whole-frame jolt.
- Real camera moves in every shot that was nearly still: rows 4, 6 (slap), 7, 10 (blur), 11, 12, 14 (floor), 17 (starts on the cliff and comes down the pole to him), 18, 19, 20, 21.
- `scripts/motion.py FILE.mp4` measures picture movement per shot.

## Shots
| Row | Start | Shot (drawing) |
|---|---|---|
| 1 | 0.0 | wide |
| 2 | 3.5 | warden + card; 6.5 backpack |
| 3 | 8.5 | siyu; 11.5 smile |
| 4 | 13.2 | his POV (lao_pov), HUD |
| 5 | 17.0 | offer2 |
| 6 | 20.7 | **beat 1**: taken; 21.8 slap; 22.8 the print on his cheek (crop of hand2) |
| 7 | 23.4 | siyu + card |
| 8 | 26.5 | **beat 2**: glare; 27.9 his POV (lao_glare), red HUD, cut closer at 28.5 |
| 9 | 29.3 | **beat 3**: hand1 (human hand, 0.84 s); 30.1 reach (the monkey's hand comes in, 0.46 s); 30.6 hand2 (the grab, 0.75 s) |
| 10 | 31.3 | the glasses' view, tumbling; 33.5 **beat 4**: bare blur, 1.75 s |
| 11 | 35.2 | lao_slap; 36.9 pang |
| 12 | 38.8 | nosight; 40.2 blur + card |
| 13 | 43.7 | kneel |
| 14 | 46.4 | shout; 48.7 floor + card |
| 15 | 51.8 | crouch |
| 16 | 54.0 | wrong2 |
| 17 | 57.6 | teach; 59.3 getup; 60.5 teach (from the cliff) + card |
| 18 | 63.5 | three + card; 65.6 blank |
| 19 | 68.2 | thumb2 + counter (ticks 5 to 6 at 70.1) |
| 20 | 72.1 | tower1; 73.9 tower2; 75.7 the monkey's POV |
| 21 | 79.5 | kneel, closer |
| 22 | 82.25 | run2 (music in); 85.3 chase |
| 23 | 88.3 | phone insert (code); 92.0 her live picture on the move (crop of chase) |

## Departures from the script
1. Row 23, "she runs": there is no drawing of her running. The image budget was used up. The last 2.25 s are her own live picture, hand-held and bobbing with footsteps, under the 直播 mark.
2. Row 21: "she tilts the phone up at the tower" reuses the row 13 kneeling drawing, framed closer.
3. Row 17: the tourists' cut sits on 枪，它没得 in the middle of the line, and the three-word card comes after it on 墙，在那边.
4. Row 6: the first drawing is framed on the monkey alone, because the drawing had Logan reaching with HIS RIGHT arm.
5. Row 11: 老六 carries the corn in his teeth, since both hands are busy.
6. Row 13: she is in a low kneeling squat, not clearly on one knee.
7. Row 6 has a third picture, 0.6 s close on the red print after the hand is gone, because the monkey's hand hides the mark in the slap drawing.
8. The row 10 blur uses the same drawing as the row 12 blur (丝雨 facing him), so the two views agree.

## Weak spots
- `chase` is on screen in three shots of the last nine seconds (wide, inside the phone, her live picture).
- Shout (row 14) and crouch (row 15) have no lip movement: his mouth is drawn open; the warden's is behind the slingshot bands.
- The lao_slap drawing: 瘦哥's wire glasses hang off one ear, but in `chase` they do not look bent.
- 老六's scar is a V or an X in some drawings and a single line in others.
- Screen direction flips between offer2 (monkey on the right) and taken (monkey facing right).
- In glare the slap mark is thinner than in the other shots. In the close-up of the print his mouth is already closed, one cut after the O.
- Row 5: he looks at the monkey's chest only slightly; the eyes read as nearly level.
- `reach` and `hand2` show the arm from slightly different angles (from the right, then from above); the white frames sit between them.

## Sound checks (nobody has listened: transcription and pitch only)
- All 16 lines cut from the final mp4 were read back by Azure speech-to-text. Differences from the script are homophones, except row 16 (墙 heard as 抢) and row 17 (抢 heard as 强, and 墙 as 强).
- Row 8: with the profanity masking off the service hears "You little shit." (for the spelled take it wrote "SHIT" in capitals). Measured in the final mp4, the last word is one syllable: about 0.2 s of hiss and 0.16 s of vowel, 0.36 s in all; the spelled take had four separate sounds over about 0.85 s.
- Pitch, measured on version 1 (these takes are unchanged): row 14 枪 163 to 171 Hz, level (qiāng); row 15 枪 166 to 178, level; row 16 墙 124 rising to 197 (qiáng); row 17 抢 dips to 84 and climbs to 103 (qiǎng), 枪 185 to 189, level (qiāng), 墙 97 rising to 173 (qiáng). Row 2 抢 is mostly unvoiced in the tracker, so its tone is **not confirmed**.
- Listen first to: row 17 (all three words), row 16, row 2, and 周师傅's voice in general.
- No Lantern sound between 33.5 and 74.3 s (the far-off start-up chime). In the blur the whole mix drops to about -53 dB RMS (river only).

## Changing 周师傅's voice
`audio/zhou_raw/{02,15,17,18}.raw.mp3` are the untouched lines; `scripts/prep_audio.py` tightens the pauses and lowers the pitch (0.92). Put new takes in `audio/`, update the word timings in `audio/lines.json`, run `prep_audio.py`, `audio.py`, `subs.py`, `render_all.sh`. The shot list and mouth flaps follow the timings; no drawing changes.

## Music hand-off for scene 3
- Script: `scripts/chase_music.py`, `chase(bars, first_bar)`; also a command line: `chase_music.py OUT.wav bars first_bar`. Instruments come from `ep01/music/score.py` (`st_fight`).
- **160 BPM, 4/4, D minor.** One chord a bar: Dm, Dm, Bb, C. One bar = 1.5 s = 36 frames.
- In version 2 it starts at 82.25 s (frame 1974), on the row 22 cut, and plays 8 bars. **The hard cut is on the bar line after bar 8 (a C bar), the end of the second 4-bar cycle.** No fade.
- Scene 3 starts on frame 1 with bar 9, which is bar 1 of the cycle (Dm): `chase(n, first_bar=8)`. With `first_bar` above 0 there is no opening accent.
- `audio/scene2.chase_tail.wav` is the ring-out of bar 8 past the cut, at mix level: lay it under the first moments of scene 3 so the reverb does not stop.
- Level: multiply `chase()` by the gain in `audio/scene2.chase_handoff.json` (it includes this scene's loudness gain).

- **Version 2 did not touch** `chase_music.py`, `scene2.chase_handoff.json` or `scene2.chase_tail.wav`. The music plays at exactly the hand-off gain (checked sample by sample before ducking). Only `starts_at` and `cut_at` in the json are old times: it is now 82.25 and 94.25.

## Images
40 calls, US$2.991 of 3.30 (`gen/spend.log`). Five drawings rejected, kept in `gen/rejected/`: one slap on the wrong cheek, four with his RIGHT arm doing the work. Gold-module corrections are done in code (`scripts/prep_keys.py`).

## Checks on the final file (version 2)
- Both mp4s: 1920x1080, 24 fps, 2262 frames, 94.250 s, AAC 48 kHz stereo, decoded end to end with 0 errors.
- Encoded sound: -16.0 LUFS, LRA 10.1, true peak -0.6 dBFS. Music at least 13 dB under lines 22 and 23.
- freezedetect (-45 dB, 0.5 s) over the whole scene: 0 holds (version 1: 9).
- 170 frames looked at (`qc/v2_0.jpg` to `v2_10.jpg`) and the theft at 12 frames a second (`qc/v2_theft_12fps.jpg`).
