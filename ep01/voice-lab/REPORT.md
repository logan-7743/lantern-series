# Ep01 voice lab: report (Dec 25)

Nothing in `scene1..6/` was touched and nothing was re-rendered. Everything here was chosen by measurement, because I can't hear. Your ear decides.

**Listen first:** `compare.mp3` (2.5 min). One beep = current, two beeps = recommended, same line. Order is in the table at the bottom. `compare_<character>.mp3` has the same pairs per character. `compare_alts.mp3` (1 min, three beeps before each) has the recast options.

## The short version

1. **The biggest problem is timing, and it is fixable for free.** On the standard voices, a `！` followed by a 200 ms break comes out as 0.75–0.9 s of silence. Every beat in a joke gets a sitcom-length gap. One SSML line (`mstts:silence Sentenceboundary-exact`) makes the same break 0.25 s. 雷总's "阿彪！起来！膝盖！" goes from 3.5 s to 1.7 s with the same words.
2. **Changing mood inside a line gives more acting than raising one style's degree.** 雷总's cage speech in three moods (cold, scornful, angry) has a 13.6-semitone pitch range against 10.2 now, and the final "你懂MMA吗？" rises.
3. **雷总's laugh is the flattest line measured** (7.3 semitones, no style at all). With `cheerful` it reaches 19.9.
4. **"听懂了！" really does end on a rise.** The last syllable climbs 4.3 semitones, and speech-to-text writes it as "听懂了？". Forcing 了 to a falling tone makes it drop 11 semitones.
5. **阿彪's "像开门那样？" falls 8.6 semitones at the end**, so it is a statement. No SSML trick lifted it on his voice. Adding 吗 does (this changes one word of the script, so it's your call).
6. **I don't recommend recasting to the newer HD voices.** They are faster and a bit livelier, but HD Flash returns no visemes, MAI voices return no timing at all, and both dropped or swapped words in my takes.
7. **Azure's ceiling is real.** These changes fix timing and the worst flat spots. They will not turn the voices into actors. If the reel still sounds flat to you, the next step is a different engine (see the end), which costs money.

## What I measured

Per take: pitch range in semitones (10th–90th percentile), every internal pause, pitch movement inside the last word (rising or falling), speech-to-text round trip through Azure STT, and whether word timings and visemes come back. About 215 takes; full tables are in `tables.md`, raw data in `results.json` and `analysis.json`, audio in `audio/`.

Two limits on these numbers:

- **Speech-to-text cannot judge the tone gags.** It writes 投资 for almost any "tóu zi" because that is the likelier word, including for 丝雨's deliberate 头子 in two takes. So I can't confirm by machine that 头子 and 投资 sound different. Only your ear can.
- **Pitch range is not the same as good acting.** A wide range can be a voice jumping register (see 雷总's laugh below). I used it to find flat lines, not to rank takes.

## Audit of the current audio

| Line | Voice | Finding |
|---|---|---|
| 090 雷总 "哈哈哈哈！我喜欢这个美国人！" | Yunjian, no style | Flattest line: 7.3 st range, 0.88 s gap after the laugh |
| 032b / 041 丝雨 | Xiaochen | 5.1 and 6.9 st. Deadpan is intended, but her excited line 055 is only 8.1 st, so she has little contrast |
| 030 胖哥 | Yunfan HD | 6.1 st on a regenerated take, 9.9 st on the file in scene 3. HD output changes every call |
| 032c Logan "听懂了！" | Brian | Last syllable rises 4.3 st; STT hears a question |
| 058b 阿彪 "像开门那样？" | Yunfeng | Falls 8.6 st at the end; STT hears two statements; 0.97 s gap |
| 080 雷总 "阿彪！起来！膝盖！" | Yunjian angry | 1.1 s of speech inside 3.5 s of audio |
| 049 雷总 | Yunjian serious | Two 1.1 s gaps where the script asks for 0.4 s |
| 031a 胖哥 | Yunfan HD | One take dropped the word 还 |
| 026a 面馆老板 | Liaoning Yunbiao | STT hears "救护车" as "就胡扯". Right syllables, dialect tones. Probably fine, worth one listen |
| 045a 丝雨 whisper | Xiaochen at -40% volume | Just quiet, not a whisper |

Your scene scripts already work around the pause problem: `prep_audio.py` cuts long silences after the fact and remaps the timings. Fixing it in the SSML would make most of that unnecessary for the standard voices.

## What works on this resource (F0, eastus)

Tested with the same sentence on each voice family, not taken from the docs.

| Family | Example | Rate | Pitch | Break | Forced pinyin | Styles | Word timings | Visemes |
|---|---|---|---|---|---|---|---|---|
| Standard neural | Yunjian, Xiaochen, Yunfeng | yes | yes | yes | yes | per voice | yes | yes |
| Dialect | liaoning-Yunbiao | yes | yes | yes | yes | none | yes | yes |
| Multilingual | Brian, Yunxiao, Yunyi | yes | yes | yes | yes, with a catch (below) | few | yes | yes |
| DragonHD | Yunfan, Davis | yes | **no** | yes | yes | none for zh | yes | yes |
| DragonHD Flash | Xiaochen, Yunhan, Yunxi | yes | **no** | yes | unreliable | many | yes | **no** |
| DragonHD Omni | Yunqi | yes | **no** | yes | not confirmed | none for zh | yes | yes |
| MAI-Voice-2.1 (preview) | Bo | yes | **no** | partly | **breaks the line** | 18 | **no** | **no** |

- The docs say dialect and DragonHD voices return no visemes. Here they do.
- The docs say DragonHD ignores prosody. Rate works; pitch does not.
- `prosody contour` did nothing measurable on short lines (the docs say as much).
- `emphasis` is English-only and was not worth testing.
- Sub-sentence `pitch` is ignored. Pitch applies per sentence, rate per word.

**Cost:** everything ran on the F0 key. F0 has no paid overage; calls fail when the quota runs out. The lab sent about 225 requests and under 70k characters (SSML markup included) of the 500k monthly allowance, plus about 15 minutes of the 5 free STT hours. The pricing page lists no free allowance for HD or MAI voices, yet they worked on F0. I could not confirm how they count against quota.

## Recommendations per character

| Character | Recommendation | Why |
|---|---|---|
| **Logan** | Keep Brian Multilingual. Add exact pauses, a 250 ms break before each wrong word, and a fast/high then slow/low split for "confident then crushed" lines. Force 听懂了 to end on a fall. | Keeps the voice in scenes 1–5. Alternative: Andrew Multilingual has more range (13.3 vs 10.1 st) but is a recast. |
| **丝雨** | Keep Xiaochen. Exact pauses for the dry saves; `livecommercial` at 1.8 for vlog energy; drop rate and pitch on tag lines like "应该是吧。"; use Xiaoxiao `whispering` for the one whispered line. | Xiaochen has one style, so timing is the main lever. She stays the flattest voice. A recast to Xiaoyu Multilingual doubles the range (15.9 st) if you want that. |
| **雷总** | Keep Yunjian. Switch mood per sentence (`serious` → `disgruntled` → `angry`). Laugh with `cheerful` 2, then `cheerful` 1.2 at pitch -14%. Shout with `angry` 2, rate +12%, volume +20%, tight pauses. | Biggest measured gains of any character. |
| **阿彪** | Keep Yunfeng. Change the line to "像开门那样吗？". | Only variant on his voice that STT hears as a question. Without the script change, the closest is Yunxi `embarrassed` at low pitch (a different voice). |
| **胖哥** | Keep Yunfan DragonHD. Generate three takes per line and keep the one whose STT matches. | By STT, 3 of 8 takes of line 031a had a wrong or missing word. `temperature=0.6` did not clearly help (1 bad take in 3 either way). |
| **瘦哥** | One voice for all his lines: Yunxiao Multilingual. | He is currently Yunhao in most lines and Yunyi Multilingual in line 098. Yunxiao handles the English "weights", has more range (16.7 vs 10.5 st) and returns visemes. Yunjie is the alternative. |
| **神秘老板** | No change (Davis DragonHD). | Alternatives were not better. The inline `[whispering]` tag dropped a whole sentence. |
| **面馆老板** | No change. | Dialect voices have no styles. |

`voices.json` holds these settings. `tools/apply_example.mjs` shows how a scene script would use them (`ssmlFor(line)` replaces the local `V` table and `ssml()`); I ran its output against the service and all five test lines came back with word timings and visemes. Nothing is applied.

## SSML recipes

All of these go inside `<voice name="...">`. Put the silence line first in every standard-voice line.

**Exact pauses (use everywhere on standard voices)**
```xml
<mstts:silence type="Sentenceboundary-exact" value="0ms"/><mstts:silence type="Tailing-exact" value="80ms"/>
打！<break time="200ms"/>一定要打！<break time="300ms"/>这个视频会火！
```
Breaks then land within about 50 ms of what you wrote. `Tailing-exact` also removes the 0.6–1.2 s of silence at the end of each file. On the multilingual voices (Brian, Yunxiao) this only half works, so keep `prep_audio.py` for those.

**Question**
```xml
打开？<break time="350ms"/>像开门那样吗？
```
Use ？ plus a particle (吗, 吧, 啊). A fourth-tone ending such as 那样 falls regardless of the question mark.

**Exclamation that must not sound like a question**
```xml
<lang xml:lang="zh-CN"><prosody rate="+4%"><phoneme alphabet="sapi" ph="ting 1 dong 3 le 4">听懂了</phoneme>！</prosody></lang>
```
A neutral-tone syllable after a third tone sits high, which reads as a rise. Forcing it to tone 4 makes it fall. Check by ear that 了 doesn't sound like 乐; if it does, `ting 1 dong 2 le 5` also falls (-10.9 st).

**Deadpan**
```xml
他说他要打败你。<break time="750ms"/><prosody rate="-14%" pitch="-6%" volume="-10%">应该是吧。</prosody>
```
No style, exact pauses, and the tag line lower and slower than the setup.

**Whisper**
```xml
<voice name="zh-CN-XiaoxiaoNeural"><mstts:express-as style="whispering" styledegree="1.5"><prosody pitch="-4%">家人们<break time="300ms"/>他好像有兴趣了。</prosody></mstts:express-as></voice>
```
Standard Xiaoxiao is the only zh-CN voice with a whisper that also returns visemes. It is a different speaker from Xiaochen; a whisper hides most of that, but listen.

**Shouted**
```xml
<mstts:express-as style="angry" styledegree="2"><prosody rate="+12%" pitch="+4%" volume="+20%">阿彪！<break time="120ms"/>起来！<break time="180ms"/>膝盖！</prosody></mstts:express-as>
```
No standard zh-CN voice has a `shouting` style. MAI Bo does, but returns no timings.

**Mood change inside a line**
```xml
<mstts:express-as style="serious" styledegree="1.5"><prosody rate="-6%" pitch="-6%">可是<break time="350ms"/>我不跟不练的人做生意。</prosody></mstts:express-as>
<break time="450ms"/>
<mstts:express-as style="disgruntled" styledegree="2"><prosody rate="+2%" pitch="-2%">一个美国书呆子，<break time="120ms"/>要给我的拳馆做AI？</prosody></mstts:express-as>
<break time="500ms"/>
<mstts:express-as style="angry" styledegree="1.6"><prosody rate="-4%" pitch="-4%">你懂MMA吗？</prosody></mstts:express-as>
```

**Hesitant learner Chinese (Logan)**
```xml
<voice name="en-US-BrianMultilingualNeural"><lang xml:lang="en-US">Ummm...</lang></voice>
<voice name="en-US-BrianMultilingualNeural"><break time="300ms"/>
  <lang xml:lang="zh-CN"><prosody rate="-10%">我们</prosody></lang><break time="600ms"/>
  <lang xml:lang="zh-CN"><prosody rate="-10%">需要</prosody></lang><break time="250ms"/>
  <lang xml:lang="zh-CN"><prosody rate="-10%"><phoneme alphabet="sapi" ph="tou 2 zi 5">头子</phoneme>！</prosody></lang>
</voice>
```
Keep each Chinese phrase in one `lang` span, and isolate the wrong word with a short break before it.

**Forced tone**
```xml
<phoneme alphabet="sapi" ph="tou 2 zi 1">投资</phoneme>   <!-- tóuzī -->
<phoneme alphabet="sapi" ph="tou 2 zi 5">头子</phoneme>   <!-- tóuzi, 5 = neutral -->
<phoneme alphabet="sapi" ph="tui 4">退</phoneme>   <phoneme alphabet="sapi" ph="bing 4">病</phoneme>
```
- Syllable, space, tone digit 1–5. `zi 0`, a missing digit, and IPA are all rejected.
- **Catch:** if any English text is in the same `<voice>` element, every pinyin phoneme fails with "Unknown phoneme". Put the English filler in its own `<voice>` element, as above. `tools/ssml.mjs` does this automatically.
- The current readings of 头子, 病 and 退 are already the intended tones; forcing them produced identical audio. The tags are insurance, not a change.
- Don't isolate a single forced syllable after a break on Brian. "我要 [break] 病" was heard as the English word "Bing".

## What didn't work

- **MAI-Voice-2.1 (Bo):** no word timings or visemes; one 9 s line came out at 19 s with 2.5 s gaps; a phoneme tag added stray pauses.
- **HD Flash voices (Yunhan, Yunxi, Xiaochen Flash):** no visemes; at least 4 of about 25 takes had dropped or garbled words (e.g. "像开门那样" → "像开门", "阿彪" → "啊哟").
- **Brian DragonHD for Logan:** misread 头子 and rushed the pauses.
- **Yunze for 雷总:** misread "AI" and dropped "MMA".
- **Raising a question with pitch steps, contour, or a forced rising tone on 那样:** no lift, or a wrong word.
- **`sports-commentary-excited` for 雷总's laugh:** pitch jumps to 244 Hz with a 5.9 st range. It is a different-sounding man.
- **`cheerful` 2 at his normal pitch:** median 192 Hz against his usual 136. That is why the recommended laugh adds pitch -12% to -14%.
- **`temperature=0.6` on DragonHD:** no clear stability gain in three takes each.
- **Inline `[laughter]` and `[whispering]` tags on DragonHD:** the laugh was not detectable and the whisper tag dropped a sentence.

## Before and after

| Character | Line | Current | Recommended |
|---|---|---|---|
| Logan | 037 需要头子 | pauses 0.79 / 0.47 / 0.88 / 0.78 s; 头子 ends rising (+3.3 st) | pauses 0.57 / 0.49 / 0.54 / 0.87 / 0.50 s with a beat before 头子; 头子 falls (-1.4 st). Small change. |
| Logan | 040 很多很多头子 | 6.5 s | 5.8 s, same delivery |
| Logan | 026 听懂了…要死了 | 12.9 st; ending -2.3 st | 14.8 st; ending -7.8 st (drained) |
| Logan | 032c 听懂了！ | last syllable +4.3 st; STT "听懂了？" | -11.1 st; STT "听懂乐。" |
| 丝雨 | 041 投资 / 头子 | 4.4 s; gap 0.99 s | 3.7 s; gap 0.52 s. Pitch range unchanged (6.4 st). |
| 丝雨 | 058c 应该是吧 | 4.0 s; gap 1.32 s | 3.0 s; gap 0.80 s; tag line lower |
| 丝雨 | 055 打！一定要打！ | 4.5 s; 8.1 st; gaps 0.80 / 0.91 s | 2.8 s; 10.9 st; gaps 0.25 / 0.34 s |
| 丝雨 | 045a whisper | Xiaochen at low volume | Xiaoxiao whispering style |
| 雷总 | 049 cage speech | 9.3 s; 10.2 st; gaps up to 1.11 s | 7.3 s; 13.6 st; gaps up to 0.59 s; question rises +5.0 st |
| 雷总 | 090 laugh | 4.0 s; 7.3 st | 2.4 s; 19.9 st; median pitch 138 Hz (his normal is 136) |
| 雷总 | 080 shout | 3.5 s; gaps 0.75 / 0.80 s | 1.7 s; gaps 0.17 / 0.23 s |
| 阿彪 | 058b 像开门那样？ | falls -8.6 st; STT: statement | with 吗: -1.2 st; STT: question |
| 瘦哥 | 031b 八十公斤左右 | Yunhao; 10.5 st | Yunxiao Multilingual; 16.7 st |
| 胖哥 | 031a 权重？体重？ | one take dropped 还 | same voice, best of three takes |

Every recommended take returns word timings and visemes. A whole word wrapped in one phoneme tag (听懂了) comes back as one word event instead of three; the visemes are unaffected.

## Reel order

`compare.mp3`, one beep then two beeps per pair:

1. Logan 037, 040, 026, 032c
2. 丝雨 041, 058c, 055, 045a
3. 雷总 049, 090, 080
4. 阿彪 058b
5. 瘦哥 031b
6. 胖哥 031a

`compare_alts.mp3`, three beeps before each:

1. Logan 037 as Andrew Multilingual
2. Logan 040 with 头子 forced lower (`zi 3`), in case the recommended one sounds like 投资
3. Logan 032c with `dong 2 le 5`
4. 丝雨 055 as Xiaoyu Multilingual
5. 丝雨 055 as Xiaoxiao HD Flash, excited (no visemes)
6. 丝雨 041 as Xiaochen DragonHD
7. 阿彪 058b as Yunxi embarrassed, low (original wording)
8. 阿彪 058b as Yunfeng HD Flash (no visemes)
9. 阿彪 058b as Yunhan HD Flash, curious (no visemes)
10. 瘦哥 031b as Yunjie
11. 瘦哥 031b as Yunyi Multilingual
12. 雷总 090 `cheerful` 2 without the pitch drop
13. 胖哥 031a as Yunhan HD Flash, curious (no visemes)

## Things to listen for

- Does Logan's 头子 sound different from 丝雨's 投资? I could not verify this by machine.
- Does 听懂了 with the forced fall still sound like 了?
- Does 雷总's laugh still sound like 雷总?
- Is the Xiaoxiao whisper too obviously a different woman?
- Is Yunxiao the right timbre for a thin spy? I only know it is higher (178 Hz vs 110) and livelier.

## If Azure is not enough

Not tested; no keys, and these cost money beyond the free tier.

- **MiniMax speech-2.8:** emotion setting, interjection tags such as `(laughs)` and `(sighs)`, pinyin override, word timestamps. Looks like the best fit for acted Mandarin. https://platform.minimax.io/docs/api-reference/speech-t2a-http.md
- **ElevenLabs v3:** audio tags (`[laughs]`, `[whispers]`, `[sarcastic]`). Mandarin quality and timestamps on v3 not confirmed. https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices
- **IndexTTS2:** open source, emotion from a text description or reference clip, runs locally for free, no word timings. https://arxiv.org/abs/2506.21619

None return visemes. The mouth animation would need to run from word timings or loudness.

## Sources

- HD voices, parameters, supported SSML: https://learn.microsoft.com/en-us/azure/ai-services/speech-service/high-definition-voices
- Styles, roles, prosody, silence, breaks: https://learn.microsoft.com/en-us/azure/ai-services/speech-service/speech-synthesis-markup-voice and https://learn.microsoft.com/en-us/azure/ai-services/speech-service/speech-synthesis-markup-structure
- Voice and style lists: https://learn.microsoft.com/en-us/azure/ai-services/speech-service/language-support?tabs=tts (checked against the live voice list for eastus)
- Pinyin phoneme set: https://learn.microsoft.com/en-us/azure/ai-services/speech-service/speech-ssml-phonetic-sets#zh-cn
- MAI voices: https://learn.microsoft.com/en-us/azure/ai-services/speech-service/mai-voices
- Visemes: https://learn.microsoft.com/en-us/azure/ai-services/speech-service/how-to-speech-synthesis-viseme
- F0 limits (20 requests per minute, 0.5M characters, 5 STT hours): https://learn.microsoft.com/en-us/azure/ai-services/speech-service/speech-services-quotas-and-limits and https://azure.microsoft.com/en-us/pricing/details/speech/
- Regions: https://learn.microsoft.com/en-us/azure/ai-services/speech-service/regions?tabs=tts

## Files

- `REPORT.md`, `tables.md` (all measurements), `voices.json`
- `compare.mp3`, `compare_<character>.mp3`, `compare_alts.mp3`, `reel_order.json`
- `audio/` (every take, named `<line>_<character>__<variant>.mp3`), `results.json` (SSML, timings, STT per take), `analysis.json`
- `tools/`: `lab.mjs` (synthesize + STT), `ssml.mjs` (builders), `spec_*.mjs` (the experiments), `measure.py` / `analyze.py`, `reel.py`, `apply_example.mjs`. The Python tools need `numpy`, `praat-parselmouth` and `pypinyin` (I ran them from a throwaway Python 3.11 environment in the session scratchpad; the default Python 3.15 has no prebuilt parselmouth).
