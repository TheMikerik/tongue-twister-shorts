# Sound presets

Each Suno Style prompt combines **five parts**, one from each table below: the beat of the drop (K), the host's voice (A), the main character's voice (B), the quiet bed under the dialogue (D) and the rap flow (F).

## Rules (mandatory)

**The classic sound comes first, variety second.** The classic sound is `beat=K1 host=A1 voice=B1 bed=D1 flow=F1`; its full Style text is at the bottom of this file.

1. **Use only proven ids.** These produced usable Suno tracks in real videos:

   | table | proven ids |
   | --- | --- |
   | K beat | K1, K2, K3, K4 |
   | A host | A1, A2, A3 |
   | B voice | B1, B2, B5 |
   | D bed | D1, D2, D3, D4 |
   | F flow | F1, F2, F3 |

   Every other id is **blocked**. Never pick it and never invent a new preset or new Style wording on your own. A blocked or new id may be tried only when the user explicitly asks for an experiment; it becomes proven (add it to the table above) only after a track made with it reaches a finished video.
2. Read the `Sound:` line of the **3 latest** song videos (`videos/*/suno.md`) **right before writing `suno.md`** (other videos can be in progress at the same time). For the first videos of a project, start with the classic sound.
3. The whole `Sound:` line must differ from all 3. In every table prefer an id the **previous** video did not use. If variety and a proven id collide, the proven id wins.
4. Write the line at the top of the new `suno.md`: `Sound: beat=K1 host=A1 voice=B1 bed=D1 flow=F1`.
5. **The user says the generations are bad:** switch the whole package to the **classic sound** at once (below, language swapped, with its lyric tags). Do not tune or remix the failed mix. If the classic sound was already used and is still bad, the problem is probably the words: ask what is wrong and offer another idea.

Known failure: the mix `K4 A6 B4 D2 F4` gave no usable track in many generations (A6, B4 and F4 had never been used before). The main character's voice is never high-pitched.

All beats stay between **130 and 175 BPM** with a **heavy low-end drop**: `analyze_song.py` reads tempos of 110–180 (a slower one gets doubled and the camera cuts too fast) and finds the drop by the jump in the bass. The host always speaks English, the main character is always **bored and deadpan**. Both are male voices.

## K: beat of the drop

| id | `{BEAT_NAME}` (goes in "turns into a … drop") | `{BEAT}` | `{DRUMS_TAG}` |
| --- | --- | --- | --- |
| K1 | hard rap | trap rap, 150 BPM half-time, booming 808 bass, punchy kick, snappy snare, fast rolling hi-hats | full 808 trap drums |
| K2 | UK drill | UK drill, 142 BPM, sliding 808 bass, skippy hi-hats, syncopated snare | sliding 808 drill drums |
| K3 | phonk | phonk, 130 BPM, distorted booming bass, dry cowbell hits, crunchy kick and clap | distorted phonk drums |
| K4 | Jersey club | Jersey club rap, 140 BPM, bouncy triplet kick, sharp claps, deep bass hits | bouncing Jersey club drums |
| K5 | grime | grime, 140 BPM, buzzing square sub bass, hard snare, sparse choppy drums | hard grime drums |
| K6 | Miami bass | Miami bass, 135 BPM, huge booming 808 kick, electro snare, fast claps | booming Miami bass drums |
| K7 | breakbeat | drum and bass rap, 170 BPM, chopped breakbeat, heavy rolling sub bass | fast breakbeat drums |
| K8 | crunk | crunk, 150 BPM half-time, stomping kick, loud gang claps, thick 808 bass | stomping crunk drums |

## A: producer voice (English)

| id | `{VOICE_A}` | `{TAG_A}` |
| --- | --- | --- |
| A1 | a cheerful playful American English speaker | cheerful English |
| A2 | a smooth deep late-night radio DJ speaking American English | smooth deep radio DJ, English |
| A3 | a loud high-energy game show host speaking English | excited game show host, English |
| A4 | a fast-talking nerdy American with a high bright voice | fast nerdy English, high voice |
| A5 | a super relaxed West Coast surfer speaking English | laid-back surfer English |
| A6 | a cocky London guy with a British accent | cocky British English |

## B: main character's voice (target language)

| id | `{VOICE_B}` ("native <Language> speaker" follows) | `{TAG_B}` |
| --- | --- | --- |
| B1 | a deadpan bored low-voiced | bored, low and cool |
| B2 | a deadpan bored gravelly raspy-voiced | bored, gravelly and raspy |
| B3 | a sleepy bored nasal-voiced, clear diction, | sleepy, bored, nasal |
| B4 | a flat unimpressed high-pitched nasal | flat, high nasal, unimpressed |
| B5 | a very deep slow-voiced, completely unimpressed | very deep, slow, unimpressed |
| B6 | a tired deadpan dry half-whispering, clear diction, | tired dry half-whisper |

## D: bed under the dialogue (never drums, never melody)

| id | `{BED}` | `{BED_TAG_1}` | `{BED_TAG_2}` |
| --- | --- | --- | --- |
| D1 | only a quiet deep sub bass pulse and sparse finger snaps | quiet sub bass pulse | finger snaps, a little more tension |
| D2 | only soft vinyl crackle and sparse rimshot clicks | soft vinyl crackle | rimshot clicks, a little more tension |
| D3 | only a ticking clock and a low heartbeat thump | ticking clock | heartbeat thump, a little more tension |
| D4 | only a low dark drone and sparse single hand claps | low dark drone | single hand claps, a little more tension |
| D5 | only quiet tape hiss and a soft low 808 hum | tape hiss and low hum | 808 hum rising, a little more tension |
| D6 | only water drop sounds and a quiet deep rumble | water drops | deep rumble, a little more tension |

## F: rap flow

| id | `{FLOW}` | `{FLOW_TAG}` |
| --- | --- | --- |
| F1 | a tight staccato flow | fast staccato flow |
| F2 | a rolling triplet flow | rolling triplet flow |
| F3 | a bouncy chanting flow | bouncy chant flow |
| F4 | a hard punchy flow, each word hit on the beat | hard punchy flow |
| F5 | a smooth fast flow that stays calm and low-effort | calm effortless fast flow |

## The classic sound (K1 A1 B1 D1 F1), full Style text

```
comedy podcast skit that turns into a hard rap drop, two male voices, first part is spoken dialogue only, not rapped: a cheerful playful American English speaker and a deadpan bored low-voiced native <Language> speaker, both talking with hip-hop swagger, laid-back street cadence, short punchy lines, natural pauses, over almost nothing, only a quiet deep sub bass pulse and sparse finger snaps, no drums and no melody during dialogue, tension slowly rises with a subtle riser, short silence, then a sudden beat drop into hard <Language> trap rap, 150 BPM half-time, booming 808 bass, punchy kick, snappy snare, fast rolling hi-hats, the same deadpan <Language> voice raps with a tight staccato flow, dry upfront vocals, crisp diction, short, no intro
```

Lyric tags of the classic sound: `[Speaker 1: cheerful English]`, `[Speaker 2: <Language>, bored, low and cool]`, `[Spoken - quiet sub bass pulse]`, `[Spoken - finger snaps, a little more tension]`, `[Beat Drop - full 808 trap drums]`, `[Rap Verse - Speaker 2: deadpan, fast staccato flow, no singing]`.
