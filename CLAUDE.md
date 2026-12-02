# CLAUDE.md — Agent Handoff (UNSE — tentative name)

## What this project is

A unified neural-signal engine (ingest → flatten → decode) for brain-computer
interfaces. **Planning stage:** the docs are complete and current; the code is
empty scaffolding (no logic has been written yet).

## Read these first (in order)

1. `docs/PLAN.md` — the master plan: phases, tech stack, repository layout
2. `docs/LOG.md` — the development log; the latest entries give current status
3. `docs/FOLDER_GUIDE.md` — what every folder is for, in plain English

## Conventions

- Every work session ends with a dated entry appended to `docs/LOG.md`
  (what was decided / done / next).
- `docs/` is the source of truth. Point to it — never duplicate it in other
  files (the project's own "zero duplicated logic" rule, applied to docs).

## CRITICAL open item — the name is TENTATIVE

- "UNSE" (Unified Neural Signal Engine) is a placeholder. The owner will
  choose the final name. The previous name ("NOUS") was dropped because it
  clashed with NOUS Research.
- Apply the final name **before** Phase 1 scaffolding — after that, the name
  lands in `pyproject.toml`, import statements, and the CLI command, and every
  later rename gets more expensive.
- Proven rename procedure (2026-12-01): rename root + `unse/` package folders,
  case-insensitive scrub of all docs, append a `LOG.md` entry.

## Current status (2026-12-01)

- Rename complete; all materials intact. Structure on disk matches the layout
  tree in `docs/PLAN.md`. Repository initialized for public release (2026-12-02):
  `README.md`, `pyproject.toml` (metadata stub), and `.gitignore` exist at root.
- Next: **Phase 1 — package scaffold + Universal Signal Object**
  (`unse/core/`, see `docs/PLAN.md`). No tests or lint config exist yet —
  Phase 1 step 1 creates them (and replaces the `pyproject.toml` stub with
  the real scaffold).
