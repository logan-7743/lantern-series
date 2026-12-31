# Episode 7, scene 4 (听得懂): review

57.375 s, 41 shots, 1920x1080, 24 fps. `scene4.mp4` (captions), `scene4.clean.mp4`, `scene4.subs.json`.
Images: 41 calls, US$3.02 of 3.40 (`gen/spend.log`).

## Departures from the script
- 57 s, against an estimate of about 78 s: fast cutting on a 160 BPM grid. The three written pauses are kept.
- Two added inserts of feet (after row 1, after row 10: what Master Bai is watching).
- Row 14 also shows the HUD line `下一招：高扫腿`, so that her mistake is visible before she shouts.
- Row 12: the jab lands over his RIGHT glove. The drawing came back as a left hand and was mirrored.
- Rows 4, 9, 14: Lu Ye stands on the left and Logan on the right (mirrored so that the right foot is in front). Same in row 17.
- Row 20 is two recordings, with the "8" on the wall between them.
- Contradictions in the script are settled as in `ep07/ref/README.md`.

## Drawings changed in code (no extra calls)
- `rib_m`: Lu Ye moved 88 px toward Logan, so the shin, not the ankle, is on the ribs (`shift_rib.py`). The floor seams are outside every camera used.
- `hit_c_m`, `pov_m`, `pov_down_m`, `si_shout_m`: mirrored to get the right limb, the towel on her left shoulder; the hoop and the gold barrel repainted.
- `bai_w`: blue canvas made white. `towel_eyes`: irises repainted toward Logan (`eyes_right.py`).
- Low-kick prediction: line art turned down at the hip.
- Unused drawings with a wrong limb, side or contact are in `gen/rejected/`.
- `check_m`: Lu Ye moved 72 px, so the check is shin on shin (`shift_kick.py`).

## Weak spots
- Row 12 low kick: the lower shin and ankle cross the thigh, not the middle of the shin. Moving him left smudges on the shorts.
- First jab (5.4 s): once his head snaps back, the glove sits by the jaw, not on the nose. The impact frames cover the contact.
- Rib kick: Logan's body barely folds round the shin and his elbows are not very high; the shot before shows the open ribs better.
- The HUD panels in rows 4 and 9 are up for about a second each, because the shots are short.
- After the cross, blood shows only where his left nostril faces us (bleed, low kick, kneeling close-ups, standing).

## Sound (measured; nobody has listened)
- `check_scene.sh`: voices -11, gaps -26, floor -32, no flags. -16.1 LUFS, true peak -2.8 dBFS.
- Loudest 0.1 s: voices -7.9, effects -12.4 dB. Music at least 14 dB under every line. Breath 18.7 dB under the voices.
- Digital silence 41.38 to 46.46 s. Rib: one low thud, no crack.
- All 11 lines transcribed as scripted (她/他 sound the same). 听懂了 was heard with a question mark on 5 of 6 takes. Tone contours checked on 右边, 左边, 上面, 别扔, 站.

## Checks on the final files
Full decode of both files: 0 errors, 1377 frames, 48 kHz stereo AAC. `freezedetect` (0.4 s): nothing. One frame per shot, plus one just after each hit: `qc/final_0.jpg`. Patches: `qc/patches.jpg`. Bilibili stills (no blood; star for the rib): `qc/bili/`.
