# Improve AI Answers with /grill-me

> 📚 **NextWork learning project.** This is a practice project I built while working through NextWork's [Improve AI Answers with /grill-me](https://nextwork.ai/projects/01245ecc-5a80-4387-a558-e58deb819405) guide. It is part of my **Learning** portfolio and is fully separate from my production projects.

**Category:** Learning › Claude Code  
**Status:** ✅ Completed

## Overview

Vague requests ("notify users when important things happen") produce vague code. The grilling skills make the agent interview you first. `/grill-me` asks the frontier questions, and `/grill-with-docs` also writes the settled vocabulary into `CONTEXT.md`, so the next agent doesn't have to rediscover it.

## Summary

I installed Matt Pocock's grilling skills into the Team Tasks starter repo and ran `/grill-me` on the notifications request, steering it with my answers. `/grill-with-docs` then wrote a CONTEXT.md glossary (Notification, Important Event, Recipient, Actor, Mention, Unread/Read). For the secret mission, a fresh session with no history rebuilt the model from CONTEXT.md and wrote an 8-step implementation plan in the same terms.

The checks behind this are in [`docs/verification.txt`](docs/verification.txt).

## Skills & tools

Claude Code, Agent skills, Requirements interviews, Domain modeling, Context engineering

## What I built

- `setup.sh`: clones the NextWork Team Tasks starter and installs the five grilling skills project-scoped with `npx skills add mattpocock/skills`.
- `docs/claude-code-session.md`: the full transcripts. Session 1 is `/grill-me` with my steering answers, session 2 is `/grill-with-docs`, and session 3 is the fresh-agent handoff (secret mission).
- `artifacts/CONTEXT.md`: the glossary `/grill-with-docs` wrote.
- `artifacts/IMPLEMENTATION-PLAN.md`: the plan a fresh agent wrote from CONTEXT.md alone.
- `artifacts/skills-lock.json`: exactly which skill versions were installed.

## How to run

```bash
bash setup.sh            # starter repo + skills
cd grilling-starter && claude
/setup-matt-pocock-skills   # optional one-time config for the other Pocock skills; grilling doesn't need it
/grill-me We need to add notifications to the app. Users should be notified when important things happen.
/grill-with-docs <same request>
```
Check the saved artifacts with `python3 check_artifacts.py`.

## Verification

I ran the verification command on 2026-12-02. The full output is in [`docs/verification.txt`](docs/verification.txt).

```bash
python3 check_artifacts.py
```

## Notes

**Model substitution:** the guide uses Claude Code with a Claude subscription. I don't have a Claude account, so I ran the real Claude Code CLI (v2.1.335) headlessly and pointed it at a substitute model, either a local Ollama model or a free OpenRouter model, through the Anthropic-compatible API (`ANTHROPIC_BASE_URL`). Claude Code's skills, hooks, settings, and tools behave the same; only the model answering is different. The full session transcript is in `docs/claude-code-session.md`. The first `/grill-me` round asked about the tech stack instead of reading the repo, so my steering answer told it to read `server.js` and `src/`. After that it found the existing event system and asked only the mention-parsing question, which is the steer-the-agent moment the guide wants you to notice.

---

Original project: <https://nextwork.ai/projects/01245ecc-5a80-4387-a558-e58deb819405> · Part of my NextWork Learning portfolio ([hub](https://github.com/SFitz911/nextwork-portfolio)).
