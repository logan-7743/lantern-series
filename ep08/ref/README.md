# Episode 8 《天台》: shared references and continuity

For all nine scene builders. Read the whole file before drawing. The script is `ep08-script.md`. Where this file settles something the script says two ways, it says so under "Settled"; follow it and mention it in your review. Anywhere else the script wins. Paths are relative to `lantern-series/` unless they start with `ref/` (= `ep08/ref/`).

**The eight mistakes this episode invites**
1. Glasses, HUD or status corner on **Logan in scene 2, scene 3 rows 1 to 4, or scene 8**. In scene 1 they sit in a bowl of rice from row 9. From scene 6 row 13 丝雨 holds them.
2. The wrong side. The taped rib is **HIS RIGHT**. The good hand is **HIS LEFT**. 石脸 hits with **HIS LEFT**.
3. The wrong stance from 6.7 on: Logan stands **RIGHT foot in front**. 石脸 stands LEFT foot in front.
4. A chest turned flat to the camera in a fight drawing: then the model swaps the arms. See "The fight camera".
5. Words, numbers, faces on posters or writing on the bedsheet drawn by the image model. All of it is `ui8.py`.
6. 石脸 speaking, frowning, smiling, or with a tattoo, a scar, a beard or a flag. His face moves once, in 7.6. He resembles nobody real: attach only `stoneface.png`.
7. All three dummies standing after they are broken. See "Dummies".
8. A door in the doorway. There is no door. The door is the table.

## Reference drawings

### New
| File | What it is | Use, and small faults not to copy |
|---|---|---|
| `set_roof_day.png` | the roof in early sun: three dummies far LEFT, washing lines, empty floor, water tank with bucket, stairwell hut far RIGHT with a blank poster panel and the empty doorway, door-table with a brass knob in front | scenes 1 to 4, 9. The stairs inside the doorway look as if they go up: keep the inside dark. No text on it |
| `set_roof_night.png` | the same picture, same pixels, night, string bulbs on | 3.14 to 3.17, 5 (late), 6, 7, 8. Sunset (scene 5, 9.8) is a colour grade of the day picture |
| `stoneface.png` | 石脸: long grey coat and black slip-ons / fight kit, light-grey open-finger gloves, barefoot / face | 5.14 to 7.8. Name the figure you want |
| `dama.png` | 大妈: red-brown perm, blue peony jacket, purple oversleeves | 3.11, 4.15, 5.5 to 5.8, 7.5. The rolled pillowcase she holds looks like a bottle: ask for "a wet, twisted floral pillowcase" |
| `manager.png` | 品牌经理: shiny blue suit, gold tie, silver case, BLANK white tube | scene 2 rows 9 to 17. Label: `ui8.tube_label()` |
| `rider.png` | 外卖小哥, yellow helmet, phone; 小孩 in a green jumper and red boots | 5.2 to 5.4 |
| `logan_roof.png` | fight kit WITH glasses, sunburn, white tape round the ribs | scenes 5 to 7, for the kit. The middle figure stands LEFT foot forward: do not copy its feet. The red band hardly shows and no gold barrel is visible: ask for both |
| `ui8_demo.jpg` | every shared graphic | look here before writing any graphic |

### Copied from earlier episodes
| File | Use |
|---|---|
| `lantern_glasses.png` | attach whenever the glasses are in the picture |
| `logan_hoodie.png` | scenes 1, 3, 8. It has the glasses ON |
| `logan_ep05.png` | everyday outfit, glasses on: scene 4 rows 9 to 16, scene 9 |
| `logan_ep06_noglasses.png` | everyday outfit, no glasses: scene 2, scene 4 rows 1 to 8. It has a slap mark: say "NO slap mark on the cheek" |
| `logan_fight.png` | training outfit, no glasses: 6.13 (after they fly) to 7.17 |
| `siyu_ring.png`, `siyu_phone.png`, `siyu_cage.png` | one of them in every drawing of 丝雨. In `siyu_cage.png` ignore what she holds |
| `baishifu.png` | every drawing of 白师父. ONE chopstick through the topknot, a knee brace on each knee |
| `luye.png` | 陆野 in the white and mint tracksuit |
| `leizong.png`, `prev_lei_popcorn_ep01.png` | 雷总; the popcorn bucket for 2.3 |
| `spies.png` | 瘦哥 is the TALL one with round glasses. 胖哥 is not in this episode |
| `prev_stairs_ep07.png` | 白师父 on the stairs, for the look of the staircase |
| `set_corridor.png` | the building inside: concrete, one bulb. For 5.2 (queue down the stairs), 7.8 |

Character wording to paste into prompts: `scripts/wording.json` (LOGAN, SIYU, BAI, LEI, DUO, style) and `scripts/mkjobs.py` (STONE, DAMA, MGR, RIDER, KID, ROOF). `start_scene.sh` already loads `wording.json` in your `mkjobsN.py`. Never send a photo of a real person to the image service.

### Which sheets for which rows
| Rows | Attach |
|---|---|
| 1.1 to 1.13 | `logan_hoodie` + a roof set. No glasses on his face at any point: "he is NOT wearing glasses"; he is soaked from row 3 |
| 2.x | `logan_ep06_noglasses`, "no slap mark, badly SUNBURNT nose and forehead"; row 12 on: a thick white stripe of cream across nose and forehead |
| 3.1 to 3.4 | `logan_hoodie`, "NOT wearing glasses", sunburn |
| 3.5 to 3.17 | `logan_hoodie` + `lantern_glasses`, sunburn |
| 4.1 to 4.8 | `logan_ep06_noglasses`, no slap mark, sunburn; the glasses are in his jacket pocket |
| 4.9 to 4.16 | `logan_ep05` + `lantern_glasses`, sunburn |
| 5.x, 6.1 to 6.12 | `logan_roof` + `lantern_glasses`; two people: the chosen drawing in `cand/` |
| 6.13 to 7.17 | `logan_fight`, no glasses, right arm hanging or clamped to the rib |
| 8.x | `logan_hoodie`, "NOT wearing glasses", sunburn fading |
| 9.x | `logan_ep05` + `lantern_glasses`, faint sunburn |
| 陆野 4.9 to 4.15 | `luye` + "a plain white hood up, dark sunglasses" (the sheet has no hood) |
| 陆野 6.2 to 6.4 | `cand/refs/luye.png`: jacket off, black tank top, mint trousers, white trainers, bare hands |

## Logan by row, by his own body side

| | 1 | 2 | 3.1 to 3.4 | 3.5 to 3.17 | 4.1 to 4.8 | 4.9 to 4.16 | 5, 6.1 to 6.5 | 6.6 to 6.12 | 6.13 to 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Outfit | hoodie | everyday | hoodie | hoodie | everyday | everyday | training | training | training | hoodie | everyday |
| Glasses | off, in rice from 9 | off | off | **on** | off | **on** | **on** | on, tied with the red band | off | off | **on** |
| Sunburn | no | yes | yes | yes | yes | yes | yes | yes | yes | fading | faint |
| HIS RIGHT rib | taped, under the shirt | same | same | same | same | same | tape shows when the shirt lifts | same | hit; right arm will not lift | clamped | careful |

- **Mirror check.** Facing us, HIS RIGHT is the viewer's LEFT: gold barrel of the glasses and tape on the viewer's left.
- His right elbow stays close to the ribs in every scene. When both arms go up (4.2), the RIGHT one comes down at once.
- No tissue in the nose, no lump, no red nose: only the sunburn.
- 3.12: it is his LEFT fist that stops in front of 大妈's nose. 8.1: he sweeps with his LEFT hand.
- Glasses: thin dark-grey frames, ONE ribbed gold barrel on the wearer's RIGHT temple arm.

**丝雨's hair.** Up in a ponytail with a thin plain RED elastic band from scene 5 row 1 to 6.5, so that it can come down in 6.6. From 6.6 to the end of scene 7 her hair is loose and the red band is on Logan's glasses (6.6 to 6.13), then in her fist with them. Scenes 8 and 9: as in her sheet.

**石脸.** Arrives in the long coat and black slip-ons (5.14). 6.1: the coat drops, he is barefoot; coat and shoes on the ground by the hut. He runs off barefoot in 7.8 and one big black slip-on is left in the doorway.

## Points of view
| Whose | Rows | Look |
|---|---|---|
| Logan with glasses | 3.5; 4.10; 6.8, 6.12; 9.11 | sharp, gold HUD, `ui8.status_layer` |
| Logan without | 1.1 | sharp face upside down in the middle, soft edges. No HUD |
| 丝雨 | 9.6 | plain. She wears no glasses: the numbers are marker on the door |

There is no HUD on anybody's face in scenes 1, 2, 7 and 8. The bedsheet screen is what everyone else sees.

## Exact on-screen strings
All in `scripts/ui8.py`. Use its dictionaries, do not retype: `CARDS['4.3']` (every teaching card), `SHEET['5.14']` (every bedsheet picture), `MSG['9.11']` (phone messages), and the paper functions. The heavy font has NO `¥` glyph and it fails silently: use the mark `'Y'`. Colon, dot, arrow, tick and cross are shapes too.

| Row | String |
|---|---|
| 1.6 | `《灯的视角》 · 播放 4100万`; a gold ghost kicks and 0.3 s later 陆野 kicks there, three times (his Episode 7 drawings, `ep07/scene4/gen/`) |
| 1.7 | `每一脚它都提前知道？？` / `这不是特效？？` / `老外有点东西` / `硬哥！！！` |
| 1.13 | `未接来电 37`; marker on the door `钱够：0天 · 签证：40天`; title `第8集：《天台》` |
| 2.6, 4.8 | `ui8.clients_screen`: twelve 签, twelve 后天; then backwards, 铁拳健身 (雷总) last, `先暂停。对不起，兄弟。` |
| 2.10 | tube `铁枪牌 壮阳霜` |
| 2.11 | `代言费 ¥200,000` |
| 2.18 | `星光传媒：刘小姐，我们想签您。只签您一个人。` |
| 3.5 | HUD `木人 · 预测：不动 · 100%` |
| 4.1 | card `星期四 · 早上` |
| 4.2 | headline `【硬哥踢馆是假赛】` |
| 4.4 | red over the video `他们是朋友。他们分钱。` |
| 4.8 | door `钱够：0天` |
| 4.10 | HUD `找到证据`; phone `Rex · 打断点什么。直播。` |
| 5.1 | `不信？上来。天台，没有门。来打硬哥。不要钱。` |
| 5.2 / 5.9 / 6.16 / 7.4 | `直播中 · 在线 300万` / `410万` / `500万` / `520万` |
| 5.9 | `总不能都收钱了吧？！` / `灯是真的` / `大妈无敌` / `我明天请假去打他` |
| 5.11 | corner `钱够：0天 → 100天 · 签证：39天` |
| 5.13 | `地址：天台（没有门）` |
| 5.14 | paper `088`; sheet, red |
| 6.12 | HUD `右边肋骨`, red |
| 7.15 | `白师父一路走好`, frozen, candles |
| 8.2 | `星光传媒 · 签约合同 · 五年 · 每月 ¥50,000 · 只签一人：刘丝雨` |
| 8.4 | `真的听懂：7 → 8` (`ui8.counter_layer`, no status corner) |
| 8.5 on | the ticket of Episode 7: `ui8.ticket_paper()` |
| 9.4 | candle sign `十块一根` |
| 9.5 | `他活着。`; top comment `AI做的吧。`, 80万 likes |
| 9.6 | door `钱够：99天 · 签证：38天` |
| 9.7 | `假的。我看出来了。没说。——瘦哥` |
| 9.11 | message; corner `签证：38天 → 10天` |
| 9.14 | `铁兰：缺一个陪练。包住。有地址。敢来吗？` |
| 9.17 | gold words, `未完待续……`, `第9集：《陪练》` |

**Counters.** 钱够: 0 all Wednesday, 0 until 5.11, 100 to the end of scene 8, 99 on Friday. 签证: 40 Wednesday, 39 Thursday, 38 Friday, then 10. A number changes only in the row that says so.

## Settled: where the script says two things

| Subject | Conflict | Do this |
|---|---|---|
| Logan's glasses, scene 4 | header "on from row 9"; Continuity "on Logan from then on" (from 3.5) | off in rows 1 to 8, in his jacket pocket; he puts them on in row 9, as the row says |
| The status corner in 5.11 | the crowd sees the number spin | it is a show graphic on a neutral shot here, because Logan wears the glasses |
| The slip in 6.10 | the row: he slips OUTSIDE the jab. "The fight" 2: the jab passes the outside of his head | the drawing shows the jab passing behind him, over his RIGHT shoulder, with his head to the INSIDE. That is a real way to land a straight left, and it is the version that reads. Draw the slip just before it the same way |
| "The three ★ rows" of scene 6 | the fight list has four positions | three in scene 6 (rows 4, 10, 13), the fourth is scene 7 rows 1 to 3 |
| Which dummy | 3.3: the LEFT loses an arm. 6.5: the MIDDLE is snapped. 7.3: the RIGHT bursts "into a thousand pieces". 9.7: "the broken RIGHT dummy, whose arm somebody has glued back on" | see "Dummies" |
| 雷总 | "雷总's ten gyms" and "twelve clients" | one client with ten gyms, row 1 of the list; eleven other names |
| 雷总's company | Episode 1: 铁拳健身, two hundred gyms | he signs ten of them. No number of gyms on screen except `十家店` on the contract |
| 小孩 | listed as a character, in no row | one small figure in the queue in 5.2, on the shoulders or by the hand. No line, no close shot |
| 5.4 "nobody is there" | he slips left or right? | Logan slips to HIS LEFT, away from the rib |
| 陆野's hood | "hood up", no hood on his sheet | plain white hood on the same jacket. He takes the jacket off in 6.3 |
| The camera in the fight | the day set has the dummies LEFT, the hut RIGHT | reversed, see below |
| Hits | the script allows contact peaks | no effect louder than the voices (`BRIEF.md`) |
| 6.11 | one drop of blood | code only: `ui7.blood()` with a very short length, below HIS lip; off for Bilibili. No drawing contains blood |
| 7.1 the gap | "for anyone who pauses" | it is in the drawing, a thin dark line between glove and neck. Do not cover it with the impact flash in the last two frames of the shot |

## Dummies
LEFT, MIDDLE, RIGHT as seen in `set_roof_day.png`.

| From | LEFT (balsa) | MIDDLE (real) | RIGHT (balsa) |
|---|---|---|---|
| 1.1 | whole | whole | whole |
| 3.3 | one arm off, lying at its foot | whole | whole |
| 6.5 | same | snapped at shin height, the top on the ground | whole |
| 7.3 | same | same | burst; only the base and a stump are left |
| 8.1 | same | same | Logan sweeps the bits |
| 9.7 | same | same | base and stump, half rebuilt with string and glue, ONE arm glued on crooked; the note is on it |

## The fight camera
From 6.1 to 7.3 the fight is seen from the other side of the roof: parapet, night city and string bulbs behind, water tank at the LEFT edge if at all, dummies to the RIGHT. Never the hut, the doorway or the door-table behind the fighters. Between this side and the day side put a face, the red sheet or an insert.

- **石脸 on the viewer's LEFT, facing right. The other man on the viewer's RIGHT, facing left.** All of scene 6 and 7.1.
- 石脸's chest is half toward us, so his LEFT arm is the one farther from us, on the viewer's right side of his body. His RIGHT glove stays at his chin.
- 陆野 and Logan with chest half toward us: their RIGHT arm and RIGHT flank are on the viewer's left, next to 石脸. That is why the hook can be seen landing.
- In the counter Logan's BACK is toward us: then the arm nearest us is his LEFT.
- In every order name arms and feet by the viewer's side as well as by the body side, and say the count: "exactly two men, four arms, four legs". Say "in profile, chests NOT turned to the camera" only for the counter.
- The limb table for the four ★ positions is in `cand/README.md`.

**6.8, the three misses.** His view, so no Logan: only 石脸 and his gold ghost, 0.3 s ahead. (a) ghost jab, LEFT glove, straight at the lens, then real; the view slides to the left. (b) the same with the RIGHT glove; slides to the right. (c) ghost LEFT hook, wide; the view drops under it. Two drawings of 石脸 and code can carry it.
**6.7.** Feet insert: his RIGHT foot steps past the LEFT and plants in front.
**6.14.** One knee down, LEFT hand on the ground, RIGHT elbow on the rib; the LEFT foot is the one he tries to put under himself.
**7.2.** Both of 白师父's feet off the ground. **7.3.** Seen from straight above, arms and legs in a star.

## Props and who has them
| Prop | Where |
|---|---|
| Bucket | under the tank tap; over Logan's head 1.3 and 2.17 |
| Bowl of rice with the glasses | on the door 1.9 to 3.5 |
| 丝雨's phone | her hand; on a clamp tripod in scenes 5 to 7 |
| 雷总's contract, envelope | 5.11 to 5.13, then the door; again 9.12 |
| The ¥200,000 contract | on the door 2.17 to 4.15 |
| The two papers of scene 8 | hers by her bag; his ticket in the front pocket of the hoodie |
| 包子 | 陆野 4.9 to 4.12; again 6.3, handed to Logan |
| Pillowcase, floral | the line; 大妈 3.11, 5.8; 丝雨 7.14, wet |
| Thermos | 白师父, on its strap |
| 瘦哥's cap | on his head; on his chest 7.7 |

## Shared code: `scripts/ui8.py`
`status_layer` · `counter_layer` · `hud_layer` · `door_marker` · `sheet_screen(**SHEET[..])` + `on_cloth` · `live_layer` · `comments_layer` · `farewell_screen` · `clients_screen` · `message(row)` / `phone` · `missed_layer` · `contract_paper('cream'|'star'|'lei')` · `ticket_paper` · `street_poster` · `number_paper` · `pencil_note` · `tube_label` · `poster_paper` · `card_layer(**CARDS[..])`. `ui7.py` is copied beside it for `blood()`.

- `on_paper(plate, picture, quad)` prints on a drawn paper or panel and keeps its light. `stroke=True` for the marker on the door: planks and knob stay.
- `on_cloth(plate, picture, quad, person=mask)` makes the sheet a screen. The two sheets in the set drawing are small and narrow: for scene 5 order one drawing with ONE wide white sheet hung flat across both poles, and measure its corners.
- Quads for the two set drawings are at the top of the file (`POSTER_QUAD`, `DOOR_QUAD`, `SHEET_QUAD`, `DOORWAY`). Measure again on every other drawing.
- The poster must be on the hut wall whenever that wall is in the picture.

## Scene 4 row 4: Rex's edit is made of finished Episode 7 film
Take frames from the `.clean.mp4` files, inside a phone frame, no new drawings: `ep07/scene3/scene3.clean.mp4` at 16.7 s (打赏，一人一半) and 47.7 s (朋友嘛), `ep07/scene6/scene6.clean.mp4` at 9.4 s (folding the arm back) and 39.5 s (the foot stops). The two lines are the original recordings in `ep07/scene3/audio/`. 4.10 is `ep07/scene3/gen/ins_phone.png`.

## Voices
`cast.json`. New: 品牌经理, 大妈, 外卖小哥, and 雷总 as in Episode 1. Test files in `voice_test/`. Checked by transcription and pitch; nobody has listened. In 硬哥 for 品牌经理 write `硬，哥！` in the voice text.

## Spend
Sheets 7 calls, US$0.45 (`spend.log`); fight candidates 21 calls, US$1.64 (`cand/spend.log`).
