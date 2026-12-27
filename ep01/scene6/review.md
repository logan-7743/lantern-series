# Round 5 fixes (user review of the full episode)

1. **Weight continuity.** The line is now "记好了：七十八公斤。今天打完瘦了两公斤。" (re-recorded; STT: 记好了78公斤，今天打完瘦了两公斤). The dossier strikes through 80kg and writes 78kg! in red on 七十八. The caption, pinyin and English (seventy-eight) are updated too.
2. **Laugh no longer read by TTS.** 090 used to be TTS "哈哈哈哈！", which came out as spoken syllables.
   - It is now a synthesized hearty male "HA-ha-ha-ha-ha": a glottal pulse train through /a/ formants, breathy h onsets, and falling pitch and level, 1.05 s, on the voice stem.
   - TTS says only "我喜欢这个美国人！". The caption still shows 哈哈哈哈！ from the start of the laugh.
   - Runtime is 75.13 s (was 75.29).
4. **The coffee-drop insert is cut.** It now goes straight from 雷总's blush (1.6 s) to 丝雨's save. The cup SFX are removed too. Runtime is 74.23 s.
5. **The league is now GFC.** Rex's card reads "Rex Calloway / 全球格斗冠军赛 GFC · 老板 / Global Fighting Championship · the boss", and the envelope wax seal reads GFC. No SFL text is left in scene 6.
3. **瘦哥's single mouth** comes from the fixed scene 3 shou_open layer, which these van shots use.

# Ep01 scene 6: aftermath, pharmacy tag, van + Rex cliffhanger, title, learner end card

Beats 90–99d of `ep01-script.md`, then the end card. Outputs: `scene6.mp4` (captions burned in), `scene6.clean.mp4`, `scene6.subs.json`, 1080p24 H.264 + AAC, about 75.3 s.

## 0. Runtime by section

| section | time | what happens |
|---|---|---|
| Aftermath | 0–22.4 s | 雷总 laughs, "我喜欢这个美国人！" → back slap (impact flash, Logan staggers) → "合同，我签。先在十家店试试你的AI。" + 合同 card → Logan grabs his hand with both of his: "我……我爱你！" → 雷总 freezes, blushes → off-screen, a second coffee hits the mat → 丝雨: 他的意思是"非常感谢您" + ✗我爱你 / ✓非常感谢您 card → outside at dusk, Logan limps down the steps: "丝雨……我们拿到客户了？" |
| Phone payoff | 22.4–28.9 s | "拿到了。十家店。还有你的视频。": her phone plays the flying-triangle clip, the view counter spins past 1,280,000, the #柔术老外 #飞身三角 tags pop in, hearts float up → deadpan "营销部门，很满意。" + glint |
| TAG 1, pharmacy | 28.9–36.6 s | Logan's foot is up on a stool and he points at his calf: "我要病！很多很多病！" The auntie leaps back. Close on her with the ice pack: "你要冰吧？冰，一声。" + 冰 ✓ / 病 ✗ card. He limps out proudly with a bag of ice: "听懂了！" and the 假装听懂 counter ticks from 1 to 2. |
| TAG 2, van | 36.6–49.1 s | Night van exterior → the dossier: 安守仁：弱点 / 1. 小腿 / 2. 中文 (!), each written on its word, with the viral clip looping on the monitor → 瘦哥 "老板要的weights呢？" → 胖哥 "记好了：八十二公斤…", with 80kg struck through and 82kg! written in red |
| Skybox reveal | 49.1–58.9 s | From behind: Rex in his chair, the 3×3 screen wall cycling the flying triangle, the triangle lock and 丝雨's Lantern shot. At +1.75 s the whole wall freezes on ONE frame of the gold hologram, with gold lock-on brackets. Cut to his face coming up out of the shadow (bald, sunglasses at night, the screens reflected in the lenses, huge grin) with the slow push-in and the Rex Calloway · 全球格斗冠军赛 GFC · 老板 card: "An AI that predicts fights… Get me his address. Time he heard my offer." |
| 2 a.m. | 58.9–66.5 s | 凌晨 2:00: Logan coding in glasses, calf iced on a chair, the Lantern glowing → 叮咚 → POV down at the mat: a gold envelope with a GFC wax seal and a cheap red cap → he leans out the door, envelope in hand, and the camera pans down the dark, flickering hallway → hard cut to black |
| Title + end card | 66.5–75.3 s | 未完待续…… 第2集：《八千八》 (To be continued… Episode 2: "8,888"), then the learner recap. The 7 gold words appear one by one, each with pinyin and meaning: 合伙人 héhuǒrén, 倒时差 dǎo shíchā, 投资 tóuzī, 抱腿 bào tuǐ, 认输 rènshū, 冰 bīng, 合同 hétong. The full card holds about 4 s. |

## 1. Continuity

- **Black eye on his LEFT eye in every Logan shot**, checked per key by which side of his body it is on: backslap, handshake, logan_limp, pharm_wide, logan_ice, apt_desk, apt_door.
  - The handshake key (a profile) had drawn a faint bruise around his visible RIGHT eye. An eye-only patch (`shake_eye`) cleans it and is applied to the base key before the mouth flaps.
- **Purple bruise on his left calf, and he limps**: visible on logan_limp, pharm_wide (foot up on a stool), logan_ice and apt_desk. The limp is the camera bobbing to an uneven heavy/light step rhythm, plus heavy/light footstep SFX.
  - He ices the calf with the bag at the pharmacy, and in the apartment there is a blue ice pack on it.
- **Glasses back on at the apartment**: apt_desk and apt_door. The black eye shows around the left lens.
- **apt_door** drew the calf bruise on his right leg, and the cap in his hand is black where the one on the mat is red. The shot is framed above the knees (and above the cap) to avoid both.
- **Rex Calloway** is an original character: bald, small sunglasses, navy suit, gold signet ring. He is not a real person's likeness.
  - GFC (Global Fighting Championship, 全球格斗冠军赛) is our fictional league: the GFC seal is code-drawn on a blank wax seal, and there are no real logos anywhere.
- Scene 3 keys reused: the van exterior (with the 专业疏通下水道 side text), the van interior with 胖哥's and 瘦哥's mouth layers, and the dossier with Logan's photo.
  - Scene 5's keys (fly_freeze, tri_locked, siyu_lantern) supply the viral-video frames on the phone, the van monitors and the skybox wall. Scene 5 itself was only read, not changed.
- The 2nd-coffee gag: the scene 3 guard keys are set in the HQ boardroom, not the cage gym, so the gag is a mat-level insert instead. The scene 3 paper-cup sprite drops into frame and splashes, with an off-screen gasp.

## 2. Mouths

- Medium-quality masked-edit patches, never upscaled, composited with the 1.5 px feather (same fix as scene 3): leihand, laughc (a closed grin, alternating with the laughing key), shake (profile), scage, limp, sphone, ssmile (regenerated once: v1 lost the lip line), pharm, ayi, ice, rex. The van uses scene 3's pang/shou layers.
- I measured every closed mouth line at 4x and used rotated ellipses on the tilted mouths. I checked them before/after (`qc/patches.jpg`); ring error is 0.006–0.019.

## 3. Audio

- Azure TTS: Logan = en-US-BrianMultilingualNeural; 丝雨, 雷总 and 胖哥 as in earlier scenes; 药店阿姨 = XiaomoNeural (OlderAdultFemale); Rex = en-US-Davis DragonHD at −12% rate, pitched down 6%.
- **098 "weights"**: the original 瘦哥 voice (YunhaoNeural) mangled the English word (STT heard 位置). It was re-voiced with zh-CN-YunyiMultilingualNeural and an English `<lang>` span; STT now hears an English word. The voice differs slightly from 瘦哥's scene 3 lines.
- Procedural SFX: crowd roar and "ooh", the back slap, pen scratches, the cup splash, limp steps, view-counter ticks, the pharmacy door chime, a buzzer on 病, an ice rattle, pizzicato under the van, typing, the skybox drone, the freeze click, a hit on the reveal, keyboard clicks, the doorbell, a heartbeat, hallway wind, a hard hit on the cut to black, and chimes on the title and end card.
- Loudnorm to −16 LUFS.

## 4. QC

- Every key viewed at full size: 17 keys, none rejected; 2 fixed for continuity (handshake eye patch, apt_door framing).
- Final render: 75.29 s, 1080p24 H.264 + AAC, −16.0 LUFS.
- 1 fps contact sheets (`qc/f1/`), both sides of every cut (`qc/cuts/`), an open-mouth frame for every talking line (`qc/open/`, plus 100% crops of Rex and Logan), and caption timing (every cue starts on its first word and covers its last; 099b is split in two on purpose).
- No black opening, no strobing. Flashes are 2 frames (the slap, the freeze). The longest single-drawing holds are 丝雨's 091c (4.45 s) and 合同 (4.4 s); both keep a camera push and mouth flaps going.
- Fixed after the first full render: the Rex Calloway card overlapped the burned-in captions, so it moved to the top-left. Before the render: the end-card heading's '·' is now a drawn dot (font-glyph lesson), and the 合同 card was re-laid out.
- STT read-back: every line matches its script, with these notes.
  - 101: 冰 heard as 兵 (same syllable).
  - 097: 中文 heard as 中稳 (minor).
  - **102 "听懂了！" is heard as a question** (same as scene 3's 032c).
  - 099b (EN) is exact.
- **Image spend for scene 6: $2.60** of the $3.00 cap (17 keys plus 15 mouth/eye patches, including the retries).

## 5. Weak spots / check by ear

1. **102 "听懂了！"** may sound like a question. It is meant as a proud statement.
2. **098**: 瘦哥's voice differs slightly from scene 3's (it had to change for "weights" to be heard as English).
3. **The 2nd-coffee gag** is a mat insert with no guard on screen (the guard keys are set in the wrong room). It reads as "someone off-screen dropped their coffee" rather than a clear callback.
4. **The handshake pump** is camera judder on twos over one drawing. There is no second hand pose.
5. **apt_door** is framed tight to hide the right-leg bruise and the black cap. If you want the cap in his hand visible, it needs a regenerated key.
