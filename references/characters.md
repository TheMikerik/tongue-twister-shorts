# Your characters (`characters/`)

The videos use **16 flat images** of two characters on one plain background. You make them once (any image generator); every video reuses them. They are **your** characters: this skill ships none, so your channel has its own look.

- **A, the host:** speaks English, cool and a bit cocky, leads the game.
- **B, the main character:** answers in the other language, totally bored and deadpan, until the rap.
- **F, the finale:** both together; the host plays drums, the main character raps at a microphone.

## The 16 files

All PNG, all **the same size** (portrait 9:16, e.g. 752×1344 or 1080×1920), same background colour, characters in the **same place and size** in every image of a group. Only the listed part changes.

| File | What changes compared to `<group>_closed` |
| --- | --- |
| `A_closed` | base: host sitting in an armchair, microphone in front, mouth closed |
| `A_half` | mouth slightly open while talking |
| `A_wide` | mouth wide open mid-word |
| `A_o` | mouth a small round O |
| `A_blink` | eyes closed |
| `A_hand` | one hand raised in a relaxed explaining gesture (rest unchanged) |
| `B_closed` | base: main character sitting in an armchair, microphone in front, mouth closed, bored face |
| `B_half` | mouth slightly open, eyes stay bored |
| `B_wide` | mouth wide open while talking, eyes stay bored |
| `B_o` | mouth a small round O, eyes stay bored |
| `B_blink` | eyes fully closed (also used for the silent pause before the drop) |
| `F_closed` | base: host behind a small drum kit holding sticks (one raised), main character standing at a microphone, mouth closed |
| `F_half`, `F_wide`, `F_o` | only the main character's mouth, like B (`F_wide`: while rapping) |
| `F_drum` | only the host's arms: the other drumstick is down on the snare, the first one up |

### Framing (important)

- Characters fill only the **bottom ~45 %** of the frame; the top ~55 % stays **empty background**. Captions sit there.
- A plain flat background, no room, no floor line. Keep the microphone below the mouth, never over the face.
- Faces big enough: the mouth area is what moves.

### How to make them

1. Make the three base images first (`B_closed`, then `A_closed` with `B_closed` as the style/framing reference, then `F_closed` with both as references). Describe your own characters; keep a flat cartoon style with thick even outlines so small differences between images do not show.
2. Make each variant as an **edit of its base image**, with this prefix:

   `Edit the attached image. Change ONLY this, keep everything else exactly identical: same character, same pose, same position and size in the frame, same outlines, colors, headphones, microphone and background. Change: <the change from the table>. No text, no watermark.`

   For F: `same characters, same poses, same positions and sizes in the frame, same outlines, colors, drums, microphone and background`.
3. Put all 16 into `characters/` with exactly these names.
4. Ask Claude to check them: "check my characters". Claude looks at the images, runs the stills of a test video, and fixes `characters/config.json` if needed.

The generator never keeps the outlines 100 % identical; that is fine. `build_song.py` pastes **only the face area** of each variant onto the base image (through a soft mask), so the body never jitters.

## `characters/config.json`

All optional. Pixel values are in the size of your images.

```json
{
  "face": {"A": [230, 740, 520, 990], "B": [220, 700, 530, 1000], "F": [400, 760, 735, 1015]},
  "keep": {"B": [...], "F": [...]},
  "clear": {"B": {...}, "F": {...}}
}
```

- **`face`**: the box `[left, top, right, bottom]` where mouths and eyes change, per group. Without it the box is found automatically: the biggest solid area that differs between `_closed` and the mouth images, plus room above it for the eyes (blinks). Set it by hand only when the stills show a pasted patch in the wrong place (e.g. a hand that also moved).
- **`keep`** and **`clear`**: only for country costumes, see `costumes.md`.

## Checking a new set

Claude does this when you ask, or on the first `--cvs`:

1. All 16 files exist, same size per group.
2. Run the stills of the first video: open mouths on spoken words, closed eyes in the pause, the right character on screen, captions in the empty top area, not over a head or hat.
3. If a mouth patch shows a wrong area: set `face` for that group.
