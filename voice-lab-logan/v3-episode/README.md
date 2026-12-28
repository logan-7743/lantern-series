# ElevenLabs v3, a whole episode of Logan (Dec 27)

I can't hear, so the judging is yours. Everything here is `eleven_v3` with the stock voice Liam, the same as version D in the earlier test. Free tier, listening only.

## Listen in this order

Open `cues.md` beside the player. It lists the start time, text and tags for every line in every file.

1. **`ep03_logan_v3.mp3` (1:18).** Every line Logan has in Episode 3, in story order: 18 lines (the script has 18, not 25). A soft low tone marks each new scene.
2. **`range_ladder.mp3` (0:46).** 我们有麻烦了。 ten ways, a tone, then "I knew that one." ten ways: whispering, scared, sad, tired, flat, amused, cocky, annoyed, angry, shouting. Only the tag changes.
3. **`consistency.mp3` (0:46).** Three lines (calm, shouted, quiet), each generated three times from the identical request. Does he stay the same man?
4. **`ep03_logan_v3_alt.mp3` (1:21).** The same 18 lines and tags with the stock voice Will, to compare timbre.

## What the measurements say

**Range across the episode (Liam).** Median pitch runs from 85 Hz (灯坏了。我们……完蛋了。) to 286 Hz ("He SLAPPED me"), which is 21 semitones. Level runs from -34 dB to -18 dB. The three loud scene 3 lines sit at 234 to 286 Hz; everything in scenes 4 and 5 sits at 85 to 118 Hz and 4 to 16 dB quieter.

**The ladder is not an even staircase.**
- Whispering, scared and shouting stand clearly apart in both languages.
- The seven in the middle are close in pitch: 82 to 108 Hz in Chinese. What separates them is mostly level and speed (angry is 5 to 12 dB louder than flat).
- Cocky came out among the quietest rungs in both languages (-29 and -32 dB), quieter than flat. Listen for whether it reads as smug or just soft.
- Words survived on all 20 rungs, except that 有 was heard as 又 on amused and annoyed.

**Same person?** Gap between the lowest and highest of three identical takes:

| | calm | shouted | quiet |
|---|---|---|---|
| Settings used here (stability 0.5) | 2.8 st | 5.3 st | 0.6 st |
| Stability 1.0 | 0.7 st | 5.5 st | 1.3 st |
| Fixed seed (two takes) | 0.3 st | 2.2 st | 2.2 st |
| All three lines in one request | 2.9 st | 7.2 st | 0.8 st |

- Quiet and calm lines are steady. Shouted lines are not: the same shout came out at 222, 302 and 234 Hz.
- No setting clearly fixed that, so the episode uses stability 0.5 as before. Three takes per setting is a small sample; stability 1.0 looked tighter on the calm line only.
- A fixed seed does not repeat a take. Two calls with the same seed gave different audio.
- Sending the neighbouring lines as context is refused for v3 by the API, and the docs say request stitching is not available for v3.
- What does work: generate a shouted line three times and keep the one nearest the pitch you want. I did that here for the three lines that had spare takes.

**Will against Liam.** With the same tags Will moved much less: 87 to 154 Hz (10 semitones, against 21) and 9 dB of level (against 16). His three loud scene 3 lines stayed at 113 to 152 Hz.

## Lines that lost words

Checked with Azure speech-to-text. 15 of 18 came back whole on the first take, 16 after retakes.

- **右……右是哪边？！ lost 右 both times.** Heard as 没有，没有 and, on the retake, 米米. Will's take came back as "Miu Miu". This is the same failure as the earlier test.
- **丝雨……灯……死了。 lost 灯 both times** (冻, 东). The earlier test found Azure's own voice loses a lone 灯 too, so this may be the transcriber.
- **灯坏了。我们……完蛋了。** kept every word in two of three takes; the stream uses one of those.
- **上面……面？又是面？！**, **下面？现在不是吃面的时候！** and **认输？这次我听懂了。** came back word for word.
- **我的眼睛……Ummm……眼镜。** came back as 眼睛 then 眼镜, two different words. By pitch the last syllable falls 8.8 semitones (136 to 82 Hz), which fits a fourth tone, while 睛 stays level to slightly rising. Will's take falls 4.6.

The pitch-per-syllable figures rest on the API's character timings, which are rough: it timed 右 and one 灯 at 40 ms, too short to measure.

## Using v3 for a published episode

Pricing, the licence caveat and the lip-sync rebuild are in `../REPORT.md` ("What breaks if you switch" and "Cost"). What this test adds:

- Logan's 18 lines with tags cost 844 credits a pass.
- Expect retakes. Three of 18 lines needed one and two never came right, and shouted lines should be made about three times to pick a matching pitch. Budget roughly 2,500 to 3,000 credits for his part of an episode.
- 右 alone may need rewriting or a different tag if your ear agrees it is wrong.
- `timestamps.json` has a start and end time for every character of every take, ready for mouth shapes. The tag text is in there too and has to be skipped.

## Files

- `cues.md`: follow-along sheet for all four reels, with what each take was heard as, pitch and level
- `takes/`: every take. `s<scene>r<row>.mp3` is the episode, `alt_` is Will, `lad_` the ladder, `con_` the consistency takes, `_take1` / `_take2` the takes that were replaced
- `requests.json`: the exact request and credit cost of each take
- `timestamps.json`: character timings from the API
- `stt.json`, `measurements.json`, `consistency.json`: transcripts and numbers
- `tools/`: `episode.py` holds the lines and tags, `ladder.py` the ladder, `build.py` makes the reels and `cues.md`

Credits: 9,248 left before, 5,740 left after (3,508 used).
