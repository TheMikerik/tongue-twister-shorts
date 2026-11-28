# Country costumes (`characters/costumes/<country>/`)

The main character wears the typical clothing of the language's country in the video (beret and striped shirt for French, Lederhosen for German...). It is one image per country, made once and reused for free. The thumbnail keeps the normal main character.

## Files per country

```
characters/costumes/france/
  sheet.png     the three clothing pieces
  place.json    where each piece goes on the character images
```

### `sheet.png`

One image (16:9 works well) with **three separate pieces, left to right**: the outfit for the **seated** pose (B), the outfit for the **standing** pose (F), the **hat** or headwear. Transparent or a plain flat background, pieces not touching. Same flat cartoon style and outline as your characters.

Prompt for the image generator (attach `characters/B_closed.png` and `characters/F_closed.png` as references):

```
A clean costume sheet in the same flat cartoon style as the attached characters (same outline thickness and colors style). Three separate clothing items on a plain flat white background, not touching, left to right: 1) <outfit> sized for the seated character in the first reference (upper body and lap), 2) the same <outfit> sized for the standing character in the second reference (upper body), 3) <hat>. Only the clothes, no body, no head, no hands, no text, no shadow on the background.
```

Name real typical clothing of the country (not just flag colours), and no religious head coverings or caricatures. **Image generation can cost money or credits: Claude always asks before generating anything through a connected tool.**

### `place.json`

Boxes `[left, top, right, bottom]` in pixels of your character images, for B (seated) and F (standing). `hat` can be left out.

```json
{"B": {"robe": [233, 968, 524, 1192], "hat": [284, 601, 476, 700]},
 "F": {"robe": [398, 978, 686, 1206], "hat": [455, 660, 631, 752]}}
```

Copy the one from a previous country (or `templates/place.json`), run `dress.py`, look at the result, adjust. Claude does this by looking at the dressed images.

## `characters/config.json`: `keep` and `clear` (once per character set)

The outfit is pasted **over** the body, so everything that must stay in front of it has to be listed once in `keep`: the head, the headphones, the microphone and its stand, arms and hands. Shapes, in pixels of your images:

```json
"keep": {
  "B": [
    {"ellipse": [229, 695, 531, 991]},
    {"box": [345, 998, 408, 1092], "r": 30},
    {"line": [[262, 1040], [240, 1062], [218, 1092]], "w": 12}
  ],
  "F": [ ... ]
}
```

- `ellipse`: `[x0, y0, x1, y1]` (head, hands, ear cups)
- `box`: `[x0, y0, x1, y1]` with corner radius `r` (microphone, stand)
- `line`: points with width `w` (thin arms)

`clear` (optional): pixels of the old clothes that are inside a keep shape but should disappear, by colour, never above `below_y` (so the face and teeth stay):

```json
"clear": {"B": {"min": [185, 0, 185], "below_y": 990}, "F": {"min": [185, 0, 185], "below_y": 1004}}
```

(`min` / `max` are per-channel RGB limits; the example removes a white coat.)

Claude builds `keep` by looking at `B_closed.png` and `F_closed.png`, then checks the dressed images and the stills.

## Use

```
.venv/bin/python .claude/skills/tongue-twister-shorts/scripts/dress.py france videos/NNN-language/work/custom
```

It writes the 10 dressed images (B_*, F_*) into the video's `work/custom/`, where `build_song.py` picks them up. Run it before the stills.
