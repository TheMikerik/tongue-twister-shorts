#!/usr/bin/env bash
# One-time setup for the tongue-twister-shorts skill. Run it from your project folder:
#   bash .claude/skills/tongue-twister-shorts/scripts/setup.sh
set -euo pipefail
SKILL="$(cd "$(dirname "$0")/.." && pwd)"
ROOT="$(cd "$SKILL/../../.." && pwd)"
[[ "$(basename "$(dirname "$SKILL")")" == "skills" ]] || { echo "Put this folder into <your-project>/.claude/skills/ first (see README.md)."; exit 1; }
cd "$ROOT"
ok() { printf "  \033[32mOK\033[0m  %s\n" "$1"; }
bad() { printf "  \033[31m!!\033[0m  %s\n" "$1"; FAIL=1; }
FAIL=0
echo "tongue-twister-shorts setup in $ROOT"

[[ "$(uname)" == "Darwin" ]] && ok "macOS" || bad "macOS is required (system fonts + Apple hardware video encoder)"
command -v ffmpeg >/dev/null && ok "ffmpeg" || bad "ffmpeg missing: brew install ffmpeg"
command -v ffprobe >/dev/null && ok "ffprobe" || bad "ffprobe missing: brew install ffmpeg"
ffmpeg -hide_banner -encoders 2>/dev/null | grep -q h264_videotoolbox && ok "h264_videotoolbox encoder" || bad "ffmpeg has no h264_videotoolbox (install ffmpeg with Homebrew)"
for f in "/System/Library/Fonts/Avenir Next.ttc" "/System/Library/Fonts/Supplemental/Arial Unicode.ttf"; do
  [[ -f "$f" ]] && ok "font $(basename "$f")" || bad "font missing: $f"
done

PY="$(command -v python3 || true)"
if [[ -z "$PY" ]]; then bad "python3 missing: brew install python"; else
  "$PY" -c 'import sys; sys.exit(sys.version_info < (3, 10))' && ok "python $("$PY" -V 2>&1 | cut -d' ' -f2)" || bad "python 3.10+ needed"
fi
[[ $FAIL == 1 ]] && { echo "Fix the items above, then run this again."; exit 1; }

if [[ ! -x .venv/bin/python ]]; then "$PY" -m venv .venv && ok "created .venv"; fi
.venv/bin/python -m pip install -q --upgrade pip
.venv/bin/python -m pip install -q -r "$SKILL/scripts/requirements.txt" && ok "python packages (numpy, scipy, pillow, faster-whisper)"

mkdir -p characters/costumes videos
[[ -f characters/config.json ]] || cp "$SKILL/templates/config.json" characters/config.json
ok "folders characters/ and videos/"

missing=()
for g in A_closed A_half A_wide A_o A_blink A_hand B_closed B_half B_wide B_o B_blink F_closed F_half F_wide F_o F_drum; do
  [[ -f "characters/$g.png" ]] || missing+=("$g")
done
if (( ${#missing[@]} )); then
  echo
  echo "Next: put your 16 character images into characters/ (see $SKILL/references/characters.md)."
  echo "Missing: ${missing[*]}"
else
  ok "all 16 character images found"
  echo "Ready. Open Claude Code in this folder and type: --cvs"
fi
