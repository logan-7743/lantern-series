---
name: anime-script
description: Write or revise an episode or scene script for a stills-plus-code anime series (limited animation built from drawn keyframes, code and generated voices). Use this whenever the user wants to plan an episode, write "the next minute" or the next scene, turn loose story ideas into a shootable script, add language-learning jokes, or rework a scene after story notes, even if they only describe what should happen and never say "script".
---

# Anime script

Write scripts that a stills-plus-code pipeline can actually shoot. The series is made of held drawings, hard cuts, code-drawn cards and generated voices, so a script that reads well as prose can still be unbuildable or dull on screen. This skill is about writing to the format.

## Before writing

Read what already exists, because continuity mistakes are the most common thing the owner catches:

- the previous episode's script, especially its last scene and any cliffhanger card (a title shown on screen is a promise);
- the season plan and any "direction notes" from the owner;
- the project's lessons file, if there is one, for story and audio rules.

Collect the facts that carry across scenes: injuries and which side of the body they are on, outfits, props someone is holding or left behind, numbers that have been said aloud (money, days, weights, scores), running counters, and who has met whom.

## Write to the rating

Ask what rating the owner wants and write to the top of it. The default drift of a language-teaching series is toward a children's show: friendly strangers, harmless mistakes, a villain who only sets a deadline. If the owner wants an adult-animation edge, it has to be put in on purpose:

- let the language mistakes land somewhere rude, since the embarrassment is what makes the correction stick;
- give the villain threats aimed at bodies and livelihoods;
- let people swear, with a card marking a word as rude the first time it appears;
- let fights leave marks that carry into the next episode.

Write down what stays off limits as well (for example slurs, nudity, real people, politics), and keep that list in the season plan. If some platforms need a softer cut, note which lines would be swapped; keep one script.

## Take the owner's ideas literally, then add

The owner usually gives a beat list in loose language ("then he goes for a run, a kid points at him, then she calls stressed about the client"). Keep every beat they named and keep their order. Your additions go in between: a correction joke, a callback, a small win for the character. Afterwards, list the additions separately so they can cut them without re-reading the whole script.

If two reasonable readings of their idea would lead to different scenes, pick the one that fits the established story, write it, and name the choice in one sentence.

## Script format

One Markdown file per episode. One table per scene, one row per line or action:

| # | Who | Chinese | Pinyin | English | Picture |
|---|---|---|---|---|---|

- **#** is stable. When inserting later, use 13a, 13b instead of renumbering, because audio files, captions and shots are keyed to it.
- **Who** includes the language when it isn't the default: `Rex (EN)`.
- **SFX rows** put the sound in brackets in the Chinese column: `(敲门！)`. These are never sent to a voice; see below.
- **Picture** says what is on screen: the framing, the gesture, the prop, any card or HUD text written out exactly.
- For a line spoken in English, the English column is what is said and the Chinese column is the caption translation.

End each scene with a **Gold words** line: the 6–8 target words the captions will highlight.

## Writing to the format

These come from shots that failed, so they are worth following even when they feel restrictive.

- **One line, one drawing.** A drawing carries a whole line with mouth flaps. Aim for lines of 2–4 seconds. A line over about 4 seconds needs a second thing to cut to, so give it one in the Picture column (the object being talked about, the listener's reaction).
- **Gestures are new drawings, not motion.** "He waves", "she pokes him", "he puts the cap on" each cost a freshly drawn key joined by a hard cut. Write only the gestures that earn that. Never write continuous motion (walking across a room, pouring, dancing); write the before and the after.
- **Show the cause and the effect.** If something falls, the script needs the splash. If a prop changes hands, write an insert where both hands are on it.
- **Avoid tangled bodies.** Hugs, grappling and crowds are where image models miscount limbs. Keep physical contact to simple, readable poses and say whose arm is where.
- **Bridge topic changes.** Going straight from one subject to another feels like a jump; give one line or look that turns the conversation.
- **Text on screen is exact.** Cards, signs, phone screens, scores and HUD lines are drawn in code from the script, so write the final wording and numbers. Check each number against earlier scenes.
- **Hold nothing too long, flash nothing too short.** No framing over about 3.5–4 seconds; no pose under about 1 second.
- **Keep scenes to 60–100 seconds** and build one scene at a time. Short passes get reviewed; long ones get rejected in bulk.

## Voices and sound

- Generated voices read whatever text they are given. Laughs, sighs, yawns, gasps and "哈哈哈" come out as spoken syllables, so they belong in SFX rows, where they are synthesized or left silent.
- Hesitation fillers work as English "Ummm" inside a Chinese line.
- When a joke depends on a tone or a near-homophone, write the wrong word as the wrong character so the voice really says it wrong, and note in the Picture column which sound has to be heard clearly. The build will need to verify it.
- A character who speaks another language should have their lines marked, since the voice and the caption layout both change.

## Language-learning jokes

If the series teaches a language, the mistakes are the lessons. Patterns that have worked:

- a near-homophone or wrong tone that changes the meaning (买 / 卖, 邀请 / 要钱);
- a literal translation of an idiom, rescued with the real one;
- the wrong register (too intimate, too blunt);
- a made-up compound for a word the character doesn't know (信袋子 for 信封);
- a grammar pair shown side by side (又 / 再).

Each joke gets a card in the Picture column with the right form marked ✓ and the wrong one ✗, plus pinyin and a short gloss. Vary who does the correcting: the partner, a stranger, a child, and now and then the hero corrects someone else. Keep target words inside the learner level the series aims at.

## Real people and brands

Characters inspired by real public figures get a different name and a different look, and stay archetypes. No real league, company or product names or logos. Money, cheques and documents are generic inventions.

## Hand-off

When the script is written:

1. Save it and keep the previous version as a backup file if you replaced one.
2. Tell the owner, in order: what happens (one line per beat, with the key dialogue), what you added that they didn't ask for, and any story choice you made for them.
3. If they have asked for the scene to be built, continue with the `anime-scene` skill; otherwise wait for their notes on the script.
