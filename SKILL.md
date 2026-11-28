---
name: tongue-twister-shorts
description: Makes "song" Shorts (shortcut `--cvs`, create video song) - an English x <other language> language joke: a cool English host asks a bored main character how to say simple words, every answer has the same funny sound, then the words snap together into one tongue twister that the main character raps on a beat drop. Covers the language question, ideas, translation check, the Suno prompt (style, exclude, lyrics), the thumbnail prompt, the analysis of the Suno track, country costumes, the render (flat images, hard cuts, mouth swaps), and metadata. The finished video stays in its folder; the user uploads it by hand. Use it whenever the user writes `--cvs`, asks for a song / rap / tongue-twister / language Short, asks to set up or check the song characters, or any step of one.
---

# Tongue Twister Shorts (`--cvs`)

A vertical Short, 30–35 s, 1080×1920, 30 fps. Two characters on a plain background:

- **A, the host**: speaks **English**, cool and a bit cocky, leads the game.
- **B, the main character**: speaks the **other language**, totally bored and deadpan, until the rap.

The whole soundtrack (both voices, the beat, the rap) is **one track the user makes in Suno** from the prompt this skill writes. The user always makes the track; **never generate audio yourself**.

Talk to the user in their language. Everything that goes into the video, Suno and the metadata is in English (plus the target language).

## Why it works

1. **Challenge start:** "Bet you can't say this in Spanish." It speaks straight to the viewer and opens a loop: what is "this"?
2. **The trap:** the first question's answer is a word that means two things ("sueño" = *dream* and *sleepy*). The next English word gets **the same answer again**: the first laugh.
3. **One sound everywhere:** every answer shares one audible ending (sue**ño**, peque**ño**, due**ño**…). After three answers the viewer waits for the sound: retention.
4. **The puzzle:** the 7–8 words the viewer just learned click together into one sentence: "Try this." English line → tongue twister.
5. **The payoff:** silence, then a beat drop, and the bored character raps the whole tongue twister. People replay it to catch it or to try it themselves.

## Project layout

The skill lives in `.claude/skills/tongue-twister-shorts/` of a project folder (the project root is three levels up). It uses:

```
<project>/
  .venv/                 Python environment (made by setup.sh)
  characters/            the user's 16 character images + config.json + costumes/<country>/
  videos/NNN-language/   one folder per video
```

**First use / anything missing:** if `.venv/` or `characters/` is missing, tell the user to run `bash .claude/skills/tongue-twister-shorts/scripts/setup.sh` (it checks macOS, ffmpeg, fonts and Python, installs the packages and creates the folders), and to add their character images (`references/characters.md`). Without all 16 images no video can be rendered; the ideas and the Suno package can still be made.

Shell shortcuts used below (run from the project root): `PY=.venv/bin/python`, `S=.claude/skills/tongue-twister-shorts/scripts`.

## Fixed rules (mandatory)

1. **Max 35 s.** The track is **always cut right after the first rap chorus**, a plain hard cut, **no fade**. Suno sometimes raps the chorus twice; none of the second round may be left.
2. **Never generate audio** (voice, music, sound effects). The user makes the track in Suno.
3. **Country costume:** the main character wears the typical clothing of the language's country in the video when a costume exists in `characters/costumes/<country>/`. If it is missing, offer to make one (`references/costumes.md`) together with the Suno package; it needs one image generation, so **ask before generating anything through a connected tool** (it may cost credits). The user may say no; then the video uses the normal character. The thumbnail always shows the normal character.
4. **Non-Latin script:** captions show the original script on top and the Latin transliteration under it in brackets.
5. **Folder per video**, named by the language: `videos/NNN-language/`. Never write into another video's folder.
6. **No publishing.** The skill only makes the video; the user uploads `video.mp4` by hand with the texts from `metadata.md`.
7. **Safe and original:** no swear words or rude double meanings in either language (check the slang meaning too), nothing about real people, brands, politics or religion, never copy a famous existing tongue twister word for word.

## The `--cvs` procedure

1. **Immediately** create an empty folder `videos/NNN/` (`NNN` = highest number in `videos/` + 1, three digits, `001` for the first). This reserves the number when several videos run in parallel.
2. **Ask the language. Always, every time, before anything else.** Use AskUserQuestion: "English × which language?" with options like Spanish, French, Italian, German (the user can type another one). Never guess it from earlier videos. **Right after the answer, rename the folder to `NNN-language`**: the language in English, lowercase (`002-polish`). The name never changes later.
3. **Three ideas.** Read `videos/*/dialogue.txt` of earlier videos so a sound family is never reused for the same language. Run the idea gate silently (below), then print exactly this and nothing else (labels in the user's language, words in the languages they belong to):

   ```
   # 1 - <title>
   - Sound: -eño / -eña
   - Trap: dream → sueño, sleepy → sueño
   - Words: little → pequeño, owner → dueño, smiling → risueño, southern → sureño, log → leño, dreams → sueña
   - Tongue twister: El pequeño y risueño dueño sureño sueña que su leño tiene sueño.
   - Translation: The little, smiling, southern owner dreams that their log is sleepy.
   - Score: 10/10

   # 2 - ...
   ```

   Show **only ideas that score 10/10, at least 2** (max 3). Each idea uses a different sound family.
4. **Check, then the Suno package.** After the user picks one, check every word and the tongue twister (see "Translation check") and save `facts.md`. Then save `dialogue.txt`, `script.txt` (same lines, transliterated if non-Latin), `suno.md` (template below, with a **proven sound mix** from `references/sound-presets.md`) and `thumbnail_prompts.md` (see "Thumbnail") into the video folder, and print only this:

   ```
   Style:
   <style>

   Exclude styles:
   <exclude>

   Lyrics:
   <lyrics>

   Thumbnail prompt (9:16, 1080×1920, attach characters/B_closed.png):
   <prompt>

   [costume: exists / missing → offer + ask]

   Now waiting for the Suno song and the thumbnail image in videos/NNN-language/.
   ```
5. **Wait for the track and the thumbnail.** The user makes the track in Suno (Custom mode, Instrumental off) and the thumbnail image, and puts both into `videos/NNN-language/`: the only `.mp3` and the only image (`.png` / `.jpg` / `.jpeg` / `.webp`), any names. Continue when they say it is done (anything that is not a question). Not exactly one `.mp3` or not exactly one image: say what is missing and stop.
6. **Production, no questions** (see "Production"): analyze + cut, costume, stills check, render, final files, metadata. Fix problems yourself. If a key word was not heard or the English line is wrong in the track (`NOT HEARD`), tell the user which second to listen to and ask whether to continue or make a new track in Suno.
7. **Final report** (in the user's language):

   ```
   - Render: <frames>, <length>, 1080×1920, 30 fps, Suno audio
   - Analysis: drop <s>, <BPM> BPM, finale from <s>, cut at <s>; not heard: <none / list>
   - Created: video.mp4, script.txt, metadata.md
   - Costume: <country / none>; cut <s> right after the first chorus (checked, no fade)
   - Thumbnail: on frame 0 (Instagram and TikTok use it as the cover; on YouTube upload it in Studio)
   - [warnings]
   - Upload by hand: video.mp4 + the texts from metadata.md (YouTube, Instagram, TikTok); on YouTube also upload the thumbnail in Studio
   ```

## Writing the idea

### Structure of `dialogue.txt` (fixed, only the words change)

```
A: Bet you can't say this in <Language>.
A: How do you say <trap word> in <Language>?
B: <answer 1>.
A: <trap word 2>.            ← different English word, SAME answer as above
B: <answer 1>.
A: <word>.                   ← then 6 more pairs, one word each
B: <word>.
...
A: Try this.
A: <the English sentence>.
RAP: <the tongue twister>.
```

8 pairs in total (the trap + 7). This lands at ~23 s of dialogue, ~2 s pause, ~3–5 s rap = 30–33 s.

### Rules

- **One sound family:** a clearly audible ending or sound that most target words share (Spanish `-eño/-eña`, `-aña`, `rr`; French `-ouille`, `-eau`, `-ette`; Italian `-ello/-ella`, `-ccio`; German `-tz`, `sch`, `-chen`; Polish `-uszka`; Portuguese `-ão`, `-inho`). Starting points only; the words must still pass the check. A viewer who does not speak the language must **hear** the pattern.
- **The trap pair** is mandatory: one target word with two common English meanings (or two English words with one answer). Without it the idea fails.
- **English words:** one word each, A1–A2, easy to picture (sleepy, little, owner, mud, cat). No proper names.
- **Target words:** real, common, correctly spelled with accents; at least 6 of the 8 answers carry the sound. Prefer words of 2+ syllables: a long row of one-syllable look-alike answers is hard for Suno.
- **Tongue twister:** grammatical, max 14 words (longer only if the user asks), uses at least 6 of the taught words, makes one silly picture. Natural stress rhythm, so it raps well. Own sentence.
- **English sentence:** the honest translation of the twister, simple words, max 14 words. Avoid words Suno may slur into another word ("log" can sound like "love") or read as a cue ("scratches").

### Idea gate (10 points, show only 10/10)

| Points | Test |
| --- | --- |
| 2 | The sound family is clear and repeats in ≥6 answers |
| 2 | The trap pair is real (a dictionary confirms both meanings) and funny |
| 2 | All words are common, correctly spelled and easy to picture |
| 2 | The tongue twister is grammatical, ≤14 words, uses ≥6 taught words and is a funny picture |
| 1 | Never used before for this language (`videos/*/dialogue.txt`) |
| 1 | Raps well: even stress, the sound lands on the beat |

Silently: write 6–8 candidates, score them with reasons, run a critic pass ("would a viewer who does not speak the language hear the pattern?"), fix or drop. Never show weaker ideas.

### Translation check (mandatory, before the Suno package)

Check every word pair, the trap's both meanings and the tongue twister's grammar in a real dictionary (web search): Spanish RAE (dle.rae.es) or Wiktionary; French Larousse or Wiktionary; German Duden; Italian Treccani; otherwise Wiktionary or a university dictionary. Check slang meanings too. Save `facts.md` as `word → meaning → source link → note`. If a word fails, swap it; if the trap fails, drop the idea. Say honestly when the grammar of a sentence could not be confirmed (no native speaker).

### Non-Latin languages (`dialogue.txt`)

Latin transliteration first, then ` | original script` on every `B:` line and the `RAP:` line:

```
B: Dhahab. | ذهب
RAP: Dhahab arnab li-yal'ab … | ذهب أرنب ليلعب …
```

- The `RAP:` original must have the **same number of words** as the transliteration.
- Transliteration: plain Latin letters, no special diacritics. Original: normal everyday spelling. Suno lyrics use the original script (vowel marks help pronunciation).
- `script.txt` stays transliterated.

## Suno package (`suno.md`)

**First pick the sound** with `references/sound-presets.md`: five parts (beat K, host voice A, main voice B, dialogue bed D, rap flow F), **only proven ids**, the whole line different from the 3 latest videos. The classic sound (`K1 A1 B1 D1 F1`) is the base and the immediate fallback when the user says the generations are bad. First line under the title in `suno.md`: `Sound: beat=K? host=A? voice=B? bed=D? flow=F?`.

Then fill every `{…}` slot and `<Language>`. The frame (dialogue first without drums, silence, drop) is what works: rapping from the first second and an audible piano were the two early failures. Keep the filled Style under 1000 characters.

**Style:**
```
comedy podcast skit that turns into a {BEAT_NAME} drop, two male voices, first part is spoken dialogue only, not rapped: {VOICE_A} and {VOICE_B} native <Language> speaker, both talking with confident street swagger, short punchy lines, natural pauses, over almost nothing, {BED}, no drums and no melody during dialogue, tension slowly rises with a subtle riser, short silence, then a sudden beat drop into hard <Language> {BEAT}, the same <Language> voice stays deadpan and raps with {FLOW}, dry upfront vocals, crisp diction, short, no intro
```

**Exclude styles:**
```
piano, keys, guitar, strings, melodic lead, rapping in the dialogue, drums in the dialogue, singing, autotune, choir, pop, EDM, heavy reverb, female vocals, long intro, instrumental solo
```

**Lyrics** (the dialogue.txt lines in this frame):
```
[Spoken Word - talking with rapper swagger, not rapping, no drums, starts immediately]
[Speaker 1: {TAG_A}]
Bet you can't say this in <Language>.
How do you say <trap word> in <Language>?

[Short Pause]

[Speaker 2: <Language>, {TAG_B}]
<answer 1>.

[Spoken - {BED_TAG_1}]
[Speaker 1]
<trap word 2>.
[Speaker 2]
<answer 1>.

[Speaker 1]
<word>.
[Speaker 2]
<word>.

  ... (pairs 3–4 here, then:)

[Spoken - {BED_TAG_2}]
  ... (pairs 5–8)

[Spoken - riser slowly builds, still no drums]
[Speaker 1]
Try this.
<English sentence>.

[Silence]

[Beat Drop - {DRUMS_TAG}]
[Rap Verse - Speaker 2: deadpan, {FLOW_TAG}, no singing]
<twister, first half, ending on the sound>
<twister, second half>!

[End]
```

Break the twister into two lines with commas between the rhyming words (`El pequeño, y risueño, dueño sureño`); Suno raps shorter, punchier pieces. The commas are only for Suno; captions use the clean sentence.

**Tips for the user** (put them under the package in `suno.md`):
- Generate several versions. Pick one where the first question follows the opening line right away, the dialogue is spoken (not rapped), the two voices never swap, every word is there, the drums start only at the drop, and it is ≤ ~36 s (the tail after the rap gets cut).
- The dialogue still raps: in Style replace `both talking with confident street swagger` with `both talking in a cool, relaxed, confident tone`.
- A melody / piano is audible: raise Style Influence (Advanced Options) and generate again.
- Do not use a Suno Persona, Cover or "Reuse prompt" from an earlier song: it brings the old voices back.
- Check Suno's terms for your plan: published videos are commercial use, and the free plan does not allow it.

## Thumbnail (`thumbnail_prompts.md`)

One prompt, always the same layout; only the flag and the language name change. The user generates it (attach `characters/B_closed.png` as the character reference) and puts it into the video folder; the render puts it on **frame 0**, which Instagram and TikTok use as the cover.

- Top to bottom, centred: **flag** of the language's home country (describe stripes and colours exactly) → **language name** in English, ALL CAPS → **the main character with a serious face**, head and upper body.
- Serious face: mouth closed in one flat straight line, no smile, calm half-lidded eyes, low straight eyebrows.
- The same plain background colour as the character images. Everything in the upper 80 %, away from the right edge (app buttons). No other text.

```
Vertical 9:16 YouTube Shorts thumbnail, in exactly the same flat cartoon style, outline and colors as the attached character. Plain solid background in <background colour of the character images>. Centered layout, top to bottom. At the top: a large <country> flag, <stripes and colors>, as a simple flat rectangle with a thick dark outline. Directly below it: the text "<LANGUAGE>" in huge thick white all-caps letters with a thick dark outline and a small drop shadow. Below the text: the character from the attached image, same design, from the waist up, facing the camera, large. The face is completely serious: mouth closed in one flat straight line, no smile, calm half-lidded eyes, low straight eyebrows. Keep the bottom 20% and the right edge free of important details. Only the flag, the text and the character, no other objects, no other text, no watermark.
```

Tip for the user: if the generator misspells the language name, generate without text and add it by hand.

## Production

```
V=videos/NNN-language
mkdir -p $V/work/audio && mv $V/*.mp3 $V/work/audio/suno_original.mp3
$PY $S/analyze_song.py $V/work/audio/suno_original.mp3 $V/dialogue.txt -o $V/work/song.json --trim $V/work/audio/voice.mp3
$PY $S/dress.py <country> $V/work/custom          # only when characters/costumes/<country>/ exists
cd $V/work && ../../../.venv/bin/python ../../../$S/build_song.py --stills
cd $V/work && ../../../.venv/bin/python ../../../$S/build_song.py
cp $V/work/out.mp4 $V/video.mp4 && cp $V/script.txt $V/work/audio/script.txt
```

The first run of `analyze_song.py` downloads the Whisper speech model (a few hundred MB, once).

- **The cut:** `analyze_song.py` cuts at the quietest moment around the end of the last rap word, with no fade. **Always verify it:** Suno may repeat the chorus with almost no gap and the word times can reach into the repeat. Transcribe or look at the audio around the cut; if the last word is clipped or the second round is audible, re-run with `--cut <seconds>`.
- **`analyze_song.py`** prints the cut, the finale start, the drop (with its strength in dB) and the tempo, every line with its times, and `NOT HEARD` words (they get interpolated times). It writes `work/song.json`; the numbers can be edited by hand if a still shows a wrong time, then just re-run the build. The dialogue is transcribed in English; the rap gets a second pass in its own language from the end of the English line (it prints `rap re-heard in its own language: n/m`). If that line is missing, or the finale stills show the main character still sitting with closed eyes while the rap is already heard, the rap start is wrong: fix `finale`, `drop` and the RAP word times in `song.json`.
- **Whisper often glues the first rap word into the pause before the drop** (0.5–0.8 s early): check the first RAP word time; fix it in `song.json` when the mouth moves before the voice.
- **Check the stills** (`work/out_stills/`, one per caption + the pause + the finale beats + the thumbnail frame) before the full render: the right character on screen for each caption, the caption matches the word, an open mouth on spoken words, closed eyes in the pause, drums + rap from the finale on, captions not over a hat. A weak drop (`WARNING`) means Suno made no real drop.
- **`build_song.py`** renders in ~20 s with the Apple hardware encoder. Images come from `work/custom/<name>.png` when present (costume or a per-video fix), otherwise from `characters/`. It stops if the video folder does not have exactly one thumbnail image (`--no-cover` renders without one).

### What the generator does (so you can change it with intent)

- **Thumbnail = frame 0.** The only image in the video folder is fitted to 1080×1920 (a wider 2:3 image loses a little of its sides, keeps its bottom edge, and the missing height is filled at the top with its own background) and replaces the first frame only (33 ms; length and audio timing do not change).
- Hard cut to the speaker ~0.25 s before each line. A silent bored reaction shot of the other character after the first line (when the gap is >1 s). A pause shot (main character, eyes closed) between the English line and the drop.
- Mouths: only inside the word times; **one opening per syllable**, shape from its vowel (a = wide, o/u = o, e/i = half), closed between syllables; syllable borders snap to dips of the voice (drums filtered out). English spellings that break the vowel count go into `ENGLISH` in the script. Only the face area of a variant is pasted onto the base image through a soft mask, so outlines never jitter. Random blinks when the mouth is closed.
- The host gestures (`A_hand`) on lines with ≥6 words, plus a short A line right before one ("Try this.").
- Captions: Avenir Next Demi Bold 60 px, dark ink colour, centred at 33 % of the height (above the characters). Dialogue lines whole, the last English line in 3-word phrases (stays on screen through the pause), the twister in rows of ≤4 words from the finale on, its bottom edge at y = 430.
- Finale: the drum pose swaps on every beat from the drop; the camera jumps every 2 beats between wide, main-character close-up, wide, drummer close-up and medium.

Characters, their 16 files and `characters/config.json`: `references/characters.md`. Costumes: `references/costumes.md`.

## Metadata (`metadata.md`)

Exact structure (one section per platform, ready to copy):

```
# NNN – <Language>

## YouTube
### Title
Bet You Can't Say This In Spanish 😴

### Description
One sound: ñ. Eight easy Spanish words, then all of them in one sentence on the beat. Watch till the drop… 🔁
Comment which language I should do next 👇

#shorts #spanish #tonguetwister #learnspanish #rap

### Tags
shorts, spanish, tonguetwister, learnspanish, rap, languages, funny, cartoon

## Instagram
### Caption
Spanish gets hard when the beat drops. 😴

Sueño, pequeño, dueño, risueño… then all of them in one line. 🥁
Type in the comments which language should be next 👇

#spanish #tonguetwister #learnspanish #rap #languages

## TikTok
### Caption
One bored character, one Spanish tongue twister. 🥁 Which language next? Drop it in the comments.

#spanish #tonguetwister #learnspanish #rap #languages
```

- The **title never starts with an emoji** (one at the end is fine).
- **No challenge lines** in descriptions or captions ("Can you say this?", "Say it 3 times", "Send this to a friend who can…"). The spoken opening line in the video is fine.
- **Every platform asks which language comes next**, worded differently per platform and per video.
- Hashtags are single words; the first YouTube hashtag is `#shorts`. Add the user's own channel hashtag if they have one. Do not paste the same text three times.
