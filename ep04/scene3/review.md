# Ep 4, scene 3 ("九 / 酒", the noodle shop at night): review

Nobody has listened to this scene. Every audio statement below comes from measurements (speech-to-text read-back, pitch contour, loudness), not from ears.

## Files

- `scene3.mp4`: captions burned in. 1920x1080, 24 fps, 88.6 s (target was about 85 s).
- `scene3.clean.mp4`: same picture and sound, no captions.
- `scene3.subs.json`: 25 caption cues.
- `audio/scene3.wav` (full mix), `audio/scene3.sfx_dialogue.wav` (music-free stem), `audio/scene3.music.wav`, `audio/scene3.report.json`.
- `gen/` (17 drawn keys, `layers/` mouth patches, `rejected/`, `spend.log`), `scripts/`, `prompts/`, `qc/` (`fin_0..15.jpg` are 144 frames from the final captioned file).

## Shots

| Time | Rows | What is on screen |
|---|---|---|
| 0.0-3.5 | 1 | Wide: owner sets two bowls down; card 星期三 · 晚上 |
| 3.5-5.4 | 1 | Owner looks at Logan's face (the Ep 2 drawing of him) |
| 5.4-8.4 | 1 | Face-down phone by the vinegar; a ladle drops an egg into the bowl; a phone buzzes |
| 8.4-15.4 | 2 | Code phone: 新房东 message, rent ¥2,400 to ¥7,200, then "P.S. Nobody gives the hat back. — R" |
| 15.4-19.2 | 3 | Logan with the pink phone: "He tripled my rent. Over a HAT." Card 房租 / 房东 |
| 19.2-23.0 | 4 | Napkin: 16天 struck out, 9天 written; corner counter 钱够 16 to 9 |
| 23.0-25.2 | 5 | 丝雨 raises her arm: 老板！酒！ |
| 25.2-29.2 | 6 | Logan puzzled: 对，九天。……他怎么知道？ with a question mark |
| 29.2-31.5 | 7 | 丝雨: 酒。喝的酒。 |
| 31.5-34.9 | 7 | Owner's hand sets down the green bottle (code label 白酒 52°) and two cups; card 九 / 酒 / 白酒 |
| 34.9-38.1 | 8 | Logan with the cup: 医生说……不能喝酒？ |
| 38.1-41.6 | 9 | Pour insert, her line over it; counter 假装听懂: 4 |
| 41.6-43.1 | 10 | Cups touch; card 干杯 |
| 43.1-46.3 | 10 | Two-shot: Logan red in the face, she is already pouring again |
| 46.3-50.4 | 11 | Logan (flushed): 十家拳馆。没人要我们。 |
| 50.4-52.6 | 12 | 丝雨: 我也掉了两千个粉丝。 |
| 52.6-56.1 | 12 | Code phone flips over: 粉丝 · 本周 −2,000 |
| 56.1-58.1 | 13 | Logan: 那你发吧。 |
| 58.1-62.2 | 14 | Code phone: 草稿箱 · 2个视频 · 未发布 |
| 62.2-63.9 | 15 | 丝雨: 我相信你赢了。 |
| 63.9-67.2 | 15 | Her hand leaves the face-down phone; she drinks; card 相信 |
| 67.2-70.5 | 16 | Logan, hand over mouth: 丝雨……我想脱…… |
| 70.5-71.9 | 17 | 丝雨 pulls her coat shut: ……在这儿？！ |
| 71.9-73.6 | 17 | Same drawing, camera whips to the customer frozen mid-slurp |
| 73.6-77.1 | 18 | Owner holds the bucket at arm's length: 是"吐"。四声。 Card 吐 ✓ / 脱 ✗ |
| 77.1-80.0 | 19 | Wide: Logan's head in the bucket, owner looks at the sky; retch off screen |
| 80.0-81.3 | 19 | 丝雨 watching |
| 81.3-84.5 | 20 | Bucket again, his voice from inside: "…Maybe I should just go home." |
| 84.5-88.3 | 21 | Close on 丝雨: 回家？……哪个家？ |
| 88.3-88.6 | | Hard cut to black |

## Checks run

- Speech-to-text read back all 18 lines as scripted, apart from homophones (05 heard as 九, 09 她/他, 16 脱/拖, 18 吐/兔). English lines exact.
- 脱 vs 吐 by pitch: 脱 in line 16 is flat at about 161-165 Hz (1st tone). 吐 in line 18 falls from about 207 to 105 Hz (4th tone). 酒 is the same in lines 05 and 07.
- Line 20 through the bucket filter still transcribes as "Maybe I should just go home."
- No laughs or sighs in any voice text.
- Mix: −15.9 LUFS, music at least 17.2 dB under every line, peak −3.6 dBFS.
- Frames: 144 frames from the final captioned file viewed on 16 sheets. Injuries, glasses and outfits consistent; one mouth per face; all code text correct; captions clear of the phone screens.

## Departures from the script

- Length 88.6 s, not about 85 s.
- Row 1: the owner's look at Logan reuses the Ep 2 drawing `o_flat`.
- Rows 9, 12 and 14 play over inserts (pour, stats phone, drafts phone), so there is no lip movement for those lines.
- All phone screens and the row-12 flip are handsets drawn in code, not drawings of her hand turning the phone.
- Row 13: the left-shoulder shrug is not drawn. The shot reuses the cup key with a code tint for the flush.
- Rows 19/20 are split by a 1.3 s reaction shot of 丝雨.
- The second draft thumbnail is the Ep 3 scene 5 drawing of Logan.
- The rent message caption is split in two and abridged, with a 附言 gloss for the P.S.
- The 钱够 counter is my own design.
- The shop sign is left blank. The README says it is mapped on in code "as before", but Eps 1-2 never mapped it.
- Owner's voice uses pitch −2% as in the aired Ep 2 (cast.json says rate −2%).

## Weak spots

- 43.1-46.3: the two-shot seats them side by side; the wide at 0.0 has them across the table. In this shot the cup is in his right hand, in the next it is in his left.
- 43.1-46.3: the 干杯 card touches the top of Logan's hair.
- 46.3-50.4 and 56.1-58.1: the red face is a code tint and reads a little flat.
- 67.2-70.5: he covers his mouth with his right hand (the bad-shoulder side), and he is not visibly grey-green.
- 63.9-64.8: the caption sits over the face-down phone.
- 74.1-76.0: the owner's talking mouth is a patch transplanted from an earlier version of the drawing. It looks clean in stills; check it in motion.
- 67.2 and 77.1: chopsticks, not a fork, in Logan's bowl.
- 0.0-3.5 and 73.6-77.1: two glyph-like neon signs in the skyline were smeared into plain strips in code. A few smaller sign-like marks remain in the skyline (0.0-3.5 top left, 70.5-71.9).
- A cook is visible in the kitchen background in several keys.

## Listen for

- Lines 05 and 07 (酒), 16 (脱, must sound like 1st tone) and 18 (吐, 4th tone): the jokes depend on them.
- Line 20 through the bucket filter (81.3-84.5): is it muffled but intelligible?
- The retch at 77.5: it should read as off screen and not too graphic.
- The phone buzz at 7.9, the clink at 41.9, and the music level under lines 13 and 18 (the narrowest margins).

## Cost

Image spend US$2.52 across 29 calls, which is US$0.02 over the US$2.50 cap. About US$0.25 of that was wasted: a duplicate batch job I launched by mistake regenerated three keys (sclose, clink, obucket). It also overwrote the bucket drawing after its mouth patch had been made, which is why that patch is a transplant.
