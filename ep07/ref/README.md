# Episode 7 《踢馆》: shared references and continuity

For all eight scene builders. Read the whole file before drawing. The script is `ep07-script.md`. Where this file settles something the script says two ways, it says so under "Settled"; follow it and mention it in your review. Anywhere else the script wins. Paths are relative to `lantern-series/` unless they start with `ref/` (= `ep07/ref/`).

**The seven mistakes this episode invites**
1. HUD, ping, status corner or glasses on **Logan** between scene 3 row 14 and scene 7 row 5. 丝雨 has them. His view is a bare blur.
2. The wrong side: the cracked rib is **HIS RIGHT**, the bleeding nostril **HIS LEFT**, 陆野's big leg **HIS LEFT**.
3. The planted hand and the planted foot on the same side in scene 6. It is RIGHT hand, LEFT foot.
4. Blood drawn by the image model. Every drawing has a red nose at most. Blood is code, so it can be switched off.
5. Ropes, screens, numbers or words drawn by the image model.
6. A 3:2 fight drawing cropped to 16:9, so that a foot or a head goes. Widen the sides.
7. Capitals sent to a voice.

## Reference drawings

### New
| File | What it is | Use |
|---|---|---|
| `luye_fight.png` | 陆野 in fight kit: bare chest, white shorts with mint trim, white gloves, barefoot | 3.11 to the end of scene 7 |
| `logan_fight.png` | Logan in training kit, NO glasses: clean; hurt with the right elbow on the ribs; close-up with a red nose | 3.14 to 7.18. Name the figure you want |
| `logan_hoodie.png` | Logan in the black hoodie, glasses on, clean face | scenes 2, 3 rows 1 to 10, 8 |
| `frontdesk.png` | 前台 | scene 2 |
| `set_gym.png` | the gym from the entrance: white counter LEFT, mint sofa RIGHT, ring at the back with the big dark screen behind | scenes 2, 3 |
| `set_ring.png` | from on the canvas: dark screen behind the far ropes | scenes 3 to 7 |
| `set_corridor.png` | grey door with a new lock left of centre, bulb above, suitcase, backpack and folding chair right of the door, stairs UP far right | scene 8 |

### Copied or cut from earlier episodes
| File | Use |
|---|---|
| `lantern_glasses.png` | attach whenever the glasses are in the picture, on anyone |
| `logan_ep05.png`, `logan_sheet_ep01.png` | everyday outfit, scene 1 |
| `logan_ep06_noglasses.png` | scene 1 rows 9 to 15 (no glasses). It has a slap mark: say "NO slap mark on the cheek" |
| `logan_training_ep01.png` | second reference for the training kit WITH glasses, 3.11 to 3.13 |
| `siyu_ring.png`, `siyu_cage.png`, `siyu_phone.png` | one of them in every drawing of 丝雨. In `siyu_cage.png` ignore what she holds |
| `baishifu.png` | every drawing of 白师父 |
| `luye.png` | 陆野 in the white and mint tracksuit, scenes 2, 3 rows 1 to 10 |
| `assistant.png` | the assistant in the black bucket hat, with the two broken lights. Sunset light: ask for neutral white light |
| `attendant.png`, `set_train.png` | scene 1. The set is NIGHT and empty: ask for grey morning light and a packed carriage |
| `props_ep05.png`, `props.png` | broken ring light (3.3); chopstick |
| `chair_ep04.png`, `cap_ep02.png` | the desk chair and the grey cap, scene 8 |

### Drawings to reuse
| File | For |
|---|---|
| `prev_trolley_ep06.png`, `prev_stance_ep06.png` | scene 1 rows 2 to 5: trolley design and last night's stance |
| `prev_brow_raised_ep06.png`, `prev_brow_ep06.png` | 2.12: frame out the sky and take out the orange in code |
| `prev_beam_ep06.png` | 5.3, a quarter of a second |
| `prev_kick_ep05.png` | 6.11: the composition to echo |
| `prev_sweep_ep06.png` | 5.21: framing of the feet insert |

`ui7_demo.jpg` shows the shared graphics. The character wording is in `scripts/mkjobs.py` (`LUYE_KIT`, `LOGAN_KIT`, `HOODIE`, `DESK`, `GYM`) and `prompts/`. Copy it.

### Which sheets for which rows
| Rows | Attach |
|---|---|
| 1.1 to 1.8 | `logan_ep05` + `lantern_glasses`; "small red walnut-sized lump in the centre of the forehead, no slap mark" |
| 1.9 to 1.15 | `logan_ep06_noglasses`; lump yes, slap mark no |
| 2.x, 3.1 to 3.10 | `logan_hoodie` + `lantern_glasses` |
| 3.11 to 3.13 | `logan_fight` (first figure) + `lantern_glasses`; "he IS wearing the glasses" |
| 3.14 to 4.2 | `logan_fight`, first figure |
| 4.3 to 4.14 | `logan_fight`; clean body, red nose |
| 4.15 to 7.5 | `logan_fight`, middle and close-up; right elbow on the ribs when that arm is free |
| 7.6 to 7.18 | `logan_fight` + `lantern_glasses`; glasses ON, red nose, gloves on |
| 8.x | `logan_hoodie` + `lantern_glasses`; add red nose, a small twist of CLEAN WHITE tissue in HIS LEFT nostril, right elbow on the ribs |
| 丝雨, 3.14 to 7.5 | `siyu_ring` + `lantern_glasses`; glasses on her, a little too big |
| Two fighters | chosen drawing in `ep07/cand/` or `luye_fight` + `logan_fight`; `cand/refs/refs_fighters.png` has both in one picture |

Never send a photo of a real person to the image service.

## Logan by row, by his own body side

| | 1 | 2, 3.1 to 3.10 | 3.11 to 3.13 | 3.14 to 4.2 | 4.3 to 4.7 | 4.8 to 4.14 | 4.15 to 7.5 | 7.6 to 7.18 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| Outfit | everyday | hoodie, sweatpants in socks | training, barefoot, black gloves | training | training | training | training | training | hoodie |
| Glasses | on to row 8, off from 9 | on | on; off in row 14 | none | none | none | none | on | on |
| Lump | yes | no | no | no | no | no | no | no | no |
| Nose | clean | clean | clean | clean | red | red + blood (code) | red + blood (code), smear by 7 | red + smear (code) | red, tissue |
| HIS RIGHT low ribs | fine | fine | fine | fine | fine | fine | cracked | cracked | cracked |

- **Mirror check.** Facing us, HIS RIGHT is the viewer's LEFT: gold barrel and rib on the viewer's left, bleeding nostril on the viewer's right.
- The rib never shows as a wound: no bruise, no blood. It shows as the elbow.
- His right shoulder is healed. Eyes grey-blue. Without glasses he squints.
- Glasses: thin dark-grey frames, ONE ribbed gold barrel on the wearer's RIGHT temple arm, nothing on the left arm. Small tooth marks on the tip of the LEFT arm (老六, Episode 6); show them only in the two handover inserts.

## Points of view
| Whose | Rows | Look |
|---|---|---|
| Logan with glasses | 1.5; 1.8 first half; 2.2, 2.13, 2.14, 2.15, 2.17; 3.5; 7.6, 7.10, 7.15; 8.8 | sharp, gold HUD, status corner |
| Logan without | 1.8 second half, 1.9; 3.18; 4.2; 5.12 | whole frame in one even blur (Gaussian, sigma about 28 px at 1920). No HUD, no corner, no ping. Captions, cards and the clock chip stay sharp. In 5.12 陆野's face in the middle is completely sharp |
| 丝雨 with glasses | 3.14, 3.15; 4.4, 4.9, 4.14, 4.17; 5.3, 5.6, 5.17; 6.2, 6.9, 6.13 | sharp, gold HUD, status corner `钱够：0天 · 签证：41天` |

Blur the finished sharp plate in code; do not ask the model for blur. In 3.18 the forty lights are forty soft white moons and 陆野 is one silver smear.

## Exact on-screen strings (all drawn in code)

Full-width colon; draw `·` and `●` as shapes. Check that `¥ − × → ✓ ✗ ≠` exist in the font. Teaching cards: characters, pinyin, English, as in the script row.

**Status corner.** 1.5 `钱够：1天 · 签证：42天`. 2.2 ticks `钱够：1天 → 0天 · 签证：41天`; the zero blinks twice. Everywhere after, on whoever wears them: `钱够：0天 · 签证：41天`.

**Scene 1**
- Row 2 card `星期一 · 早上 · 还在火车上`
- Row 4 card `收不了 shōu bu liǎo = can't pull them in`
- Row 5 HUD `老师父 ×1 · 非卖品`
- Row 14 card `赢 yíng = to win ✓` / `硬 yìng = hard (yes, that) ✗`. Bilibili: `赢 yíng = to win ✓` / `鹰 yīng = eagle ✗`
- Row 15 card `站 zhàn = to stand · 战 zhàn = to fight`, under it `the same sound`; title `第7集：《踢馆》`

**Scene 2**
- Row 1 card `星期二 · 晚上 7:30`; sign `野 · 拳馆`
- Row 6 card `踢馆 tīguǎn = to challenge a gym ✓` / `提款 tíkuǎn = to withdraw cash ✗`
- Row 7 ticket `踢馆 · 003号 · 前面还有2位`
- Row 11 card `白 bái = white; a surname` / `白干 bái gàn = to work for nothing`
- Row 13 HUD `翻译中…… 12%`
- Row 14 form `体重：78公斤 · 师父：白（白干的白） · 签名：安守仁`; counters `假装听懂: 6 → 7`, under it `真的听懂: 5`; then HUD `断胳膊断腿 = broken arms, broken legs`. Bilibili HUD `受伤 = injured`
- Row 15 HUD `人 ×9 · 镜头 ×40 · 在训练：0`
- Row 16 card `表情 biǎoqíng = facial expression`
- Row 17 HUD `发音：正确 ✓`; card `打断 dǎduàn = to interrupt`
- Row 18 phone `Rex · 下周不是切磋。打断点什么。直播。 · 合同第9条。`, under it, small and grey, `已读 · 未回复`. English caption: "Next week isn't sparring. BREAK something. Live."

**Scene 3**
- Row 1 wall `直播中 · 在线 210万`, comments climbing (yours to write; short, no names of real people)
- Row 3 card `算 suàn = to count as`
- Row 5 phone and HUD `Rex · 下周不是切磋。打断点什么。直播。`; then line by line `Not sparring next week.` / `INTERRUPT something.` / `Live.`
- Row 10 card `扛 káng = to carry; to take punishment`
- Row 14 HUD `新用户：刘丝雨 · 你好！`
- Row 15 HUD `上一位用户：安守仁 · 听建议：12%`
- Row 18 clock `3:00`

**Scene 4**
- Row 1 wall clock `2:58`
- Row 4 HUD `下一招：低扫腿 · 0.5秒`
- Row 6 counters `假装听懂: 7`, under it `真的听懂: 5 → 6`
- Row 8 clock `2:31`
- Row 9 HUD `他在听你 · 预测：？？`
- Row 11 wall `耳光哥顶住！` / `教练是对面派来的吧` / `铁兰花：右手太低。`, `在线 260万`
- Row 12 clock `1:58`
- Row 13 wall `老板 送出 火箭 ×1 · 留言：第9条`
- Row 17 wall `1`, `2`, `3`, clock `1:41`; HUD `右边 · 肋骨 ×1 · 裂了`
- Row 18 wall `4`, `5`; card `扔毛巾 rēng máojīn = to throw in the towel`
- Row 20 wall `8`, then clock `1:31`

**Scene 5**
- Row 3 HUD `高扫腿 · 0.4秒`; row 6 HUD `上面 · 左拳 · 0.4秒`
- Row 5 wall `哪有地图？？` / `主播在导航吗`
- Row 9 card `地图 = 低头 duck · 面 = 上面 above · 胸毛 = 抱住 get chest to chest`; under it in HUD red `灯：无法翻译`
- Row 10 clock `0:58`
- Row 11 wall `他们在跳舞？` / `老板：打。`
- Row 14 card `ui7.daduan_card()`; counter `真的听懂: 6 → 7`. Caption `哦，靠`; Bilibili `哦，不`
- Row 17 HUD `抱腿`, blinking
- Row 19 card `抱腿 bào tuǐ = grab the leg ✓` / `退 tuì = retreat ✗`, under it `第1集`
- Row 21 clock `0:21`
- Viewers, if shown: `在线 300万`

**Scene 6**
- Row 1 card `浮固 fúgù / Knee on Belly`
- Row 2 HUD `建议：十字固 · 成功率 94%`
- Clock: row 3 `0:16`, row 5 `0:13`, row 6 `0:09`, row 11 `0:04`, row 12 `0:04` `0:03` `0:02`, row 14 `0:00`
- Row 5 card `才 cái = only then`
- Row 7 wall `老板 送出 金腰带 ×1 · 留言：第9条。现在。`, `在线 360万`
- Row 9 HUD `下一招：踢右臂 · 0.3秒 · 100%`; row 13 `100%` breaks up into `预测：？？？`
- Row 16 card `又 yòu = again · 也 yě = too, either`
- Row 18 wall: empty one full second, then `？？？？？` floor to ceiling, then `建议改名：硬哥`. Bilibili `建议改名：鹰哥`

**Scene 7**
- Row 1 phone `来电 · 老板`; wall `直播中`. Row 3 `通话结束`
- Row 4 card `ui7.daduan_card(second=1, tick=True)`
- Row 5 mail `GFC · 通知 · 陆野 · 违反合同第9条 · 解约 · 立即生效`; card `解约 jiěyuē = to cancel a contract`
- Row 6 HUD `陆野 · GFC 雏量级` with a line through it, then `预测：？？？`
- Row 8 card `没人要 (第4集)`
- Row 10 HUD `客户：1 · 试用 · ¥0`
- Row 11 phone `打赏 ¥54,400 · 平台 −¥27,200 · 陆野 ¥13,600 · 我们 ¥13,600 · 还债 −¥13,600 · 剩下 ¥0`
- Row 13 card `增长 zēngzhǎng = growth (startup word for "no money")`
- Row 15 HUD `破防 = 防守被打破`; card `破防 pòfáng = your guard is broken; online: it got to me, I nearly cried`

**Scene 8**
- Row 1 card `星期二 · 夜里 11:40`
- Row 2 notice `【R.C.物业】 租约第9条：只能住一个人 · 实住：两人（一人站着睡） · 已换锁 · 祝您生活愉快`; pencil `椅子太响，修好了。——瘦哥`; card `换锁 huàn suǒ = to change the lock`
- Row 4a phone `来电 · 老板`. Caption `这王八蛋`; Bilibili `这家伙`
- Row 6 envelope `GFC`
- Row 8 ticket `新海 → 爱荷华 · 单程 · 头等舱 · 星期五 · 乘客：安守仁 · 已付款`; HUD `还有3天`; card `单程 dānchéng = one way · 头等舱 tóuděngcāng = first class`
- Row 9 messages `妈妈: How's the horse? Did you eat?` and his `He's good. I'm good.`
- Row 14 end card: gold words, then `未完待续…… 第8集：《天台》`

## Settled: where the script says two things

| Subject | Conflict | Do this |
|---|---|---|
| Logan's glasses, 3.11 to 3.13 | outfit table: off from row 11; the glasses table and scene header: on him to row 13 | ON with the training kit in rows 11 to 13; he hands them over in row 14 |
| Length against the clock | "played time longer than the clock in scene 6 only", but scene 5 plays 75 s for 70 clock seconds and scene 4 78 s for 89 | show the script's value at each listed row. Inside a held shot the clock runs in real time; it may jump only on a cut; never backward. Leave it out of frame in 5.12 to 5.16. In scene 6 rows 11 to 14 the last seconds are stretched |
| The bell | end of 3.18 and again 4.1 | struck ONCE, at the end of scene 3. Scene 4 opens on its ring-out and the drums, clock 2:58 |
| 丝雨's phone | "at the ring apron from scene 2 row 1", but row 1 is in the street | in her hand on its clamp tripod to 2.16; on the apron from 2.17 to 7.14. The insert in 7.11 is that phone's screen |
| Viewers | table: 210 at the bell, 360 at the end | 210万 scene 3; 260万 4.11; 300万 scene 5; 360万 from 6.7 |
| 白师父's newspaper | listed for scene 1 only, but over his face in 6.19 | rolled in his jacket pocket in scenes 2 to 6; let it be seen once in scene 3 or 4 |
| The gym | Episode 6 showed it dark with a black apron | the new white and mint set wins |
| Counters while 丝雨 has the glasses (4.6, 5.14) | could look like Logan's HUD | they are show graphics, on neutral shots, never on a POV |
| Rex's message, 3.5 | no clause 9, unlike 2.18 | as written: the HUD leaves it out |
| Nose in the injury table | one row for red nose and blood | red nose drawn, all blood by `ui7.blood()` |
| Hits | the script lets a hit peak above the voices for a tenth of a second | no: at or under the voices (see `BRIEF.md`, Sound) |
| Tissue, scene 8 | drawn, but the Bilibili version has no blood | drawn clean white; a red tint in code for the full cut only |
| 4.19 | no picture given | hold 白师父's side of the row 18 framing; only his eyes move to Logan |
| 6.17 "his one good arm" | not named | LEFT arm up, right elbow on the rib |

## Who stands where

**Main fight camera** (as `set_ring.png`, dark screen behind): Logan LEFT, orthodox (left foot forward), facing right. 陆野 RIGHT, southpaw (right foot forward), facing left. We see **Logan's right side**, where the rib is, and 陆野's left, where the big leg is. 丝雨 and 白师父 are at Logan's corner, off frame LEFT.

**Camera on the other side of the ring** (Logan on the viewer's RIGHT, ring lights behind, no screen): 4.5 the check, 4.12 second hit (outside of his left thigh), and 5.19 if single leg D is chosen. Put a HUD shot, a face or an insert between the two sides, or it looks as if they swapped places.

Heights: Logan 178 cm, 陆野 168 cm. Logan has to sink to get his head under 陆野's chin.

Fight background: dark screen, white canvas, a few blurred ring lights. Frame below the top rope. A rope that must be in shot is a straight line in code.

**Gym.** `set_gym.png` has a tablet-like ticket machine; its screen stays dark and the paper ticket is an insert. It shows no entrance door: 2.1 is its own small drawing. About 13 lights are painted; the forty are carried by the HUD and by white discs in code. Members appear in two shots only (2.15, 2.16), each alone and apart.

**Corridor.** Do not redraw the set for every shot. The cap and envelope are not on it: attach `cap_ep02.png`. The notice, the pencil line, the ticket and the envelope's letters are code.

## Limb by limb: the contact shots

Say the count in every order: "exactly two people, four arms, four legs", or for one man "two arms, two legs". Black gloves are Logan's, white gloves are 陆野's: the quickest way to find a swapped hand.

**4.3 Jabs.** Profile. 陆野's RIGHT glove, arm straight, on Logan's nose; his LEFT glove at his own chin. Logan's head back, chin up, both gloves too low. Contact is an impact frame; draw just before and just after.

**4.5 Check.** Other side of the ring. Logan stands on his RIGHT leg. LEFT knee at hip height, turned out about 45 degrees, shin upright, foot flexed. 陆野's RIGHT shin meets it just below the knee. Logan's gloves at eye level, chin down. 陆野 stands on his LEFT leg.

**4.8.** 陆野's RIGHT glove twitches forward (feint). Logan's LEFT forearm goes out. 陆野's LEFT fist comes straight down the middle. Blood from here, code only.

**4.12.** (a) 陆野's cross on Logan's two raised forearms. (b) Low kick to the OUTSIDE of HIS LEFT thigh, camera on his left. (c) A jab over the glove. Three framings, half a second each.

**4.14, 4.15 The rib.** 14: both of Logan's gloves at his temples, BOTH elbows high, ribs open. 15: camera on his RIGHT. The SHIN of 陆野's LEFT leg, not the foot, lies flat across HIS RIGHT low ribs, under the raised elbow. 陆野 stands on his RIGHT leg, turned through the kick. Then the code frame: black, one white rib, a crack. Bilibili: the same frame with a plain white impact star.

**4.16, 4.20.** One knee and one glove on the canvas, the RIGHT elbow already on the ribs, so the hand on the canvas is the LEFT. Up: feet shoulder width, right elbow clamped.

**5.4 Duck.** Knees and hips bend together, back flat, gloves at the temples, eyes UP at 陆野. Not a bow. 陆野's LEFT leg passes over the hair with a hand's width of air; he stands on his RIGHT leg.

**5.7.** (a) Logan's RIGHT forearm across his own forehead; 陆野's LEFT fist slides off it. (b) Logan's LEFT straight in the middle of 陆野's face; the right elbow already on its way back to the rib; teeth bared.

**5.10 Body lock (★ bodylock).** Logan's two arms UNDER 陆野's, hands joined palm to palm at the small of the back, no laced fingers. Chest to chest, hips low and close. Head under the chin, ear on the chest. 陆野's arms outside, forearms on Logan's shoulders. Both standing.

**5.12 to 5.16.** Close shots inside the same hold: 陆野's mouth at Logan's ear, Logan's face over 陆野's shoulder. In candidate C Logan's mouth is covered, so his lines need this second angle. Hands out of frame.

**5.17.** 陆野's two gloves on Logan's chest, arms straight. Then 陆野's RIGHT foot reaching forward, weight still behind it: this is the leg Logan takes.

**5.19 Single leg (★ single).** 陆野's RIGHT leg. Both of Logan's arms round it just above the knee, hugged to his chest, hands locked. Head on the INSIDE, against the breastbone, never outside the hip. Back straight. The lower leg hangs between Logan's knees. 陆野 upright on his LEFT foot, arms out.

**5.21 The hook.** Feet only: two bare feet that matter. 陆野's LEFT heel coming down; Logan's RIGHT foot hooked behind it. If both of Logan's feet are in frame, say so and count. Before it: 白师父's foot, a white canvas slip-on, sliding across the floor. After it: 陆野 flat on his back, canvas jumping in code, arms and legs counted. His left foot has gone from under him: a trip, not a leg lock.

**6.1 Knee on belly (★ kob).** 陆野 on his back, head to the viewer's RIGHT. Logan on 陆野's right side (the far side from us), facing us. HIS RIGHT shin (viewer's left) across the belly, LEFT foot (viewer's right) posted wide by the head. Both gloves on the chest. Chest tall, delighted.

**6.2 to 6.4.** 陆野's RIGHT arm, the one on the far side next to Logan, straight up with the palm on Logan's chest. Logan holds that wrist in both gloves. Then he folds it back on 陆野's own chest. He never sits back, never puts a leg over: no armbar is drawn, only the word.

**6.6.** Logan half up, 陆野's hand round his ankle. Then the swap: Logan sitting, 陆野 standing. No guard position between them.

**6.8 Stand-up (★ standup).** Logan on HIS RIGHT hip. RIGHT hand planted behind, arm straight. LEFT foot flat, knee up. LEFT forearm in front of his face. RIGHT leg out along the canvas. Eyes on 陆野.

**6.11 Freeze.** Camera on Logan's RIGHT, straight arm nearest us. 陆野 on his RIGHT leg, LEFT knee up and loaded, left foot a hand's width from the elbow, with clear air between. Compose like `prev_kick_ep05.png`.

**6.14.** (a) Hips up, weight on RIGHT hand and LEFT foot. (b) RIGHT leg drawn back underneath and behind. (c) Standing, orthodox, right elbow on the rib, gloves up.

## Props and who has them

| Prop | Where |
|---|---|
| Newspaper | 白师父's hand 1.7 to 1.15; jacket pocket scenes 2 to 6; over his face 6.19 |
| Towel, white | on 丝雨's shoulder from 3.14; in her fist 4.18 to 5.1; shoulder again from 5.2; wipes an eye 7.14 |
| 丝雨's phone | in her hand scene 1 to 2.16; on the apron 2.17 to 7.14 |
| 陆野's phone | his hand 2.18; on the canvas 3.5; the assistant, then 陆野, 7.1 to 7.5 |
| Two broken ring lights | the assistant, 3.3; both the broken design |
| Bell | the assistant, 3.18 and 6.14 |
| Thermos | 白师父; in his hand 4.10 |
| Black gloves | Logan, 3.11 to 7.18 |
| White gloves | 陆野, 3.11 to 6.19; off from 7.1 |
| Chair, suitcase, backpack | corridor; Logan sits on the chair 8.4; 白师父 carries it from 8.12 |
| Grey cap | on the door handle; back on it 8.13 |
| Ticket | envelope, Logan's hand, then the front pocket of the hoodie 8.13 |

陆野 in fight kit: no silver chain; the earring hoop and the slit in his LEFT eyebrow stay. No tattoo. In a right profile neither shows.
白师父: one dark chopstick through the topknot, always one. Knee brace on each knee, over the trousers.
REC mark: on neutral shots from 1.1 to 7.14, never on a POV, a code insert or a title. None after 7.14.

## Shared code: `scripts/ui7.py`

So that five scenes show the same thing, use these and do not draw your own:
`clock_chip(clock_text(sec))` top right in every fight shot from 3.18 to 6.14 · `wall_content()` + `wall_on()` for the giant screen (`RING_QUAD`, `GYM_QUAD`) · `daduan_card()` for 5.14 and 7.4 · `blood(img, nostril, length, ..., on=)`.

- Measure the nostril in every drawing on a zoomed crop. On the close-up of `logan_fight.png` it is (1212, 445).
- On a drawing with people give `wall_on` a mask of the figures: black kit and hair are as dark as the screen.
- The clock chip and wall clock must agree in every frame.

## Notes from checking the sheets

All seven new sheets were looked at whole at full size. They can be used; these are the small faults not to copy.
- `luye_fight`: the middle figure smirks; on the front view the mint trim is missing on one side. Trim on both sides.
- `logan_fight`: the middle figure lacks one gold seam; the eyes look dark. Eyes are grey-blue.
- `logan_hoodie`: the model put gold on both temples; the one on HIS LEFT was painted out (`scripts/fix_gold.py`). Check every drawing made from it.
- `set_gym`, `set_ring`, `set_corridor`: no people, no text, no logos.
- `assistant`, `logan_training_ep01`, `chair_ep04`, `cap_ep02` are crops of old frames: use them for design, not for light.

## Voices

`cast.json`. New: 前台, `zh-CN-XiaomengNeural`, rate +10%, pitch +12%. Transcribed exactly on four of five lines. In 2.5, 拳馆 came back as 全款 at two speeds: see her `watch` note. Nobody has listened to her. Tone list and Bilibili lines: `_rules` in the same file.

## Spend

`spend.log`: 7 image calls, US$0.49. Fight candidates: 16 calls, US$1.18 (`ep07/cand/spend.log`).
