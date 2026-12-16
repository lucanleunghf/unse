# CLAUDE.md — Agent Handoff (UNSE — tentative name)

## What this project is

A unified neural-signal engine (ingest → flatten → decode) for brain-computer
interfaces. **Planning stage:** the docs are complete and current; the code is
empty scaffolding (no logic has been written yet).

The model layer is deliberately separate from the engine: foundation models
(e.g. Meta's Universal Brain Model, Dec 2026) are guests behind the engine's
interface — bundled default, BYOK, verticals. See `docs/MODELS.md`.

## Read these first (in order)

1. `docs/PLAN.md` — the master plan: phases, tech stack, repository layout
2. `docs/MODELS.md` — the model layer: how UNSE relates to foundation models
3. `docs/LOG.md` — the development log; the latest entries give current status
4. `docs/FOLDER_GUIDE.md` — what every folder is for, in plain English

## Conventions

- Every work session ends with a dated entry appended to `docs/LOG.md`
  (what was decided / done / next).
- `docs/` is the source of truth. Point to it — never duplicate it in other
  files (the project's own "zero duplicated logic" rule, applied to docs).

## Session protocol (the relay)

Every session, in order:

1. Read the tail of `docs/LOG.md` — current status lives in the last entry.
2. `git pull` — the repo is the transport between agent legs.
3. Work in small green increments; never leave a file half-done at a stopping
   point.
4. Append a dated `docs/LOG.md` entry.
5. `git push`.

Sessions end at milestone boundaries. Any agent (Claude Code, opencode, any
model) booting in this folder follows the same protocol — the handoff is the
repo, never a session.

## CRITICAL open item — the name is TENTATIVE

- "UNSE" (Unified Neural Signal Engine) is a placeholder. The owner will
  choose the final name. The previous name ("NOUS") was dropped because it
  clashed with NOUS Research.
- Apply the final name **before** Phase 1 scaffolding — after that, the name
  lands in `pyproject.toml`, import statements, and the CLI command, and every
  later rename gets more expensive.
- Proven rename procedure (2026-12-01): rename root + `unse/` package folders,
  case-insensitive scrub of all docs, append a `LOG.md` entry.

## Current status (2026-12-15)

- Rename complete; all materials intact. Structure on disk matches the layout
  tree in `docs/PLAN.md`. Repository initialized for public release (2026-12-02):
  `README.md`, `pyproject.toml` (metadata stub), and `.gitignore` exist at root.
- Model-layer positioning refresh complete (2026-12-15, post-Meta-UBM release):
  `docs/MODELS.md` added, PLAN/README updated, Phase 4X registered as a dated
  extension. No code changes.
- Next: **Phase 1 — package scaffold + Universal Signal Object**
  (`unse/core/`, see `docs/PLAN.md`). No tests or lint config exist yet —
  Phase 1 step 1 creates them (and replaces the `pyproject.toml` stub with
  the real scaffold).
