# Episode 8, scene 4 (假): review

`scene4.mp4` (captions) and `scene4.clean.mp4`: 85.88 s, 1920x1080, 24 fps, h264 + aac 48 kHz stereo. 34 shots, 24 captions.

## Shots
| Row | Time | Picture |
|---|---|---|
| 1 | 0.0 | the door-table: marker (钱够：0天, 签证：39天), dark phone, unsigned contract; card 星期四·早上 |
| 2 | 3.1 | headline; both read; arms up; the rib |
| 3 | 10.8 | 丝雨, card 假 jià / jiǎ; headline again with 假赛 marked |
| 4 | 16.2 | four Episode 7 clips in a phone, headline on top, red text |
| 5 | 22.5 | 守仁, honestly puzzled |
| 6 | 25.2 | 丝雨; an editor's timeline: four clips tagged 真, joined, stamped 假 |
| 7 | 30.9 | Rex's hand, gold microphone, cufflink; 守仁 watches |
| 8 | 35.3 | twelve contracts un-sign, 雷总's message; the marker on the door |
| 9 | 42.5 | 陆野 in the doorway; glasses go ON |
| 10 | 47.0 | through the glasses: 找到证据, the message picture |
| 11 to 13 | 52.6 | 丝雨 / 陆野 pushes a bun / 守仁 takes it, 不发 |
| 13 end | 65.1 | he deletes it; 丝雨 looks |
| 14 | 69.2 | phone rings; the manager; the camera slides to the contract |
| 15 | 74.0 | 我的是真的; three people stare |
| 16 | 80.6 | 白师父; the empty doorway |

## Changes from the script
- About 86 s instead of about 77 s: the 假 joke, the evidence and the silence before 发吧 needed the time.
- Code inserts added so that no framing is held too long: the headline (twice), the editor's timeline in row 6, the delete screen.
- Red text of row 4 stays on over clips 2 to 4. Clip 4 runs at 0.72 speed. Clips 1 and 2 play their original Episode 7 sound.
- The door marker shows both counters (money 0, visa 39). Labels 热搜第一 and "Rex" were added.
- On-screen messages and the headline also have captions.
- The client list goes dark and blurred behind 雷总's message, because the struck names ran under the caption.
- Bilibili: row 15 frames him wider than the full cut, to leave room for the hand.

## Repairs in code after the drawings
- `rib_down`: the first drawing held the middle of the belly; redrawn by masked edit with the palm on his right lower ribs.
- Gold barrel painted at his right temple in `lg_firm`, `lg_dignity`, `lg_hair`, `lg_glasses`; a second gold hinge at his left ear in `lg_glasses` painted out.
- `rex_mic`: redrawn, because his skin came out dark brown. `ep02/scene3/gen/rex_thumb.png` was attached as the reference; skin, thick neck and round crest ring now match it (`qc/rex_compare.jpg`). The drawing cuts his neck off flat at the top, so the shot is framed below that line and below the chin.
- `ly_bun`: hoop drawn in the wrong ear, removed. `lg_sad`: cheek sunburn softened so that it does not look like a slap mark.
- The film poster is printed on the hut wall in every picture that shows that wall.

## Checks on the final file
- Both files decode with 0 errors; no freeze of 0.5 s or more.
- Captions: text runs from about y 838 to 1036. Looked at both ends of all 24 captions: no card, status corner or message text lies under one. At 15.9 to 16.1 s the speaker's name just touches the lower edge of the headline's thumbnail picture.
- 136 frames looked at as contact sheets (start, middle and end of every shot); 6 full size; one frame of every shot at half size.

## Weak spots
- His tears in the rib shot are thin pale lines and can look like scratches.
- The caption covers the hand on the ribs for its first half second, and part of the bun in row 13.
- `rib_down`: the palm starts on the right ribs but the fingers reach the middle of the body.
- The hut is drawn a little differently in rows 9 and 16 (no roof slab above the wall) from the set picture, and the poster looks larger beside 陆野.
- In row 9 the poster is large, dark and close to his head.
- In the three-person stare 丝雨's and the aunt's lips are slightly open.
- Row 4, clip 3: the red text covers part of the hands on the mat.
- The thumbnail under the headline is small, and his thumb is cut off in it (kept clear of the captions).

## Sound
`check_scene.sh`: voices -14, gaps -37, floor -50 (dB), exit 0, nothing flagged. -15.8 LUFS, peak -3.5 dBFS; music at least 18.8 dB under every line.
There is no wind or hiss bed, only a low hum under 200 Hz.

Read back by speech-to-text: 03, 06, 07, 09, 11, 12, 13, 14, 15, 16 exact. 05 (English) came back as "But all of that. Happened." 02 came back with 硬哥 as a homophone.
Pitch: 假 jià in 02 falls, 假 jiǎ in 03 dips.
Nobody has listened to this. By ear, please: 02 (does 硬哥……假 sound like slow reading?), 05 (the pause before HAPPENED), 12 (the silence before 发吧), 14, and in `audio/bili/` 4.2 and 4.14 (鹰 yīng rises instead of staying level).

## Bilibili
`BILI = False` at the top of `scripts/render.py` (or `--bili`); `subs.py --bili`, `audio.py --bili`. Stills in `qc/bili/`: 4.2, 4.3, 4.4, 4.15.

## Drawings
23 calls, US$1.72 of the 1.90 cap (`gen/spend.log`): 16 key drawings, 2 redraws of Rex's hand (the second is used), 1 repair, 1 Bilibili arm, 3 mouth sheets. One request timed out and one lost its connection; if the service billed those, the log does not show it.
