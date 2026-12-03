#!/usr/bin/env bash
# Recreate the practice setup: the NextWork Team Tasks starter repo + Matt Pocock's grilling skills, installed project-scoped.
set -euo pipefail
DEST=${1:-grilling-starter}
git clone -q https://github.com/nextwork-projects/grilling-starter.git "$DEST"
cd "$DEST"
npx -y skills@latest add mattpocock/skills --agent claude-code \
  --skill grill-me grill-with-docs grilling domain-modeling setup-matt-pocock-skills -y
ls .claude/skills
echo "Now run: claude   then  /setup-matt-pocock-skills  and  /grill-me <feature request>"
