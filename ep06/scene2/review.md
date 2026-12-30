# Ep06 scene 2 (抢): review notes

`scene2.mp4` (captions) · `scene2.clean.mp4` (no captions) · `scene2.subs.json` · 96.9 s, 1920x1080, 24 fps, 40 shots, script rows 1 to 23.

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
| 8 | 26.5 | **beat 2**: glare; 28.7 his POV (lao_glare), red HUD |
| 9 | 31.2 | **beat 3**: hand1 (human hand, from behind); 32.5 hand2 (monkey's hand, from in front) |
| 10 | 34.0 | the glasses' view, tumbling; 36.1 **beat 4**: bare blur, 1.75 s |
| 11 | 37.9 | lao_slap; 39.6 pang |
| 12 | 41.5 | nosight; 42.9 blur + card |
| 13 | 46.3 | kneel |
| 14 | 49.0 | shout; 51.4 floor + card |
| 15 | 54.5 | crouch |
| 16 | 56.6 | wrong2 |
| 17 | 60.3 | teach; 62.0 getup; 63.2 teach + card |
| 18 | 66.2 | three + card; 68.3 blank |
| 19 | 70.9 | thumb2 + counter (ticks 5 to 6 at 72.8) |
| 20 | 74.8 | tower1; 76.6 tower2; 78.4 the monkey's POV |
| 21 | 82.1 | kneel, closer |
| 22 | 84.9 | run2 (music in); 87.9 chase |
| 23 | 90.9 | phone insert (code); 94.7 her live picture on the move (crop of chase) |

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
- The end of teach2 and three are nearly static cameras, to keep the cards off the faces.

## Sound checks (nobody has listened: transcription and pitch only)
- All 16 lines cut from the final mp4 were read back by Azure speech-to-text. Differences from the script are homophones, except row 8 (the profanity filter hides "shit"), row 16 (墙 heard as 抢) and row 17 (抢 heard as 强, 枪 as 敲).
- Pitch in the final mp4: row 14 枪 163 to 171 Hz, level (qiāng); row 15 枪 166 to 178, level; row 16 墙 124 rising to 197 (qiáng); row 17 抢 dips to 84 and climbs to 103 (qiǎng), 枪 185 to 189, level (qiāng), 墙 97 rising to 173 (qiáng). Row 2 抢 is mostly unvoiced in the tracker, so its tone is **not confirmed**.
- Listen first to: row 17 (all three words), row 16, row 2, and 周师傅's voice in general.
- No Lantern sound between 36.1 and 76.9 s (the far-off start-up chime). In the blur the whole mix drops to about -53 dB RMS (river only).

## Changing 周师傅's voice
`audio/zhou_raw/{02,15,17,18}.raw.mp3` are the untouched lines; `scripts/prep_audio.py` tightens the pauses and lowers the pitch (0.92). Put new takes in `audio/`, update the word timings in `audio/lines.json`, run `prep_audio.py`, `audio.py`, `subs.py`, `render_all.sh`. The shot list and mouth flaps follow the timings; no drawing changes.

## Music hand-off for scene 3
- Script: `scripts/chase_music.py`, `chase(bars, first_bar)`; also a command line: `chase_music.py OUT.wav bars first_bar`. Instruments come from `ep01/music/score.py` (`st_fight`).
- **160 BPM, 4/4, D minor.** One chord a bar: Dm, Dm, Bb, C. One bar = 1.5 s = 36 frames.
- It starts at 84.917 s (frame 2038), on the row 22 cut, and plays 8 bars. **The hard cut is on the bar line after bar 8 (a C bar), the end of the second 4-bar cycle.** No fade.
- Scene 3 starts on frame 1 with bar 9, which is bar 1 of the cycle (Dm): `chase(n, first_bar=8)`. With `first_bar` above 0 there is no opening accent.
- `audio/scene2.chase_tail.wav` is the ring-out of bar 8 past the cut, at mix level: lay it under the first moments of scene 3 so the reverb does not stop.
- Level: multiply `chase()` by the gain in `audio/scene2.chase_handoff.json` (it includes this scene's loudness gain).

## Images
38 calls, US$2.846 of 2.90 (`gen/spend.log`). Five drawings rejected, kept in `gen/rejected/`: one slap on the wrong cheek, four with his RIGHT arm doing the work. Gold-module corrections are done in code (`scripts/prep_keys.py`).

## Checks on the final file
- `scene2.mp4` and `scene2.clean.mp4`: 1920x1080, 24 fps, 2326 frames, 96.917 s, AAC 48 kHz stereo. Both decoded end to end with 0 errors.
- Encoded sound: -15.9 LUFS, LRA 11.0, true peak -0.7 dBFS (the wav is -1.3; AAC adds the rest).
- 165 frames from the encoded `scene2.mp4` were looked at (`qc/final_0.jpg` to `final_10.jpg`), at least three per shot. No new faults.
- The transcription and the pitch readings above were repeated on sound cut from the encoded file, with the same result.
