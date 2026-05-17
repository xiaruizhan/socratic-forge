#!/usr/bin/env bash
set -euo pipefail

TARGET="${1:-codex}"
REPO_URL="${SOCRATIC_FORGE_REPO_URL:-https://github.com/xiaruizhan/socratic-forge.git}"
REF="${SOCRATIC_FORGE_REF:-main}"

case "$TARGET" in
  codex)
    DEST="${HOME}/.agents/skills"
    ;;
  claude|claude-code)
    DEST="${HOME}/.claude/skills"
    ;;
  *)
    echo "Usage: $0 [codex|claude]" >&2
    exit 2
    ;;
esac

TMP_DIR="$(mktemp -d)"
cleanup() {
  rm -rf "$TMP_DIR"
}
trap cleanup EXIT

git clone --depth 1 --branch "$REF" "$REPO_URL" "$TMP_DIR/socratic-forge" >/dev/null
mkdir -p "$DEST"
for skill_dir in "$TMP_DIR"/socratic-forge/skills/*; do
  [ -d "$skill_dir" ] || continue
  skill_name="$(basename "$skill_dir")"
  rm -rf "$DEST/$skill_name"
  cp -R "$skill_dir" "$DEST/"
done

echo "Installed Socratic Forge skills to $DEST"
echo "Restart your agent session to load the new skills."
