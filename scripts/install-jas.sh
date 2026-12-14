#!/usr/bin/env bash
# Install the lesson-design skills (tutor, researcher, diagram-design) into a
# standalone Jas profile, and write the project standards as the profile's
# AGENTS.md. Re-run to update. Run from a clone of lesson-design-skill.
#
# Usage: scripts/install-jas.sh [--profile NAME]
set -euo pipefail

DEFAULT_PROFILE="lesson-design"
SKILLS=(tutor researcher diagram-design)
MARKER="<!-- managed by lesson-design-skill scripts/install-jas.sh; re-run it to update -->"

usage() {
  echo "usage: $(basename "$0") [--profile NAME]   (default profile: $DEFAULT_PROFILE)"
}

die() {
  echo "install-jas: $*" >&2
  exit 1
}

profile="$DEFAULT_PROFILE"
while [ $# -gt 0 ]; do
  case "$1" in
    --profile)
      [ $# -ge 2 ] && [ -n "$2" ] || { usage >&2; exit 2; }
      profile="$2"
      shift 2
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      usage >&2
      exit 2
      ;;
  esac
done

command -v jas >/dev/null 2>&1 || die "jas not found on PATH; install Jas first"

repo="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
standards="$repo/skills/tutor/references/project-standards.md"
for skill in "${SKILLS[@]}"; do
  [ -f "$repo/skills/$skill/SKILL.md" ] || die "missing $repo/skills/$skill/SKILL.md"
done
[ -f "$standards" ] || die "missing $standards"

profile_dir="${JAS_HOME:-$HOME/.jas}/profiles/$profile"
agents="$profile_dir/AGENTS.md"

# Refuse before changing anything if AGENTS.md belongs to someone else.
if [ -f "$agents" ] && [ "$(head -n 1 "$agents")" != "$MARKER" ]; then
  die "$agents exists and was not written by this script; move it aside or choose another --profile"
fi

if [ ! -d "$profile_dir" ]; then
  jas profile new "$profile" >/dev/null
fi

mkdir -p "$profile_dir/skills"
for skill in "${SKILLS[@]}"; do
  rm -rf "${profile_dir:?}/skills/$skill"
  cp -a "$repo/skills/$skill" "$profile_dir/skills/$skill"
done

{ echo "$MARKER"; cat "$standards"; } > "$agents"

echo "Installed ${SKILLS[*]} into Jas profile '$profile' ($profile_dir)."
echo "Use it with: jas profile use $profile   (or per session: jas --profile $profile)"
