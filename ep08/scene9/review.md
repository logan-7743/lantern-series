# Episode 8, scene 9 (十天, with the end card): review

`scene9.mp4` (captions) and `scene9.clean.mp4` (none), 1920x1080, 24 fps. The story runs to about 88.6 s, then black, two pages of gold words and the title 第9集：《陪练》; 100.4 s in all.

## Checks on the finished file
- `check_scene.sh`: `scene 1 0:00.0  voices -16  gaps -32  floor -48`, exit 0, nothing flagged. (The first render was flagged for the end-card music; that music is now 5 dB lower.)
- Decode errors: 0 in both files. Loudness -16.2 LUFS, peak -3.0 dBFS.
- Music is at least 16.8 dB under every line. In the music-free stem the floor between lines is 38 dB under the voices, and the loudest effect (the ring) is 9.5 dB under the voice peaks.
- Airliner: 99.8 percent of its energy is under 200 Hz, nothing above 1 kHz.
- `freezedetect` (1.5 s): only the two word pages and the title. No held picture in the story.
- Frames from the final file were looked at: start, middle and end of every shot, 16 of them at full size. The last change after that was sound only; the pictures were copied, not encoded again.

## Departures from the script, and why
- **Length.** The story is about 88 s, the script guessed 79 s. The voices came out slower than the guess and the cards need their 2.5 s.
- **Glosses.** The sign, the note, the comment and the phone messages have pinyin and English in the captions; the pictures only carry the Chinese (the comment card also has a small English line).
- **Row 13.** A ringing screen (来电 · 老板) before the call and a hung-up beat after it, so the call has a start and an end. The empty doorway comes under "nobody can mail you there either".
- **Two inner cuts.** The two long shots at sunset (the pair from behind, Logan's first-time-all-year line) each get a closer second framing, so nothing is held longer than four seconds.
- **Row 4.** The candle shot starts on the sign and tilts up to 白师父 testing the candle, so the sign is read before the caption covers it.
- **Dummies.** Never whole. Most shots frame them out. The phone shots and the last shot came back with whole ones and were repaired (code for the phone shots, a redrawn patch for the last shot); the last shot shows them as the reference says (left one arm, middle snapped with its top on the ground, right a stump with one crooked arm tied on).
- **Phone hand.** The phone shots show his LEFT hand; the drawing was asked for as his right.
- **The empty hut at dusk** is the day and the night set drawing mixed in code.
- **Counter.** 签证 38 in the morning and on the first message, 10 from the message in 9.11 on.
- **End card.** All nine scenes' gold words once each, where they first appear: 67 words, two pages.

## Weak spots
- Nobody has listened. Voices were checked by transcription and pitch tracking only; every effect is synthesised.
- The gold barrel on the glasses was painted or moved in code on five drawings (logan_wave, logan_plane, logan_happy, logan_yes, logan_read).
- Logan's eyes are greyer in some drawings and bluer in others.
- The background of the phone shots has cloned city behind the washing pole; it is soft, but a close look finds it.
- The candle shot opens with the top of 白师父's head out of the picture, then tilts up.
- Each speaker has one open mouth, so the talking is two-position.

## Lines worth listening to
03 师父！走好！, 12 换锁……他换的不是锁, 13 (the boss, "Cute!"), 16 挨打的, 17 ……我会！

## Milder Bilibili version
`scripts/render.py --bili`: rows 1 to 5 are kept by default. The fallback is code only: 白师父退休了 with a red frame, the card 退休, and a retirement banner over the candles. Stills in `qc/bili/`. No voice line changes.

## Drawings
24 image calls, about US$2.02 of the US$2.15 cap. One call (about US$0.08, estimated) was wasted: the first mouth sheet was paid for but not saved, because of a wrong output path. One drawing was rejected (`gen/rejected/candle_v1.png`, wrong street).
