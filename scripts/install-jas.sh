#!/usr/bin/env bash
# Install the lesson-design skills (tutor, researcher, diagram-design) into a
# standalone Jas profile, and write the project standards as the profile's
# AGENTS.md. Re-run to update. Run from a clone of lesson-design-skill.
#
# With --project DIR, copy the skills into DIR/.agents/skills/ instead (Jas
# project skills). Use this when a skill must run its bundled scripts: Jas
# refuses shell commands that mention ~/.jas paths, so scripts inside a
# profile skill cannot run.
#
# Usage: scripts/install-jas.sh [--profile NAME | --project DIR]
set -euo pipefail

DEFAULT_PROFILE="lesson-design"
SKILLS=(tutor researcher diagram-design)
MARKER="<!-- managed by lesson-design-skill scripts/install-jas.sh; re-run it to update -->"
PROJECT_MARKER=".installed-by-lesson-design-skill"

usage() {
  echo "usage: $(basename "$0") [--profile NAME | --project DIR]   (default profile: $DEFAULT_PROFILE)"
}

die() {
  echo "install-jas: $*" >&2
  exit 1
}

profile="$DEFAULT_PROFILE"
project=""
while [ $# -gt 0 ]; do
  case "$1" in
    --profile)
      [ $# -ge 2 ] && [ -n "$2" ] || { usage >&2; exit 2; }
      profile="$2"
      shift 2
      ;;
    --project)
      [ $# -ge 2 ] && [ -n "$2" ] || { usage >&2; exit 2; }
      project="$2"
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

repo="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
standards="$repo/skills/tutor/references/project-standards.md"
for skill in "${SKILLS[@]}"; do
  [ -f "$repo/skills/$skill/SKILL.md" ] || die "missing $repo/skills/$skill/SKILL.md"
done
[ -f "$standards" ] || die "missing $standards"

if [ -n "$project" ]; then
  [ -d "$project" ] || die "project folder not found: $project"
  target="$(cd "$project" && pwd)/.agents/skills"
  # Refuse before changing anything if a skill folder belongs to someone else.
  for skill in "${SKILLS[@]}"; do
    if [ -e "$target/$skill" ] && [ ! -f "$target/$skill/$PROJECT_MARKER" ]; then
      die "$target/$skill exists and was not installed by this script; move it aside first"
    fi
  done
  mkdir -p "$target"
  for skill in "${SKILLS[@]}"; do
    rm -rf "${target:?}/$skill"
    cp -a "$repo/skills/$skill" "$target/$skill"
    echo "Installed by lesson-design-skill scripts/install-jas.sh; re-run it to update." > "$target/$skill/$PROJECT_MARKER"
  done
  echo "Installed ${SKILLS[*]} as project skills in $target."
  echo "Jas loads them once the project is trusted (accept the prompt, or run: jas --trust-project)."
  exit 0
fi

command -v jas >/dev/null 2>&1 || die "jas not found on PATH; install Jas first"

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
