# Episode 7, scene 3: 打断 (the bet)

Length 96.4 s (script estimate 81 s), 40 shots, 1920x1080, 24 fps. Files: `scene3.mp4` (captions), `scene3.clean.mp4`, `scene3.subs.json`, music-free stem `audio/scene3.sfx_dialogue.wav`.

## Measured on the final file
- 96.375 s of picture. Same format as `ep06/scene3/scene3.mp4`: H.264, 1920x1080, 24 fps, AAC 48 kHz stereo 192k.
- Full decode of both files: 0 errors. `freezedetect` (0.5 s): nothing.
- Loudness -16.1 LUFS, peak -3.4 dBFS.
- `check_scene.sh`: voices -13, gaps -32, floor -42 (not flagged, exit 0). The background floor is 29 dB under the voices.
- Music at least 16.8 dB under every line; none at all in rows 7 to 9.
- Effects: the loudest 50 ms outside speech is the bell at -15.1 dB; the quietest line peaks at -11.7 dB (`scripts/fxlevel.py`).
- Frames from the final file looked at: one per shot, plus the first and last frame of every shot (`qc/fin_*.jpg`).

## Departures from the script
- 15 s longer than the estimate. The extra time is in rows 5 to 10: Rex's message holds 3.7 s, its translation comes one line at a time over 4.8 s, 陆野 goes pale for 1.75 s before he speaks.
- Cutaways that the script does not list: the giant screen alone (row 1), 白师父 in the corner while his name is said (row 12), Logan still smiling while the 扛 card finishes (row 10), Logan deciding (row 6).
- Row 12 and row 1 carry no REC mark: the giant screen behind them already says 直播中.
- The bell is heard and not seen: it rings once over Logan's blurred view with the clock at 3:00, 0.85 s before the cut. Scene 4 opens on the ring-out and must not strike it again.
- No breath noise on 陆野's shock or Logan's last shot (hiss reads as wind); two soft heartbeats instead.

## How contradictions were settled
- Logan wears the glasses with the training outfit in rows 11 to 13 (ep07/ref/README.md) and has none from row 14.
- Every HUD picture from row 14 is 丝雨's view. The status corner is 钱够：0天 · 签证：41天 on both wearers. The clock shows 3:00 only, in the last two shots.
- The colour leaving 陆野's face is a regrade of his own skin pixels, not a new drawing.
- `BILI = False` is at the top of `render.py`. No row of this scene is in the Bilibili table, so there are no `qc/bili/` stills and no `audio/bili/`.

## Repairs made in code
- `lg_corner`, `lg_think`: the model painted the gold barrel on his left temple arm; those pixels are now frame grey.
- `ins_arm`: drawn as a left hand; mirrored (no text or props in it).
- `si_on`, `si_shock`: a gold rivet at her left hinge painted frame grey; the gold stays at her right temple.
- `hand_sh`: first drawing hid Logan's hand behind the collar; redrawn once (`gen/rejected/hand_sh.png`).

## Weak spots
- `si_shock`: her open mouth in row 15 is large and has almost no teeth; it carries the whole line, including the quiet first half.
- `fam`: 陆野's shout has sharp corner teeth. The bigger open mouths are one shape each, opened and closed on twos.
- 陆野's drained face is close to black and white. That is on purpose, but it is a strong effect.
- The giant screen is a shade lighter here (charcoal, as drawn) than the shared graphic's own colour, so that no edge shows round the figures. Compare with scenes 4 to 6 when joining. In row 12 its outer edge is still slightly uneven at full size.
- 白师父's row 13 and row 17 shots are the same drawing at two sizes.
- The gold LANTERN label is pale against the light ceiling in 丝雨's view.
- Row 5's translation panel is on screen for 4.8 s; its lines keep arriving, but the framing is the same.

## Voices
15 lines, Azure. Read back by speech recognition: every line right, except homophones the recogniser cannot tell apart (陆野/鹿野, 试用/是用, 扛/抗, 师父/师傅, 站/战). Pitch contours checked for 打断, 踢馆, 还, 站. Nobody has listened to them.

## Images
26 calls, US$2.22 of 2.50 (`gen/spend.log`). Prompts in `prompts/`.
