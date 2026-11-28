# tongue-twister-shorts: a Claude Code skill for language rap Shorts

Make 30-second vertical videos like this: a cool host asks a bored cartoon character how to say simple English words in another language. Every answer shares one funny sound. At the end the words become one tongue twister, the beat drops, and the bored character raps it.

You type `--cvs`, pick a language and an idea, make the song in Suno and a thumbnail, and Claude builds the video: word timing, lip sync, cuts, captions, beat-synced camera, country costume, metadata for YouTube, Instagram and TikTok. You upload the finished video yourself.

**Your characters are not included.** You draw (generate) your own two characters once, so your channel has its own look.

## What you need

- A **Mac** (the render uses macOS fonts and Apple's hardware video encoder)
- [VS Code](https://code.visualstudio.com) and [Claude Code](https://claude.com/claude-code)
- [Homebrew](https://brew.sh), then `brew install ffmpeg python`
- A [Suno](https://suno.com) account for the songs (published videos are commercial use: check your plan)
- Any image generator for your characters, costumes and thumbnails

## Install

1. Create an empty folder for your project and open it in VS Code.
2. Inside it, create the folder `.claude/skills/` and put this `tongue-twister-shorts` folder there:

   ```
   your-project/
     .claude/skills/tongue-twister-shorts/   ← this folder
   ```
3. Open the VS Code terminal in your project folder and run:

   ```
   bash .claude/skills/tongue-twister-shorts/scripts/setup.sh
   ```

   It checks your Mac, installs the Python packages into `.venv/`, and creates `characters/` and `videos/`.
4. Make your **16 character images** and put them into `characters/`. What they are and how to make them: [references/characters.md](references/characters.md). Then start Claude Code (`claude`) in the project folder and ask: "check my characters".
5. Type `--cvs`.

## Making a video

1. `--cvs` → Claude asks which language, then shows 2–3 ideas (only ones that pass its 10-point checklist).
2. Pick one. Claude checks every translation in dictionaries (`facts.md`), then gives you the **Suno style, exclude styles and lyrics** and a **thumbnail prompt**.
3. In Suno (Custom mode, Instrumental off) paste the three parts and generate. Pick a take where every word is there, the dialogue is spoken and the beat starts only at the drop. It often takes 2–3 tries.
4. Make the thumbnail. Put the `.mp3` and the image into the video folder and tell Claude you're done.
5. Claude cuts the song right after the first rap, finds every word and the beat drop, dresses your character in the country's costume (if you have one), checks still frames and renders the video in about 20 seconds. You get `video.mp4` and `metadata.md` (title, description, captions and hashtags for each platform) in the video folder.
6. **Watch it before you post it.** A dictionary check is not a native speaker. Then upload `video.mp4` by hand with the texts from `metadata.md`.

## Country costumes (optional)

One image per country (three clothing pieces), made once and reused. See [references/costumes.md](references/costumes.md).

## Files

| Path | What |
| --- | --- |
| `SKILL.md` | the instructions Claude follows |
| `references/` | sound presets for Suno, character and costume guides |
| `scripts/analyze_song.py` | word timing, beat drop, tempo, the hard cut after the first chorus |
| `scripts/build_song.py` | the render (lip sync, cuts, captions, finale camera, thumbnail on frame 0) |
| `scripts/dress.py` | puts a country costume on your character |
| `scripts/setup.sh` | one-time setup |
| `templates/` | starting files for `characters/config.json` and costumes |
