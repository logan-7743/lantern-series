# Episode 9 《陪练》: shared references and continuity

For all eight scene builders. Read the whole file before drawing. The script is `ep09-script.md`. Where this file settles something the script says two ways, it says so under "Settled"; follow it and mention it in your review. Anywhere else the script wins. Paths are relative to `lantern-series/` unless they start with `ref/` (= `ep09/ref/`).

**The nine mistakes this episode invites**
1. Glasses on **Logan in scene 4, scene 7, scene 8, or from 6.11 on**. In scenes 4 and 7 they are on **丝雨**.
2. The wrong side. The taped rib is **HIS RIGHT**. 铁兰 never hits it, and nobody does.
3. The wrong stance. Logan: **RIGHT foot in front**. 铁兰: **LEFT foot in front**. The image model wants the leg nearest the camera to be the back one: look at the feet of every drawing.
4. The wrong fist. ˉ = her LEFT. ˊ and ˋ = her RIGHT. ˇ = no fist at all.
5. 铁兰 smiling before 7.17, or frowning ever. An eyebrow, one millimetre, is a lot.
6. Apron and leggings in scenes 4 and 7, or fight kit anywhere else.
7. The poster on the yard wall before 3.15, or missing from that wall after it.
8. 怜 written on the mat. He writes 真可爱 and wipes out 爱. The new character is never shown there.
9. Words, numbers or logos drawn by the image model: shop sign, belt plate, poster, phone, paper. All of it is `ui9.py`.

## Reference drawings

### New
| File | What it is | Use, and small faults not to copy |
|---|---|---|
| `tiema.png` | 铁妈: teal blouse, white headscarf, white oversleeves and apron, black rubber boots | every drawing of her. About 150 cm: shorter than 铁兰 |
| `set_shop.png` | the shop from just inside the street door: stove and bowls LEFT, counter in the middle with the round cutting board, tofu frames, press and belt at the RIGHT end, curtained doorway to the yard at the back | scenes 1, 5, 6. Blank sign over the inner door: `letters_on(.., '铁家豆腐', SIGN_QUAD)`. Blank belt plate: `belt_on(.., BELT_QUAD)`. The heap has more than eleven sacks: the eleven are an insert (1.11) |
| `set_yard_day.png` | the yard: twelve pairs of gloves on the LEFT wall, kitchen door, bare plaster, kitchen window, small window upstairs, stone mill, blue mats, persimmon tree and four sacks RIGHT | scene 3; scene 4 in a late orange grade |
| `set_yard_night.png` | the same picture, same pixels, night, bulb on, kitchen warm | scenes 2 and 7; scene 8 graded to blue before dawn |
| `tielan_apron.png` | 铁兰 in shop clothes with the apron | scenes 1, 2, 3, 5, 6, 8. Full-length leggings under the shorts, purple wraps |
| `tielan_kit.png` | 铁兰 in fight kit | scenes 4 and 7. The MIDDLE figure stands RIGHT foot in front, which is wrong: take the kit and the face from it, never its feet. The middle figure of `tielan.png` has the same fault |
| `casey.png` | Casey Boone's poster portrait. Invented, no likeness | only through `ui9.poster_paper()` |
| `ui9_demo.jpg` | every shared graphic | look here before writing any graphic |
| `sound/` | the combination sound | see "The rhythm" |

### Copied from earlier episodes
| File | Use |
|---|---|
| `lantern_glasses.png` | attach whenever the glasses are in the picture |
| `logan_ep05.png` | everyday outfit, glasses on: scene 1 |
| `logan_hoodie.png` | black hoodie, glasses ON: scenes 2, 3, 5, 6, 8. Without glasses say "he is NOT wearing glasses" |
| `logan_fight.png` | training outfit, no glasses: scenes 4, 7 |
| `siyu_phone.png`, `siyu_ring.png`, `siyu_cage.png` | one of them in every drawing of 丝雨. In `siyu_cage.png` ignore what she holds |
| `baishifu.png` | 白师父. ONE chopstick through the topknot, a knee brace on each knee |
| `luye.png` | 陆野 in the white and mint tracksuit: 3.4 to 3.6 |
| `tielan.png` | 铁兰 in Episode 6, for the face |
| `spies.png` | 瘦哥 is the TALL one with round glasses: only his long thin hand, 3.3 |
| `prev_tape_ep08.png` | how the tape and the black gloves look |

Wording to paste into prompts: `scripts/wording.json` (LOGAN, SIYU, BAI, TIEMA, TIELAN, TIELAN_SHOP, TIELAN_KIT, LOGAN_KIT, SHOP, YARD, style). `start_scene.sh` makes your `mkjobsN.py` load it. Never send a photo of a real person to the image service.

### Which sheets for which rows
| Rows | Attach |
|---|---|
| 1.1 to 1.14 | `logan_ep05` + `lantern_glasses`, a trace of sunburn. With 铁妈: `tiema`. With 铁兰 (1.7, 1.11 to 1.13): `tielan_apron`, no gloves, she winds a wrap in 1.12 |
| 2.1, 2.2 | `tielan_apron`, bare purple wraps |
| 2.3 to 2.6, 2.14 | `tielan_apron` + "small open-finger black MMA gloves over the wraps" |
| 2.7 to 2.15 | Logan: `logan_hoodie` + `lantern_glasses`. 铁妈 in the doorway: `tiema` with a ladle |
| 3.x | `logan_hoodie` + `lantern_glasses`, one soybean stuck to HIS LEFT cheek; `tielan_apron`, no gloves |
| 4.x | `logan_fight`; `tielan_kit`; 丝雨 `siyu_ring` + `lantern_glasses`. Two people touching: the chosen drawing |
| 5.x | `logan_hoodie` + `lantern_glasses`; apron over the hoodie in 5.6 to 5.10 |
| 6.1 to 6.10 | `logan_hoodie` + `lantern_glasses` |
| 6.11 to 6.17 | `logan_hoodie`, "NOT wearing glasses"; they lie on the board |
| 7.x | as 4.x |
| 8.x | `logan_hoodie`, "NOT wearing glasses"; 丝雨 carries his brown jacket; 铁兰 `tielan_apron`, bare wraps |

## Logan by row

| | 1 Fri | 2 Sat | 3 Sat | 4 Sun | 5 Tue | 6 to 6.10 | 6.11 on | 7 Wed | 8 Thu |
|---|---|---|---|---|---|---|---|---|---|
| Outfit | brown jacket | hoodie | hoodie | training, barefoot | hoodie (+ apron) | hoodie | hoodie | training, barefoot | hoodie |
| Glasses | **on** | **on** | **on** | off (丝雨) | **on** | **on** | off, on the board | off (丝雨) | off, on the table |
| Face | trace of sunburn | red forehead from row 9, left cheek from 10 | a bean on HIS LEFT cheek | red forehead from row 3 | clean | clean | clean | red forehead | one red mark on the forehead |
| HIS RIGHT rib | taped, under the shirt | same; she touches it in 7 | same | tape shows | right arm does not go up | same | same | tape shows | he holds it standing up |

- **Mirror check.** Facing us, HIS RIGHT is the viewer's LEFT: tape, rib and the gold barrel of the glasses on the viewer's left. The barrel is on the WEARER's right temple arm, on 丝雨 too.
- The right arm reaches down. It never goes above the shoulder. 1.1 "arms wide" and 5.8 "arms up": LEFT high, RIGHT about chest height, every time.
- He falls and lies on his LEFT side (4.13, 7.11).
- No blood, no black eye, no swelling in this episode: redness only.

## Body sides and stances in the fights
铁兰 LEFT foot in front, Logan RIGHT foot in front: her left leg is on his right-hand side.

| Move | Tone | Her body |
|---|---|---|
| Jab | ˉ | LEFT arm straight, level with her shoulder, palm down; RIGHT glove at her chin |
| Uppercut | ˊ | RIGHT arm bent, fist rising in front of her, palm toward her; LEFT glove at her chin |
| Dip | ˇ | no punch. Both gloves at her chin, knees bend, head goes down and comes up on the other side. The mark is the path of her HEAD |
| Overhand | ˋ | RIGHT arm over the top and falling, elbow higher than the fist at first; LEFT glove at her chin |

- The three ★ positions limb by limb: the table in `cand/README.md`.
- **Camera in scene 4:** Logan on the viewer's LEFT, facing right; 铁兰 on the RIGHT. So HIS RIGHT side and the tape are nearest us.
- **Camera in scene 7 from row 7:** 铁兰 on the viewer's LEFT, facing right; Logan on the RIGHT. If 7.10 uses drawing B, put a white frame, a face or a close insert between 9 and 10.
- 2.10: "left cheek, left cheek" is her RIGHT hand, twice. 2.9 and 4.3: the jab on the forehead is her LEFT.
- 7.7: he slips to HIS LEFT, to the inside of her jab. 7.8: both heads at the same height, hers and his, profile to profile.
- 7.16: LEFT jab, dip, then the RIGHT uppercut, glove stopped just under his chin. He has dropped, so his chin is low. His eyes cross.
- In every order name arms and feet by the viewer's side as well as by the body side, and say the count: "exactly two people, four arms, four legs".

## The shared drawings: who makes what
No builder writes in another's folder. Look for the marker file; until it is there, use a stand-in and go on with the rest.

| Drawing | Maker | Where | Marker | Users |
|---|---|---|---|---|
| The belt on the press, close, plate BLANK, water dripping | **scene 1** (row 5) | `ep09/scene1/gen/shared/belt_press.png` and `belt_quad.json` = the four corners of its plate | `ep09/scene1/gen/shared/READY` | 3.12, 5.12 |
| 铁兰's four moves with the SACK, shop clothes, apron, gloves, night yard: `P1_jab`, `P2_upper`, `P3_dip`, `P4_overhand` | **scene 2** (rows 3 to 6) | `ep09/scene2/gen/shared/P*.png` | `ep09/scene2/gen/shared/READY_P` | 2.14 |
| The same four moves in FIGHT KIT, alone, no sack: `K1_jab`, `K2_upper`, `K3_dip`, `K4_overhand`; and `paths.json` = the path of the fist or head in each, in source pixels | **scene 2, before anything else it draws** | `ep09/scene2/gen/shared/K*.png` | `ep09/scene2/gen/shared/READY_K` | 4.3, 7.1, 7.16; 7.7 to 7.9 if useful |
| Night yard, empty | done | `ref/set_yard_night.png` | none needed | 2, 7, 8 |
| Poster on the wall | code | `on_paper(plate, poster_paper(), POSTER_QUAD)` | none needed | 3.15, 4, 7, 8 |

**How scene 2 draws the K set.** Seen from Logan's place, a little below her eyes: she comes toward the lens, face and chest three-quarter toward us, LEFT foot nearest us. So her LEFT arm is on the viewer's RIGHT. Seen like this she can be cut in front of Logan from either side; a side view would be right in scene 4 and wrong in scene 7, and mirroring is not allowed because it swaps her stance and her fists. Same size and place in all four, plain dark-plaster yard wall and blue mat behind, no sky, no lamp, no window, soft neutral light: scene 4 grades them orange, scene 7 cold. Write `paths.json`, then `READY_K` (an empty file), and say so in the report.
**How scene 2 draws the P set.** One held camera, sack hanging from the tree on the viewer's RIGHT, she faces right. Her LEFT arm is the far one. The sack splits only in P4.
Logan's side of each hit (forehead knocked back, guard driven back) is a drawing of Logan alone, made by the scene that needs it.

## Settled: where the script says two things

| Subject | Conflict | Do this |
|---|---|---|
| The four punches in scenes 4 and 7 | "reused from scene 2"; but the clothes are different (apron against fight kit) | two sets, both made by scene 2, as above |
| Her hands in scene 2 | Continuity: wraps. Row 8: "Gloves up". Row 9: "a glove on his forehead" | bare purple wraps in rows 1 and 2; small black gloves over them from row 3 |
| Mill | Continuity puts it in the shop, scene 2 row 1 in the yard | it stands in the yard |
| Logan's bed | "eleven sacks"; the yard has sacks too | eleven stacked sacks and a folded blanket inside the shop, back corner (1.11). Four other sacks stand by the tree; the one that is hung and split (2.2, 2.6) is a fifth. 8.1: they sit on the yard sacks |
| The belt in 3.12 | scene 3 is in the yard, the belt is in the shop | an insert: scene 1's drawing |
| Head position in the single | Positions: ear against her belly. Row 10: cheek squashed against her hip | the same place: low belly, just inside her LEFT hip |
| 7.11 "next to her on his LEFT side" | from above, which way | Logan on the viewer's LEFT of her, lying on HIS LEFT side with his face toward her, taped rib UP. He is not on top of anybody |
| 4.14 "to the sky" | he lies on his left side since row 13 | he has rolled onto his back for row 14 and 15 |
| 第38下 and 第100次 | two different numbers in one scene | both right: 38 hits landed on Logan; Lantern counted every combination it saw, also those on the sack |
| 还有两下 in 8.15 | forty promised (6.17), 38 in 7.1 | so no clean hit lands on him after 7.1. The uppercut in 7.16 stops short |
| 7.15 | "writes 真可爱 and wipes out 爱. Change one word" | the gap is left empty. 铁兰 fills it in the next row with her fist |
| 磨 | the script's pinyin says mó | 磨豆子, to grind in a mill, is **mò**. Caption, card page and voice |
| 签证代办 in 5.11 | "the next line of the message" | `MSG['5.11']` is the same screen with one bubble more |
| Who sees the HUD in 4.4 and 7.6 | "丝雨's POV" | she wears the glasses: gold ghosts and `HUD[..]`, no status corner |
| 5.9, 5.12 | everybody looks at the press | from the shop side the press is at the RIGHT end of the counter |
| 3.1 "twelve nails" | the set drawing | twelve pairs on the left wall; do not let a closer drawing change the number in view to more than twelve |
| The belt is the only gold thing in the shop | the sign letters are painted | sign letters old and dull (`letters_on` default), belt plate bright |
| Scene 8 light | "an hour or two later", "before dawn" | `set_yard_night.png`, bulb OFF, everything blue, only the kitchen window and door yellow |

## Counters

| | 1 Fri | 2, 3 Sat | 4 Sun | 5 Tue | 6 Tue | 7 Wed | 8 Thu |
|---|---|---|---|---|---|---|---|
| 钱够 | 99 | 98 | 97 | 95 → **365** (row 7) | 365 | 364 | 363 |
| 签证 | 10 | 9 | 8 | 6 | 6 | 5 | 4 |
| 真的听懂 | 8 | 8 | 8 | 8 | 8 | 8 | 8 → **9** (row 5) |
| 假装听懂 | 7 | 7 | 7 | 7 | 7 | 7 | 7 |
| Paying clients | 1 | 1 | 1 | 1 → 10 | 10 | 10 | 10 |

The corner (`status_layer(money, visa)`) belongs to Logan's glasses: only in his point of view in scenes 1, 2, 3, 5 and 6 up to row 10, and in 5.7 as a show graphic. In scene 8 only the small `counter_layer(new=9, old=8)`.

## Exact on-screen strings
All in `scripts/ui9.py`. Use its dictionaries, do not retype. The heavy font has NO `¥` glyph and fails silently: use the mark `'Y'`. Colon, dot, arrow, tick and cross are shapes too.

| Row | String | Function |
|---|---|---|
| 1.3 | sign `铁家豆腐`; HUD `世界冠军 · 训练基地 · 到了 ✓` | `letters_on`, `hud_layer(**HUD['1.3'])` |
| 1.5, 3.12, 5.12 | `GFC` on the belt | `belt_on` |
| 1.5, 1.8, 1.10, 1.13 and every other card | see the sheet | `card_layer(**CARDS['1.8'])` |
| 1.14 | `第9集：《陪练》` / Episode 9: "The Sparring Partner" | `title_layer` |
| 2.1 | `星期六 · 凌晨3:00` | `date_layer(DATES['2.1'])` |
| 2.3 to 2.6 | gold ˉ ˊ ˇ ˋ | `tone_path_layer(points, t)` |
| 3.2 | `陪练（12）`, twelve times `感冒了`, 09:00 to 09:03 | `colds_screen(n)` |
| 3.3 | `十二个人。每人五千。还送帽子。——瘦哥` | `spy_note` |
| 3.7, 3.15, 7.14 | `收割机 · CASEY BOONE · 左撇子 · 摔跤 · 爱荷华 · 23胜0负 · 下个星期天 20:00` | `poster_paper` |
| 3.9 | `爱荷华 · 安守仁的老家` / `对他：1胜0负` | `HUD['3.9']` |
| 4.4 | `组合：一、三、四 · 第7次` | `HUD['4.4']` |
| 5.3 | `GFC · 通知全体签约选手 … 不准合作` | `notice_screen('ban')` |
| 5.5 | `灯笼AI · 公司地址：铁家豆腐`, red stamp `铁家豆腐` with a soy-milk smear | `address_paper(stamp, signed)` |
| 5.6 | `差一个字就进去了` / `豆腐硬不硬？` / `下单！` | `COMMENTS`, `COMMENTS_BILI` |
| 5.7 | `钱够：95天 → 365天 · 签证：6天` | `status_layer(365, 6, money_from=95)` |
| 5.9, 5.11 | `地址已收到 ✓` `审核需要：15天`; then `大公司合同可以加急：1天` | `message('5.9')`, `message('5.11')` |
| 6.1 | `GFC · 通知 · 铁兰：合作违约 · 赔 ¥3,000,000` | `notice_screen('fine')` |
| 6.4 to 6.15 | the caller is `老板` | `call_screen('ring' / 'talk' / 'over')` |
| 6.9 to 6.13 | `她赢：三百万不要了。GFC签灯。直播。` / `她输：灯，给他。` / `说错一个字：没了。` | `deal_paper(1)` in 9, `(2)` in 11, `(3)` in 13 |
| 7.1 | `星期三 · 第38下` | `DATES['7.1']` |
| 7.3, 7.5 | three marks; then `真可爱` under them | `tone_row_layer(n, hanzi=..)` |
| 7.6 | `组合：一、三、四 · 第100次` | `HUD['7.6']` |
| 7.15 | `真可爱`, then `真可` and a wet smear | `wet_writing(n, wiped)` |
| 8.5 | `真的听懂：8 → 9` | `counter_layer(new=9, old=8)` |
| 8.8 | `妈妈 · 语音消息 · 0:14` | `voice_message_screen(p)` |
| 8.10 | `新海 → 爱荷华 · 单程 · 经济舱 · 星期天 23:55 · 付款人：妈妈` | `eticket_paper` |
| 8.14 | left lens `星期天 20:00 · 决赛`, right lens `星期天 23:55 · 航班`, across `安守仁 · 预测：？？？` | `lens_screen` + `lenses_on` on a drawing, or `two_lens_layer` |
| 8.15 | gold words (two pages), `未完待续……`, `第10集：《巅峰》` | `words_screen(page, k)`, `end_screen` |

- `on_paper(plate, picture, quad)` prints on a drawn paper, panel or phone and keeps its light; `stroke=True` for writing.
- The quads at the top of `ui9.py` are for the two set drawings. Measure again on every other drawing.
- `ui9` holds everything from `ui8` and `ui7`. Do not make your own version of anything in it.
- In `lens_screen`, LEFT and RIGHT are the viewer's, lenses toward us.

## The rhythm
`ref/sound/`, made by `scripts/combo.py`: **a tap, a soft swish, a heavy thud**, one beat (0.43 s) apart, 140 BPM. Order, spacing and sounds are the same everywhere: 2.3 to 2.6 teach them one by one, 2.14, 4.3 and 7.1 play them together, 7.3 plays them over black, 7.7 to 7.9 put 真, 可, 爱 on them. The joke needs at least four hearings.

| File | Move | Level against the thud | Contact inside the file |
|---|---|---|---|
| `combo_tap.wav` | jab ˉ | -9 dB | 0.00 s |
| `combo_swish.wav` | dip ˇ | -17 dB | 0.14 s |
| `combo_thud.wav` | overhand ˋ | 0 | 0.00 s |
| `combo_upper.wav` | uppercut ˊ into the sack, 2.4 only | -3 dB | 0.00 s |
| `combo_stop.wav` | the uppercut that stops, 7.16 | -15 dB | cut dead at 0.155 s |
| `combo.wav` | 1, 3, 4 together | | tap at 0.10 s, dip 0.53 s, thud 0.96 s |
| `combo_132.wav` | 1, 3, 2 stopped, 7.16 | | same |

- Use: `from combo import load, level_to, BEAT, PEAK_AT`, then `level_to(load('thud'), v - 3)` where `v` is the loudest 0.1 s of the voices in your mix in dBFS. The thud sits 3 dB under that; the others follow from the table. The swish is already soft: the 0.45 rule for `swish()` in `audio.py` is not applied to it again.
- **Hard without loud.** Take everything else out for 80 to 120 ms before the thud (music, bed, breath); contact drawing and sound on the same frame; one impact frame; a whole-frame jolt of 10 to 14 px that dies in four frames; 2 or 3 frames of stillness on contact; nothing else playing in the thud's first 0.15 s. Low weight and silence make the hit, not level.
- It has energy at 300 to 900 Hz on purpose, so that it is still a thud on a phone speaker.
- In 7.16 the third sound never comes. Leave at least 0.5 s of nothing where the thud should be.

## Props and who has them
| Prop | Where |
|---|---|
| Suitcases | 丝雨 and 白师父 1.4; then inside the shop |
| Cleaver | 铁妈's RIGHT hand; on the board 6.4 |
| Bowl of tofu | 1.10 to 1.14 in Logan's hands |
| Quilt | 2.10 to 2.12, over Logan's LEFT arm; on the ground by 2.14 |
| Beans | over the yard from 2.6; swept by scene 3, one left on his cheek |
| Poster | rolled, 铁兰 3.7; 白师父 holds it up 3.15; on the wall from then on |
| The phone on the board | 丝雨's, face up, screen readable from Logan's side; in her LEFT hand from 6.8, pencil in the RIGHT |
| Contract with the pencil deal | 6.9 to 6.15 on the counter |
| Glasses | on the board from 6.11; 丝雨 wears them in 7; on a low wooden table by the sacks in 8 |
| His brown jacket | 丝雨 brings it in 8.8 and holds it to the end |

## Voices
`cast.json`, tests in `voice_test/`. New: 铁妈. 丝雨 speaks English in 6.8 and 6.9 with the key `siEN`. Logan's mother has her Episode 4 voice, key `mom`, through the phone filter. Checked by transcription and pitch; nobody has listened.

## Spend
Sheets 7 calls, US$0.45 (`spend.log`); fight candidates 16 calls, US$1.31 (`cand/spend.log`). Together US$1.76.
