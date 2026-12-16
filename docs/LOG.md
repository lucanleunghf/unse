# UNSE — Development Log

## 2026-11-05
- **Planning complete.** Scope locked: universal neural signal abstraction layer (ingest → flatten → decode), evolved from the original idea documents (see `.src/`; one internal document is excluded from the public repo).
- **Key decisions:**
  - Language: Python-first with production-grade engineering (strict typing, uv, pyright, ruff, pytest). Rust hot-path deferred behind clean interface boundary.
  - Interfaces: Python library + Typer CLI + FastMCP server for AI agents (hybrid: deterministic DSP + autoML decoder search the agent can guide).
  - Build order: core vertical slice first (USO → ingestion → flatten → benchmark), MCP layer last.
  - **Phase 4 framed as controlled 3-arm experiment** (flatten-on / flatten-off / raw-MNE baseline) — honest reporting regardless of outcome.
- **Repo arranged:** `unse/{core,ingest,flatten,decode,mcp,cli}`, `benchmarks/{data,results}`, `tests/`, `docs/`, `assets/`, `.src/` (original planning docs).
- **Status:** plan approved, structure created. Next: Phase 1 — scaffold package + Universal Signal Object.
- **Added `docs/FOLDER_GUIDE.md`:** plain-English table of contents explaining every folder's purpose for non-engineers.
- **Added `docs/PLAN_PLAIN_ENGLISH.md`:** the full 5-phase plan elaborated in plain English — problem statement, the flattening "big bet" and its 3-arm contest, per-phase goals with "done when" criteria, build-order rationale, and honest risk table. Linked from FOLDER_GUIDE.

## 2026-11-05 (session 2)
- **Identity settled:** UNSE is an **engine + library** — never an "app," not an AI "skill." Interfaces: library, CLI, API, MCP tools, dashboard. Positioning line: *"a reproducible neural-signal engine — accessible as a library, CLI, API, AI-agent toolkit, and dashboard."* Vocabulary section added to PLAN.md; "How to Talk About UNSE" section added to PLAN_PLAIN_ENGLISH.md.
- **Phase 6 approved: Signal Inspector Dashboard** (`unse/dashboard/`, folder created). FastAPI + web frontend; views: Ingest / Inspect / Flatten (before-after) / Decode (contest scoreboard). Rules: dashboard only visualises the engine (zero duplicated logic); every view carries a reproducibility footer (input hash + op chain). Est. 1–2 weeks post-Phase 5.
- **Docs updated:** PLAN.md (terminology, Phase 6, layout), PLAN_PLAIN_ENGLISH.md (identity + Phase 6 plain English), FOLDER_GUIDE.md (dashboard row).
- **Status:** all planning docs current. Next: Phase 1 implementation — package scaffold + Universal Signal Object.

## 2026-12-01
- **Project renamed: formerly NOUS → now UNSE (Unified Neural Signal Engine).** Root folder is now `unified-neural-signal-engine/`; main package folder `unse/{core,ingest,flatten,decode,mcp,cli,dashboard}`. The two folder renames were done in an earlier session; this session verified all materials intact and completed the rebrand.
- **Rebrand scrub applied everywhere:** PLAN.md (title, terminology, layout tree, phase paths, `.unse` persistence format), PLAN_PLAIN_ENGLISH.md, FOLDER_GUIDE.md (folder refs + TOC anchor), this log's earlier entries, and the `.src/` originals (both files renamed and rebranded). No code or `pyproject.toml` existed yet, so nothing else referenced the old name.
- **Status:** rename complete; all materials intact. Next: Phase 1 implementation — package scaffold + Universal Signal Object.

## 2026-12-01 (session 2)
- **Agent handoff created:** `CLAUDE.md` in the repo root — a thin router (doc read order, session-log discipline, the tentative-name open item, current status). It deliberately points to `docs/` rather than duplicating it, per the project's own zero-duplication rule.
- **FOLDER_GUIDE.md tidied:** added the `CLAUDE.md` row to the root-files table; noted the other three root files (`pyproject.toml`, `README.md`, `.gitignore`) are planned for Phase 1 and not yet present; fixed the workshop count (seven — `dashboard/` is the seventh).
- **Housekeeping:** deleted the root `.DS_Store` (stale Finder metadata) so no hidden file carries traces of old folder names.
- **Status:** folder structure matches the layout tree in `PLAN.md`. Next: Phase 1 implementation — package scaffold + Universal Signal Object.

## 2026-12-02
- **Public release prep.** Repository initialized for publication as a public GitHub repo (protected public: docs-only, planning stage, no license granted).
- **Root files added:** `README.md` (front door — planning-stage labeled, author attribution), `pyproject.toml` (metadata stub only: name `unse`, v0.0.1, no dependencies, nothing buildable), `.gitignore`.
- **Excluded from version control:** `.src/meta-hackathon-project-UNSE-proposal.md` (internal application draft — personal/strategic content; kept on disk, gitignored). `.src/project-UNSE-hypothesis.md` remains included.
- **References to the excluded document generalized** in this log and `FOLDER_GUIDE.md`; the hackathon-origin mention was removed from the public history.
- `.gitkeep` added to `benchmarks/data/`, `benchmarks/results/`, `assets/` to preserve the layout tree; `benchmarks/data/` contents stay ignored (large datasets).
- **Status:** planning stage, unchanged — Phase 1 implementation is still the next step.

## 2026-12-04
- **README: AI-first design line added.** First paragraph now states the engine is designed AI-first — accessible as a library, CLI, API, and agent tools (MCP) — so an autonomous agent can build, operate, and tune it. Aligns the public front door with the design docs' agent-toolkit identity (PLAN.md interfaces) ahead of the Kimi for Science application, which cites the AI-first design and the FastMCP layer.
- **Status:** planning stage, unchanged — Phase 1 implementation is still the next step.

## 2026-12-04 (session 2)
- **Codespace environment added.** `.devcontainer/devcontainer.json` — Python 3.11 image, Node 20, postCreate installs the Claude Code + opencode CLIs plus the PLAN.md tool stack (uv, ruff, pyright, pytest). Any new or rebuilt codespace boots ready. Credentials stay out of the repo: `ANTHROPIC_AUTH_TOKEN` and `ANTHROPIC_BASE_URL` live as GitHub Codespaces secrets, injected as environment variables at creation (backend: Claude via Alibaba Model Studio).
- **`opencode.json` added (V1 engine shape):** opencode 1.19.x reads the V1 config — `provider.anthropic.options.baseURL` (literal endpoint including `/v1`, the AI-SDK path convention; Claude Code appends `/v1` itself, so the two tools differ on this one character) + `env: ["ANTHROPIC_AUTH_TOKEN"]` for the credential (env reference only, no literal key — public-repo safe). Adds `qwen4-max` / `qwen3.8-flash` / `qwen3.6-flash` to the anthropic provider; `instructions: ["CLAUDE.md"]` makes opencode read the same router file as Claude Code. **Both CLIs smoke-tested green in the codespace** (identical one-line prompts, correct responses).
- **`.gitignore` hardened:** `.claude/settings.local.json` and `.env` excluded.
- **Model aliases wired (token plan serves Qwen models):** the Alibaba token-plan endpoint serves Qwen models through the Anthropic protocol. `.claude/settings.json` (committed, token-free) maps the Claude tiers — `qwen4-max` (Opus), `qwen3.8-flash` (Sonnet), `qwen3.6-flash` (Haiku), `auto` routing, 983k context cap — and carries the read-deny permission rules. `opencode.json` adds the same models to the anthropic provider with env-referenced credentials. Credentials remain env-injected only; nothing secret is committed.
- **Status:** planning stage, unchanged. The codespace stands up the Phase 1 build environment in advance of implementation.

## 2026-12-15
- **Model-layer positioning refresh (post-Meta-UBM).** Meta FAIR released the Universal Brain Model: one encoder across EEG/MEG/iEEG/fMRI/fNIRS, 113k hours, open weights (code MIT, weights CC BY-NC 4.0). Decision: UNSE is complement, not competitor — UBM unified the *model* layer and requires clean, standardized, well-positioned input (MNI305, specified filtering) that nobody supplies; UNSE owns that processing layer. UBM becomes the bundled default analysis model (research use), BYOK stays the base architecture, and verticals (our own fine-tuned niche models) are deferred until real usage reveals the gaps.
- **`docs/MODELS.md` added** (source of truth for the model layer): the three routes, the verticals-as-modules rule (a vertical is a module over the USO, never a parallel pipeline), Route A (fine-tune UBM; derivatives inherit CC BY-NC) vs Route B (own weights; commercial-friendly) triggers, OOD flagging + routing, usage-based discovery queue, self-tuning-loop guardrails (provenance entry per adjustment, held-out discipline), upstream-churn isolation (UBM v0.1; adapter behind the model registry).
- **PLAN.md:** terminology + layout-tree updates; new Phase 4X (UBM linear-probe arm, separately registered so the original 3-arm pre-registration stays untouched); Phase 5 model-socket item; two known-risk rows (external-model dependence; self-tuning discipline).
- **PLAN_PLAIN_ENGLISH.md:** new "A New Neighbor Moved In (December 2026)" section; dated fourth-contestant note in the contest; Phase 5 socket line; one risk row.
- **README.md:** on-ramp lines (UBM validated the model layer; UNSE builds the processing layer it lacks) + status sentence + repository-map row. **CLAUDE.md:** read order + model-layer note + status (2026-12-15). **FOLDER_GUIDE.md:** MODELS.md row.
- No code changes (none exists). The Kimi for Science submission (2026-12-04) stays frozen as the submitted record; the re-application narrative will carry the updated positioning when needed.
- **Status:** planning stage, unchanged — Phase 1 implementation (package scaffold + Universal Signal Object) is still the next step.

## 2026-12-15 (session 2)
- **`docs/PHASE1.md` filed — Phase 1 execution plan (sprint draft).** Step-by-step build order (Steps 0–5: relay protocol → scaffold → provenance graph → Universal Signal Object → `.unse` Zarr persistence → close-out), binding design decisions (zarr layout: numeric-only signal array + metadata.json + provenance.jsonl; channel names in metadata, not zarr coords; uniform-sampling assumption in Phase 1), per-step test gates and commit points, carry-over into Phase 2 if credits remain.
- **Execution model settled (two-subscription relay):** the GLM coding plan (opencode, local, expires tomorrow) is burned first on Phase 1; the Qwen token plan takes over afterwards via Claude Code — locally in this repo (already configured) or in the codespace. Git push/pull + `LOG.md` discipline is the handoff; sessions switch legs only at milestone boundaries. `CLAUDE.md` gains the session relay protocol as Step 0 of the sprint.
- **Status:** Phase 1 execution pending — starts on the owner's go, per `docs/PHASE1.md`.

## 2026-12-15 (session 3)
- **Internal funding roadmap filed** (`.src/funding-roadmap.md`, gitignored — exists on disk only, never committed). Sequencing settled with the owner: the near-term entries are HKSTP Ideation (solo standard track, window 31 Dec–14 Jan), the Phase 1–2 build, and the YC Spring 2027 filing (deadline 15 Feb); everything else is an explicitly-labeled watch list. No strategic detail in this public entry, per the owner's instruction.
- **Status:** planning stage, Phase 1 execution pending — unchanged.

## 2026-12-17 — Phase 1 complete
- **Phase 1 executed end-to-end per `docs/PHASE1.md` (Steps 0–5).** The foundation is built, tested, and pushed. Commits: `7adf985` (relay protocol) → `b27c956` (scaffold) → `1097d1d` (provenance) → `0fba933` (USO) → `fdcc097` (typing escape) → `e2bce20` (persistence + round-trip gate) → this close-out.
- **`unse/core/provenance.py`** — `ProvenanceEntry` (frozen pydantic: op, params, UTC ts) + `ProvenanceGraph` (append-only; `append`, immutable `entries` view, `last`, `to_jsonl`/`from_jsonl` exact round-trip). 5 tests.
- **`unse/core/uso.py`** — `Modality` + `ChannelType` (StrEnum), `USOMetadata` (pydantic; positive-finite fs, name/type length consistency, ≥1 channel), `USO` (xarray DataArray-backed, dims time×channel; owns metadata + auto-created provenance; `USO.create` builds time coord as arange(n)/fs; constructor rejects wrong dims / channel-count mismatch). 11 tests.
- **`unse/core/persistence.py`** — `.unse` save/load. Binding layout honored: `signal.zarr` (numeric float64 only) + `metadata.json` + `provenance.jsonl`; channel names live in metadata, NOT zarr coords (zarr v3 string-dtype portability trap); time coord recomputed on load. `save`/`load` re-exported from `unse` top level. **The phase gate passes:** round-trip is bitwise-identical (`np.array_equal`), metadata `==`, provenance jsonl-identical; missing/incomplete paths raise cleanly. 7 tests.
- **Scaffold:** `pyproject.toml` rewritten (hatchling; numpy/pydantic≥2/xarray/zarr≥3; dev pytest/ruff/pyright; ruff line-length 100 py311 E/F/W/I/UP/B/SIM/RUF; pyright strict; pytest testpaths tests). `uv.lock` committed. `unse/__init__.py` v0.1.0 + public re-exports.
- **Gates (final):** 23 tests pass · `ruff check .` clean · `pyright` strict 0 errors. Narrow `type: ignore` used only where xarray/zarr typing is weak (sanctioned by PHASE1.md).
- **Relay note:** the GLM coding-plan leg expired mid-sprint (after Step 3); the Alibaba/Qwen leg finished Steps 3-fix → 4 → 5 in the same session (memory intact, no git handoff needed). The relay model worked as designed — one leg earlier than scheduled. No deviation from PHASE1.md design decisions.
- **README** status updated: Phase 1 complete, foundation built and tested; repository-map `unse/` row updated.
- **Status:** Phase 1 complete. Next: Phase 2 — format ingestion (EDF/EDF+ reader in `unse/ingest/`, reader protocol per PLAN.md), on the owner's go.
