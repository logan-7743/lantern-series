# Episode 4 《没人要》: shared references and continuity

For all five scene agents. Read this whole file before drawing. The script is `ep04-script.md`; where this file and the script disagree, the script wins and you should say so in your review. Voices are in `cast.json`. Paths are relative to `lantern-series/` unless they start with `ep04/ref/`.

## Reference drawings

### New for this episode (in `ep04/ref/`)

| File | What it is | How to use it |
|---|---|---|
| `logan_ep04.png` | Logan, healing look, EVERYDAY outfit: front, three-quarter, big face close-up. Brown corduroy jacket with cream fleece collar, black T-shirt, brown belt, blue jeans, white sneakers, glasses ON, white tape on the nose, faint pink handprint on each cheek, scab on the lower lip, faint yellow trace by HIS left eye. | Attach to EVERY drawing of Logan in scenes 2, 3, 4 and 5. From scene 4 row 16 attach `lantern_glasses.png` as well. |
| `logan_ep04_hospital.png` | Logan in scene 1 only, black hoodie, glasses ON. Left: full body, state A. Middle head: state A (dried blood under the nose, no tape). Right head: state B (blood wiped, tape on). | Attach to every drawing of Logan in scene 1. Rows 1 to 3 are state A; from row 4 state B. Say which state in the prompt. |
| `lantern_glasses.png` | The Lantern glasses, four panels: on his face from the front; on his face from HIS right side; folded in a hand; open on a table seen from the wearer's side. | Attach to every drawing with the glasses from scene 4 row 16 to the end of the episode, and to the scene 4 row 15 clamp still. See "The glasses" below. |
| `doctor.png` | 急诊医生: front, three-quarter, face. | Every drawing of her (scene 1). |
| `zheng.png` | 郑教练: front, three-quarter, face. | Every drawing of him (scene 2 rows 4 to 11). |
| `owner7.png` | 第7家老板, the man who says 滚: front (arms folded), three-quarter, face. | Every drawing of him (scene 2 rows 13 to 16). |
| `he_nainai.png` | 何奶奶: front, three-quarter in a boxing guard, face. | Every drawing of her (scene 2 rows 20 to 23). |
| `mum.png` | 妈妈, Logan's mother: front, three-quarter, face. | Every drawing of her (scene 4, on the laptop screen only). |
| `set_hospital.png` | The emergency treatment room, wide, empty. | Scene 1 master layout: see "Sets". |
| `set_noodle.png` | The Episode 1 and 2 noodle stall, wide, empty, same camera as `ep01/scene2/gen/n_wide.png`. | Scene 3 master layout. |
| `set_apartment_night.png` | Logan's apartment at night, wide, empty, door closed, desk lamp on. | Scene 4 master layout. |
| `set_apartment_morning.png` | The same apartment in morning light, wide, empty, front door open, slippers by the door. | Scene 5 master layout. |
| `crushed_puck.png` | The flat crushed puck, three views on a plain background, no hand. | THE one drawing of the crushed puck. Cut it out and reuse it as a rigid sprite, or attach it to any drawing that has the puck in a hand. Do not redraw the puck from words. |
| `prompts/*.prompt.txt` | The exact prompt for each sheet. | Copy character wording from here (or the constants in `scripts/mkjobs.py`: `EVERYDAY`, `HEAL`, `FRESH`, `TAPE`, `GLASS`, `DOCTOR`, `ZHENG`, `OWNER7`, `GRANNY`, `MUM`, `APT`). |
| `rejected/` | Two earlier tries of the glasses sheet. | Do not use. |

### Existing, reused (not copied: attach from where they are)

| File | What it is | How to use it |
|---|---|---|
| `ep01/gen/sheet_logan2.png` | Logan's original sheet (everyday outfit on the left, training outfit on the right). | Second reference for the jacket if needed. Not for his face this episode (no injuries on it). The training outfit does not appear. |
| `ep03/ref/logan_ep03_hurt.png`, `ep03/ref/logan_ep03.png` | Logan as he left Episode 3. | Only for the draft thumbnails on 丝雨's phone (scene 3 row 14), if those are drawn rather than reused from `ep03/scene3/gen/logan_sit.png` and `ep03/scene5/gen/wide_est.png`. |
| `ep02/ref/logan_ep02_outfit.png`, `ep02/scene2/gen/env_flash_src.png` | The plain grey cap (on his head; lying on a table). | Reference for all ten grey caps as PROPS. Logan never wears one in this episode. |
| `ep01/scene1/gen/siyu_ring.png`, `ep01/scene4/gen/siyu_cage.png` | 丝雨: face, hair, camel coat open over the cream cardigan. | Attach to every drawing of 丝雨. Wording: `SIYU` in `ep01/scripts/mkjobs.py`. Her clean model sheet (cardigan, no coat) is `lantern-illustrated/gen/sheet_siyu.png`. |
| `ep01/scene6/gen/siyu_phone.png`, `ep01/scene6/gen/siyu_smile.png`, `ep03/scene5/gen/siyu_scooter.png` | 丝雨 close-ups; with the scooter helmet. | Second reference; the helmet for scene 1. |
| `ep01/gen/sheet_spies.png` | 胖哥 and 瘦哥. | Every drawing of either spy (scene 2 rows 17 to 19). Wording: `DUO` in `ep01/scripts/mkjobs.py`. Add the plaster on 胖哥's nose in words. |
| `ep01/scene3/gen/v_int.png`, `ep01/scene3/gen/v_ext.png` | Inside and outside the white drain van. | Scene 2 rows 17 to 19 layout. |
| `ep01/scene2/gen/n_owner.png`, `ep02/scene2/gen/o_flat.png` | The noodle-shop owner. | Every drawing of him (scene 3 rows 1, 7, 18, 19). |
| `ep01/scene2/gen/n_wide.png`, `ep02/scene2/gen/s_talk.png` | The noodle stall with Logan and 丝雨 seated; her side of the table. | Who sits where: see "Sets". |
| `ep01/scene2/gen/n_napkin.png`, `ep02/scene2/gen/e1_napkin.png` | The napkin. | Scene 2 rows 1 and 2, scene 3 row 4. Numbers are drawn in code. |
| `ep01/scene1/gen/farm.png` | The farm, the red barn and the cow. | Scene 4: the background behind Mum, and the row 5 cow insert (the script says reuse it). |
| `ep01/scene1/gen/video_call.png` | The Episode 1 laptop video-call framing. | Layout reference for scene 4 row 2. The call windows themselves are drawn in code. |
| `ep02/scene3/gen/apt_in.png`, `ep01/scene6/gen/apt_desk.png`, `ep02/scene1/gen/wide_sleep.png` | The apartment as drawn before (night, at the desk, daylight). | Second references for scenes 4 and 5. |
| `ep01/gen/prop_lantern.png` | The whole Lantern puck. | Only for the ribbed gold look of the module and the paper-lantern HUD icon. The whole puck does not appear. |

Never send a photo of a real person to the image service. Use these drawings only.

## Logan: outfit per scene

| Scene | Outfit | Sheet |
|---|---|---|
| 1 | RUNNING: plain black pullover hoodie (hood down), black sweatpants tucked into light-grey socks, white running shoes. Same night as Episode 3. | `logan_ep04_hospital.png` |
| 2, 3, 4, 5 | EVERYDAY: tan-brown corduroy jacket with the cream fleece collar, plain black T-shirt, brown belt, blue jeans, white sneakers. | `logan_ep04.png` |

- The jacket stays ON in every shot of scenes 2 to 5, including at the desk at 4 a.m. and on the floor in scene 5. There is never a T-shirt-only look.
- Scene 2 rows 15 and 16: his sneakers are off, left on the floor at the edge of the mat; he is in socks on the mat. Everywhere else they are on.
- Scene 5: the same clothes as the day before (he did not sleep), plus stubble and under-eye bags. The sheet is clean-shaven with no bags: add both in words.
- No cap on his head anywhere. The training outfit does not appear.

## Logan: injuries, by his own body side

Work out which way he faces in every drawing and check. In a front view HIS left is on the viewer's RIGHT.

| Injury | Side | Scene 1 (Friday night) | Scenes 2 to 5 (Monday to Thursday), one healing look |
|---|---|---|---|
| Handprints | one on EACH cheek | bright RED, palm and four fingers | FAINT PINK, fingers only just readable |
| Nose | centre | dried blood under the nose in rows 1 to 3; wiped clean in row 4 | clean |
| Nose tape | across the bridge | none in rows 1 to 3; ON from row 4 | ON in every shot to the end of the episode |
| Lower lip | centre | split, a small red cut | a thin dark scab |
| Old bruise | HIS LEFT eye only | yellow-green, under the eye and at its outer corner | a last faint yellow trace at the outer corner |
| Shoulder | HIS RIGHT | carried low; he flinches when the doctor taps it (row 5) | still low |
| Stubble, under-eye bags | both | none | scene 5 only |

- The tape is a short plain WHITE strip, horizontal, below the bridge of the glasses. Use `logan_ep04.png` as the model for it. (On `lantern_glasses.png` it came out slightly tan, like a plaster: ignore that.)
- Good side: he carries the laptop under his LEFT arm, points, lifts and shrugs with his LEFT hand and shoulder, holds the puck in his LEFT hand, holds the laptop lid with his LEFT hand, and rolls over his LEFT shoulder (scene 2 row 15: left hand and left shoulder down, chin tucked to the right, right arm tight to his ribs, up on the left knee with the right foot planted).
- The slipper in scene 5 row 12 lands flat on the nose tape. No new mark afterwards.
- Three-quarter views: on `logan_ep04.png` his nose points to the viewer's LEFT, which shows HIS LEFT cheek (yellow trace side). If his nose points to the viewer's right we see HIS RIGHT cheek: a pink handprint, no yellow.
- Scene 1 row 9: both hands go behind him. Row 12: no body shown, only his face sideways on the paper pillow, glasses crooked. Row 16: he sits on one hip.

Others: 胖哥 has a plaster across the bridge of his nose (not on the sheet: say it). Nobody else is hurt. No blood after scene 1 row 4, except on the two draft thumbnails in scene 3 row 14.

## The glasses

Design (must be identical in every shot): Logan's own thin dark-grey rectangular frames, and from scene 4 row 16 ONE addition: a ribbed matte-gold barrel the size of a shirt button, clipped on the outside of HIS RIGHT temple arm just behind the hinge. Nothing on the left arm. No change to the lenses or the frame colour. No lights, wires or screen. A faint gold glint on the LENSES is added in code, only while the HUD is active.

Where the module shows:
- Front view of his face: a tiny gold nub just outside the frame corner on the VIEWER'S LEFT.
- His right profile (nose to the viewer's right): the whole module, on the arm between lens and ear. This is the clearest view; use it when a shot needs to show the module.
- His left profile, or a three-quarter view with his nose to the viewer's left: the module is hidden. Draw plain glasses.
- Seen from behind or from the wearer's side (in a hand, on the desk): the module is on the VIEWER'S RIGHT arm. Seen from the front of the lenses: on the viewer's LEFT arm.

| Rows | Where the glasses are | Lantern in them? |
|---|---|---|
| Scenes 1, 2, 3 | On his face in every shot. Scene 1 row 12: crooked. | No. Plain glasses: say "plain thin dark-grey glasses, nothing attached". |
| Scene 4 rows 1 to 12 | On his face. | No. |
| Scene 4 row 13 | He takes them off with his LEFT hand and looks at them; a small gold glint crosses one lens (code). | No. |
| Scene 4 row 14 | His face with NO glasses: say "He is NOT wearing glasses". | No. |
| Scene 4 row 15 | Still 4: held in the desk clamp, soldering iron beside them. | Being fitted. The module may be on the right arm in this still. |
| **Scene 4 row 16** | First drawing: lying on his open palm. Second: on his face, eyes closed. | **YES, from here to the end of the series.** |
| Scene 4 rows 17 to 21 | On his face. POV rows are black or his room with the HUD in code. | Yes. |
| Scene 5 rows 1 to 10 | On his face. | Yes. Row 2: she points at the module by HIS right temple. |
| Scene 5 row 11 | He takes them off, folds them, holds them out to the side without looking; second drawing: 丝雨 takes them. Insert with both hands on the glasses, then hold on them in her hand. | Yes. |
| Scene 5 rows 12 to 14 | In 丝雨's hand. Logan's face is bare. | Yes. |
| Scene 5 rows 15 to 18 | On 丝雨's face, too big, low on her nose. The module is by HER right temple. | Yes. Her POV: HUD in red. |
| Scene 5 row 19 | She has taken them off and holds them. | Yes. |
| Scene 5 row 20 | Insert: both their hands on the glasses; then on Logan's face. | Yes. |
| Scene 5 rows 21 to 25 | On Logan's face. | Yes. |

The script does not say which hand in scene 5 row 11. Fixed here so scenes agree: he holds them out with his LEFT hand (his good side); she takes them in her RIGHT hand and keeps them in it until she puts them on; her phone stays in her coat pocket until row 22, when it is in her RIGHT hand and the glasses are back on Logan.

## The HUD (all drawn in code, never by the image model)

- Colour: HUD gold (the Lantern gold used for the hologram in Episodes 1 to 3). Red only for `预测：？？？ · 无法预测` in scene 5 row 15.
- Lantern has NO voice. It answers in text, with a boot chime, a ping, and scan or glitch sounds.
- Icon: a small paper-lantern icon, top left (scene 4 row 17).
- **Status corner, bottom left, in EVERY POV shot from scene 4 row 21 on.** Exact wording:
  - Scene 4 row 21, as it writes itself and ticks over: `钱够：9天` → `钱够：8天` · `签证：47天` → `签证：46天` · `已过零点`
  - Scene 5, every POV shot (his and hers): `钱够：8天 · 签证：46天`
  - Use the full-width colon and the middle dot as written. Draw the middle dot as a shape, not with the CJK font.
- Other HUD text, exactly as in the script:
  - Scene 4 row 17: `灯 · 启动中……` then `你好，守仁。`
  - Scene 4 row 19: `东西不说"活了"。说"修好了"。` and the card in HUD gold: `修好了 xiū hǎo le = fixed, repaired ✓ / 活了 huó le = came to life ✗`
  - Scene 4 row 21: `椅子 · 预测：会响 · 99%`
  - Scene 5 row 1: `刘丝雨 · 合伙人 · 预测：翻白眼 · 97%`; row 4: `翻白眼 ✓`
  - Scene 5 row 5: `戴： 帽子 · 手表 · 口罩 · 安全——`; row 7: `安全帽` with a tiny hard-hat icon
  - Scene 5 row 9: `下一招：拖鞋 · 左边 · 0.7秒`
  - Scene 5 row 15 (red): `预测：？？？ · 无法预测`
  - Scene 5 row 24: `预测：麻烦 · 100%`
- The corner COUNTERS in scenes 1 to 3 (`假装听懂`, `真的听懂`, `钱够`) are the series' ordinary on-screen counters, not the HUD: keep the style used in Episodes 1 to 3.

## Counters and numbers (compare before rendering)

| What | Value | Where |
|---|---|---|
| 假装听懂 | 3 → **4** | scene 1 row 14 (shown as `假装听懂: 4` with `真的听懂: 1` under it); flashes `假装听懂: 4` in scene 3 row 9; `假装听懂: 4 / 真的听懂: 2` in scene 2 row 23 |
| 真的听懂 | 1 → **2** | scene 2 row 23 |
| 钱够 (days of money) | Mon **19**, then **18** after the hospital; Tue **17**; Wed **16**; Wed night **9**; Thu **8** | scene 2 row 2 `钱够：18天` (stays all scene); row 4 `17天`; row 17 `16天`; scene 3 row 4 `16天 → 9天`; scene 4 row 21 `9天 → 8天`; scene 5 `8天` |
| Napkin | 30天 crossed out, 60天; then 60 crossed out, 19, 18 (with a tiny 医院), 17, 16, each crossed out in turn; 9 written in scene 3 row 4 | scene 2 rows 1, 2; scene 3 row 4 |
| Hospital bill | **¥680** (= 1 day) | scene 1 row 18: `支付成功 ¥680`, with `雷总：合同先暂停。` above it |
| Rent | **¥2,400 → ¥7,200**, 三天内付清, 逾期换锁 (the extra ¥4,800 = 7 days) | scene 3 row 2, from 新房东 / 【R.C.物业】; second bubble `P.S. Nobody gives the hat back. — R` |
| Visa | **47** days on Wednesday night, **46** on Thursday | scene 4 row 1 `提醒 · 签证到期 · 还有47天`; row 21; scene 5 |
| Flight home | **$900**, one way, offered, not booked | scene 4 row 10 `新海 → 爱荷华 · 单程 · $900` (no airline, no airport code); scene 5 row 18 |
| Gyms | ten OTHER gyms say no in three days | stamps `第1家 ✗` `第2家 ✗` `第3家 ✗` `第4家 ✗` `第7家 ✗` `第10家 ✗`; card `十家店 · 三天 · 没人要` |
| Caps | ten identical plain grey caps; carton `帽子 ×10` | scene 2 |
| Followers | **−2,000** this week; no total shown | scene 3 row 12 `粉丝 · 本周 −2,000` |
| Drafts | `草稿箱 · 2个视频 · 未发布` | scene 1 row 15, scene 3 row 14 |
| 白酒 | `白酒 52°` | scene 3 row 7 |
| Clock | `23:40`, then `04:10` | scene 4 row 15 |
| Montage stamps | `① 外壳 · 坏了 ✗` `② 芯片 · 没坏 ✓` `③ 投影 · 坏了 ✗` `④ 眼镜 · 没坏 ✓` | scene 4 row 15 |
| HUD percentages | 99%, 97%, 100%, 0.7秒 | scenes 4 and 5 |
| Day cards | `星期五 · 深夜` · `三天后 · 星期一` · `星期二 · 第4家` · `星期三` · `星期三 · 晚上` · `星期四 · 早上` | |
| Rex's words | "starting tonight, neither will anybody else in this city" (Ep 3) | scene 1 row 18, scene 5 row 23 |

Not referred to anywhere: 78 kg, 胖哥's weight, ¥8,888, ¥9,999.

## Props and who holds them

| Prop | Scene 1 | Scene 2 | Scene 3 | Scene 4 | Scene 5 |
|---|---|---|---|---|---|
| Crushed puck (`crushed_puck.png`) | Shut in Logan's LEFT fist. | Row 7: he puts it on 郑教练's desk with his LEFT hand. Row 11: 郑教练 slides it back; insert with his fingers and Logan's LEFT hand on it. Then Logan has it. | Not seen. | On his desk. Row 15 still 1: pried open like a tin, screwdriver beside it (the same drawing, opened; draw this once). | Not needed. |
| Glasses | On Logan. | On Logan. | On Logan. | See "The glasses". | See "The glasses". |
| Grey cap | none | Ten gyms, ten caps: on the owner's head (第1家), on a door handle (第2家), on a counter (第3家), on 郑教练's desk then lifted by the brim with two fingers and set down (第4家, NOT on his head), WORN low (第7家), on the stool beside 何奶奶 (第10家). | none | none | none |
| Logan's phone | Crushed in Ep 3: he has none. | From here he has 丝雨's old phone: PINK case, one cat sticker. | In his hand in row 2 (the rent message). | Lying on the desk. Calls come to the LAPTOP. | Not needed. |
| 丝雨's phone | Face-down on the helmet in her lap; she turns it over in row 15, face-down again in row 17; pays with it in row 18; pocket in row 19. | In her pocket in every shot. | Face-down beside the vinegar bottle. Turned over in row 12; face-down again in row 15. No tripod. | She is not in the scene. | In her pocket until row 22, then raised at him. |
| **REC dot** | **OFF** | **OFF** | **OFF** | **OFF** | **OFF until row 22**, then on to the end. |
| Scooter helmet | In 丝雨's lap; she puts it on, crooked, in row 19. | none | none | none | none |
| Laptop | none | Under Logan's LEFT arm in the street and in the gyms. | none | On the desk: closed in row 1, then open; he tips the lid back with his LEFT hand so only his forehead is in the self-view. | Closed on the desk. |
| Napkin | none | In 丝雨's hand, rows 1 and 2. | On the table, row 4. | none | none |
| Others | Doctor: pale-blue gloves from row 2, pen (taps his RIGHT shoulder), steel tray, syringe in row 10, gloves coming off in row 13. Exam bed with paper pillow. | 郑教练: family photo on the desk beside the cap. 胖哥: laminated card and a phone. 瘦哥: empty carton, clipboard, pen. Sunflower-seed shells all over the van. 何奶奶: hand wraps on. Poster on her wall: silhouette only, text in code. | Two bowls, the FORK for Logan, a free egg in each bowl; small green bottle and two thimble cups; red plastic bucket (the owner holds it). | Screwdriver, tweezers with a gold chip the size of a thumbnail, cracked bead lens on a fingertip, desk clamp, soldering iron. Mum holds her own phone up to her camera in row 10. | Bag of 包子 in 丝雨's hand at the door. Two grey house slippers: the first ends flat against the door by Logan's LEFT ear (he leaned to HIS right); the second hits his face and ends on his chest. |

Prop handoffs need an insert with both hands on the prop (puck in scene 2 row 11; glasses in scene 5 rows 11 and 20), and afterwards the prop stays with its new owner.

## Characters

**丝雨.** Camel coat open over the cream chunky cardigan and white T-shirt, light-blue jeans, white sneakers, long straight chestnut hair. Scene 3 row 17: she pulls the coat shut with both hands. She smiles once, the smallest smile, in scene 5 row 23.

**急诊医生 (new, `doctor.png`).** About 55. Black hair greying at the temples in a low tight bun, long tired face, heavy-lidded unimpressed eyes. Knee-length white coat open over a teal-green scrub top and trousers, white clogs, a pen in the breast pocket. Pale-blue surgical mask pulled down under her chin. Small reading glasses hanging on her chest from a thin beaded cord; they are never on her face unless a shot of her reading the form wants it. Bare hands on the sheet: from scene 1 row 2 she wears thin pale-blue gloves until row 13. Flat, never surprised, rarely looks up.

**郑教练 (new, `zheng.png`).** About 50, about 172 cm, stocky. Thick cauliflower ears on BOTH sides, short dark-grey crew cut, clean-shaven, kind tired eyes, slightly crooked nose. Mid-grey zip fleece with a stand collar over a navy T-shirt, black track trousers, black slides over white socks, a wedding band on his left hand. No hat: the grey cap is on his desk, never on his head. Distinct from 雷总 (bald, goatee, black tracksuit with red stripes, gold chain).

**第7家老板 (new, `owner7.png`).** About 40, about 190 cm, enormous: heavy belly, bull neck, huge arms. Full short black beard. The plain grey cap WORN low, brim over his brows, eyes in its shadow. Black vest top, loose black knee-length shorts, barefoot (he is on the mat). Arms folded in row 13; whole arm pointing at the door in row 16. He is smaller than 大山 (211 cm, maroon tracksuit, clean-shaven): if both ever share a frame, 大山 is a head taller.

**何奶奶 (new, `he_nainai.png`).** About 70, about 148 cm: her head reaches Logan's chest. White hair in a small tight top bun, deeply lined tanned face, sharp bright eyes. Faded-blue zip track jacket with the sleeves pushed up, loose black trousers, black cloth shoes with white soles. Faded-red hand wraps on BOTH hands, fingertips bare. She sits on the ring apron. Kind, not weak.

**妈妈 (new, `mum.png`).** About 58, an invented design based on no real person. Shoulder-length wavy ash-blonde hair going silver, grey-blue eyes like Logan's, freckles, laugh lines. Sage-green quilted vest over a dark-red and cream plaid shirt with rolled sleeves, jeans, brown ankle boots, wedding band. Seen ONLY inside the call window on the laptop: on a porch in morning light, the cornfield and the red barn from `ep01/scene1/gen/farm.png` behind her. She speaks English.

**胖哥 and 瘦哥.** As `ep01/gen/sheet_spies.png`: navy overalls over grey T-shirts, black headsets. 胖哥 has a plaster across the bridge of his nose and reads off a laminated card into a phone. 瘦哥 has his own big round wire glasses, the carton and the clipboard. Sunflower seeds are back. The van is white and marked 专业疏通下水道 (text in code).

**面馆老板.** As `ep01/scene2/gen/n_owner.png`: stocky, grey crew cut, moustache, white vest, dark apron, towel on his shoulder. One spoken line (scene 3 row 18).

**The poster fighter (scene 2 row 22).** A tall, long-armed silhouette with a belt over one shoulder. Solid silhouette only: no face, no features, no name. All poster text in code.

**Rex, 雷总, 大山, 阿棍** do not appear. Rex is a text message.

## Sets

**Hospital treatment room (`set_hospital.png`).** Camera just inside the door, looking at the back wall. Left to right: pale-blue curtain on a ceiling rail (far left); steel trolley with the tray (tape roll, swabs, kidney dish) and a pedal bin under it; the exam bed side-on in the centre, paper pillow at its LEFT end; an orange plastic chair against the right wall; the open door to the corridor with waiting seats (far right). Blank dark light-box and a clock with no numerals on the back wall. Hard white light, pale green walls. Logan sits on the edge of the bed facing the camera; 丝雨 sits on the orange chair, so she is on the viewer's RIGHT of him; the doctor works from the trolley side, the viewer's LEFT. Row 9: he backs against the back wall. Row 12: his face on the paper pillow at the left end of the bed. Row 18 is at a cashier window in the corridor (not on the sheet; draw it simply and keep it text-free).

**Gyms (scene 2).** Not on a sheet: scene 2 draws its own. 郑教练's: a small clean office with mats through a window. 第7家: the edge of a mat. 第10家: one ring, peeling paint, a heavy bag mended with tape, a bell on the door.

**Noodle stall (`set_noodle.png`).** The same place as Episodes 1 and 2, same camera as `ep01/scene2/gen/n_wide.png`: open kitchen on the left under the blank red signboard (its text is mapped on in code as before), red lanterns, folding tables and blue stools on wet paving, the electric scooter at the right, the neon skyline behind. "The same table" is the centre one: Logan sits on its LEFT side (viewer's left), 丝雨 on its RIGHT. The vinegar bottle and chopstick pot are on the table; her phone lies face-down beside the vinegar bottle. No tripod this time. The slurping customer is at the table on the far left.

**Apartment at night (`set_apartment_night.png`).** Desk against the left wall: angle-poise lamp at its left end, three stacked noodle cups, closed laptop, the pink phone, the puck (drawn very small here: use `crushed_puck.png` for its look). Folding chair in front of the desk (the one that squeaks). Shelf and kitchen counter in the back wall, the front door centre-right (closed), window with the lit tower blocks on the right, corner of the bed in the right foreground. The only light is the desk lamp and the blue window. No Lantern lamp on the desk: it was crushed.

**Apartment in the morning (`set_apartment_morning.png`).** The same room, warm daylight from the window, lamp off, front door open on the grey corridor, a pair of grey slippers just inside the door, the soldering iron, clamp and screwdriver still on the desk. 丝雨 stands in that doorway in row 1 (his POV) and Logan stands in it in row 2 (her side). The sheet draws open-backed grey slides; that is the slipper design. The slipper that misses ends against the DOOR (row 10), so by then the door has been pushed shut behind her or Logan stands beside it: pick one and keep it.

## Notes from checking the sheets

Each sheet was looked at whole at full size; the glasses panels at zoom.

- `logan_ep04.png`: first try, passed. Tape, scab, glasses, jacket, belt, jeans, sneakers correct on all three figures; five fingers on each visible hand; no text. The pink handprint on HIS LEFT cheek (viewer's right) is clear; the one on HIS RIGHT cheek is fainter and reads as a few pale stripes: name both in every prompt. The yellow trace is on the correct eye but tints the lens area a little: say "on the skin at the outer corner, the lens is clear" in close-ups. The right shoulder is only slightly low: push it in each prompt.
- `logan_ep04_hospital.png`: first try, passed. The "dried" blood in state A looks fairly fresh (two red lines from the nostrils); say "dried, dark, crusted" in rows 1 to 3. The yellow-green bruise again tints the lens. Only one full-body figure, in state A.
- `lantern_glasses.png`: third version. Try 1 put the module on the wrong arm in the table panel and showed nothing from the front. Try 2 fixed the front view but again drew the table panel on the wrong arm, so that one panel (plain table, no text) was mirrored in code; both earlier files are in `rejected/`. Now all four panels agree: module on the wearer's right arm. Weak points: from the front the module is only a tiny nub; in the front panel the far temple arm (viewer's right) has a slightly brownish tone that is NOT a second module; the frames in the table and folded panels are a little thicker than on his face. Expect the image model to put the module on the wrong side in mirrored or behind views: check every drawing against the table in "The glasses".
- `doctor.png`, `zheng.png`, `owner7.png`, `he_nainai.png`, `mum.png`: first try each, passed. Hands counted, no text, no logos. Their faces are painted a little more realistically (more wrinkles and skin texture) than Logan's and 丝雨's cleaner anime faces: add "same clean anime line and cel shading as the other characters" when they share a frame. `owner7.png` hides his eyes under the cap brim in the front and close-up views, as designed; the three-quarter view shows them. `mum.png`'s plaid is fine detail that may shimmer when scaled down into a call window.
- `set_hospital.png`, `set_noodle.png`, `set_apartment_night.png`, `set_apartment_morning.png`: first try each, passed. No people, no readable text. The noodle skyline keeps the small pink neon shapes from Episode 1 (not readable). The apartment shelves have small blank white labels on the storage boxes. In the morning sheet the bed looks slept-in rather than made; nothing in the script depends on it.
- `crushed_puck.png`: first try, passed. It came out darker, more bronze than gold, with a scalloped rim; it matches the dark disc in `ep03/scene5/gen/hands_pov.png` more than the brighter one in `ep03/scene3/gen/disc_palm.png`. If it needs to read as gold on the desk, warm it in code rather than redrawing it.

## Voices

See `cast.json`. Existing voices are unchanged. New:

| Character | Voice | Settings | Test line read back by speech-to-text |
|---|---|---|---|
| 医生 | `zh-CN-XiaozhenNeural` | serious, rate +8%, pitch −6% | 鼻子没断肩膀回家冰敷 ✓ |
| 郑教练 | `zh-CN-YunzeNeural` | calm, rate −6%, pitch −4% | 你的股份，你的屁股我都不要，对不起 ✓ |
| 拳馆老板 | `zh-CN-shandong-YunxiangNeural` | rate −4%, pitch −12% | 我是叫你滚出去 ✓ |
| 何奶奶 | `zh-CN-XiaomoNeural`, role SeniorFemale | gentle, rate −16%, pitch −8% | 孩子，走吧，那个人我惹不起 ✓ |
| 妈妈 (English) | `en-US-NancyNeural` | friendly, rate −4%, pitch −3%; laptop-speaker filter in post | Logan, honey, all I can see is your forehead ✓ |
| Lantern | none | text only | n/a |
| 面馆老板 (existing) | `zh-CN-liaoning-YunbiaoNeural` | rate −2% | not retested |

Test files are in `voice_test/` (mp3, json with SSML, word timings and visemes, 16 kHz wav); other auditions in `voice_test/alternates/`. The voices were chosen by transcription and pitch measurement only. Nobody has listened to them: list all five for the owner. 何奶奶 shares a base voice with the Episode 1 pharmacy auntie (different role and speed); the alternate is noted in `cast.json`.

## Spend

`spend.log`: 14 image calls, medium quality, US$1.01 of the US$2.00 allowed. Thirteen kept sheets plus one extra try of the glasses sheet. No high-quality calls.
