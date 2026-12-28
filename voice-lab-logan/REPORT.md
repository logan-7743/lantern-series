# Logan's voice: four ways to give it emotion (Dec 27)

I can't hear, so nothing here is judged by ear. That part is yours. Nothing in any episode folder was changed.

**Listen first:** `compare.mp3` (2 min 8 s). For each of the eight lines: one long low tone, then the same line four times. One beep = A, two = B, three = C, four = D.

## The four versions

| | What it is | Cost to publish with |
|---|---|---|
| **A** | Today's settings: Brian Multilingual, Chinese at rate -7%, no pitch or volume changes. | $0 (Azure free tier) |
| **B** | Same voice, acted by hand: each phrase gets its own speed, pitch and volume, and the pauses are set exactly. | $0 |
| **C** | A recast to Andrew Multilingual, with the same hand acting plus its mood styles (`excited`, `relieved`, `empathetic`). | $0 |
| **D** | ElevenLabs `eleven_v3`, stock voice "Liam" (young American), with the emotion written as tags in the text, such as `[scared, small voice]` or `[angry] [shouting]`. | about $6 a month |

## The eight lines, in reel order

1. Proud: 对！胸毛！我有很大的胸毛！
2. Scared: 没有。我……害怕。
3. In pain: "Above. 上 is up. I KNEW that one."
4. Angry: 不卖！
5. Exhausted: 听……懂……
6. Panicked: 右……右是哪边？！
7. Beaten: 丝雨……灯……死了。
8. Cocky: "And here's your free hat back."

## What I measured

"One emotion the whole time" should show up as every line sitting at the same pitch and loudness. So the main numbers are how far the eight lines differ from each other.

| | A current | B Brian acted | C Andrew | D ElevenLabs |
|---|---|---|---|---|
| Pitch difference between the lowest and highest line (semitones) | 5.0 | 10.9 | 10.8 | 21.2 |
| Loudness difference between the quietest and loudest line (dB) | 4.4 | 11.4 | 10.8 | 17.7 |
| Pitch movement inside a line, average (semitones) | 10.7 | 10.9 | 12.6 | 8.6 |
| Lines where speech-to-text got every word back (of 8) | 7 | 8 | 4 | 5 |
| Word timings | yes | yes | yes | per character |
| Mouth shapes (visemes) | yes | yes | yes | no |

- **A confirms your complaint.** All eight lines sit within 5 semitones and 4 dB of each other.
- **B doubles the contrast between lines and loses nothing.** Every word survived, and timings and mouth shapes still come back. The pitch movement inside each line did not change, though (10.7 against 10.9). It is the same delivery moved higher, lower, faster or quieter. It cannot add a shake, grit or breath.
- **Brian has no mood styles at all.** I sent seven styles (`excited`, `sad`, `angry`, `terrified` and others) and every one came back the same as no style.
- **C has the most movement inside a line but its Chinese is worse.** Speech-to-text lost words on four of the six Chinese lines. It heard 胸毛 as 熊猫, 右 as "Yo", and 丝雨……灯……死了 as "Sue you don't. Sula". Lines 1 and 7 failed the same way with no acting applied, so this is the voice, not my settings. I can't tell whether that sounds like a charming heavier accent or like mush.
- **D has by far the most contrast.** The shouted 不卖 has a median pitch of 302 Hz and the beaten line 89 Hz. Lines 2, 5 and 7 are also far quieter (-29 to -33 dB, against -16 dB for the shout). Lines 1, 2, 3, 4 and 8 came back word for word. Line 5 came back as the right syllables ("Ting Dong"). Line 6 lost 右右 ("Miu Miu是哪边") and line 7 heard 灯 as 东.
- A range that wide can also mean D sounds like a different man from line to line. The same line 1 came out at 216 Hz in one take and 144 Hz in the next.

On the measurements, D gives the most emotion and B is the safest gain. C looks like the worst trade: a recast that costs words and adds no more contrast than B.

Limits of these numbers: pitch was measured with a simple tracker I wrote (the earlier lab's Praat library is no longer installed), so treat the figures as rough. Speech-to-text is a poor judge of one-syllable phrases like 听 and 灯; A also lost 灯. Whisper is installed but has no model file, so only Azure speech-to-text was used. Each take was made once.

## What breaks if you switch

**B (stay on Brian):** nothing. Same voice as episodes 1 to 3, same pipeline, forced pinyin still works.

**C (Andrew):**
- A recast: he would sound different from the first three episodes.
- Tone jokes are at risk. It turned 胸毛 into 熊猫 on its own, and it gives a slightly different reading on every call.
- Timings, mouth shapes and forced pinyin all still work.

**D (ElevenLabs):**
- **Lip sync has to be rebuilt.** No visemes come back. The with-timestamps endpoint returns a start and end time for every character, which for Chinese means every syllable, so mouth shapes can be worked out from pinyin. The tags come back as characters too and have to be filtered out. Some timings looked rough (我 was given 10 ms on line 2).
- **No forced pinyin and no exact pauses.** v3 accepts neither phoneme tags nor break tags. Pauses come from punctuation and ellipses only. A joke that depends on a forced tone (头子 against 投资, 眼镜 against 眼睛) can only be re-rolled until it lands, and each roll costs credits.
- **The learner accent is not guaranteed.** In A to C it comes from an English voice being told to read Chinese. Here the model decides. `reel_alt_D2.mp3` has a second take with `[strong American accent]` added to the Chinese lines; it kept fewer words on line 7.
- **Every call is different.** There is a `seed` setting, described as best effort.
- A recast, as with C, and the other characters stay on Azure, so two engines in one pipeline.
- The docs warn that very short lines are less stable on v3. Many of Logan's lines are two or three syllables.

## Cost

Episode 3 has about 1,000 spoken characters in total, about 330 of them Logan's.

- **Azure (A, B, C):** $0. The free tier gives 500,000 characters a month and an episode uses about 43,000 with markup. On a paid key the same voices are $15 per million characters, well under $1 an episode.
- **ElevenLabs (D):**
  - The free plan (10,000 credits a month) has no commercial licence and its output may only be used non-commercially with credit, so it is for listening only.
  - **Starter, $6 a month** ($5 billed yearly), is the cheapest plan with a commercial licence. The plans page lists 30,000 credits; the API pricing page lists 75,000 characters for the same plan.
  - v3 charged one credit per character here, and the tag text is charged too. These 16 takes cost 752 credits.
  - Logan's lines for one episode come to about 700 credits a pass, so roughly 3,500 if every line is generated five times. Starter covers several episodes a month. Creator is $22 a month if every character moved over.
  - The licence wording excludes "Beta Services". Check v3's status on the plan page before paying.

## What to listen for

- Line 4 and line 6 first. Is B's "angry" just louder, and does D actually shout and panic?
- Lines 2, 5 and 7 (scared, exhausted, beaten). Does B sound sad or only slow and quiet? Is D's quiet a real small voice or a whisper too soft to use?
- Does D still sound like an American learning Chinese, or like a native speaker? Compare `reel_alt_D2.mp3`.
- Does D sound like one person across all eight lines? `reel_D.mp3` plays them back to back.
- Is C's Chinese charming or unintelligible? Line 1 (胸毛) and line 7 are the test.
- Line 3: is 上 understandable in each version? It sits alone between English words.
- Lines 3 and 8 are English. Does anyone beat A there?

## Not tested

- ElevenLabs `eleven_v4`. The docs now call it the current model and v3 the previous generation. It is listed for this free key, and the price page shows the same rate as v3.
- A second ElevenLabs voice. "Will" and "Harry" are the other young American stock voices.

## Files

- `compare.mp3`, `reel_A.mp3` to `reel_D.mp3` (all eight lines of one version, one beep between lines)
- `reel_alt_C2.mp3`: the other Azure candidate, Derek Multilingual. It has a `shy` style but lost more words than Andrew.
- `reel_alt_D2.mp3`: ElevenLabs with the accent tag
- `audio/<line>_<version>.mp3`, `settings.json` (exact SSML or request per take), `measurements.json` (per-take numbers and transcripts)
- `results.json` (Azure word timings and visemes), `el_results.json` (ElevenLabs character timings)
- `tools/`: `spec.mjs` holds the acting for B and C, `el.py` the tags for D; `probe/` holds the style tests

## Sources

- ElevenLabs plans and licence: https://elevenlabs.io/pricing , https://elevenlabs.io/pricing/api , https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform
- ElevenLabs models, tags, timestamps: https://elevenlabs.io/docs/overview/models , https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices , https://elevenlabs.io/docs/api-reference/text-to-speech/convert-with-timestamps
- Azure free allowance: https://azure.microsoft.com/en-us/pricing/details/speech/ (paid rates are hidden on that page; $15 per million comes from Azure's public price list, https://prices.azure.com/api/retail/prices , East US)
