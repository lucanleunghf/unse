# UNSE — Unified Neural Signal Engine

*Working name. Phase 1 complete — the foundation is built.*

One question: what if one tool could read ANY brain signal?

UNSE is a planned unified engine for neural-signal processing, designed to
give any neural-signal format the same universal standard of quality
processing: ingest, translate into a common representation (the Universal
Signal Object), flatten into analysis-ready form, and decode — with
benchmarks that report the truth, even when UNSE loses. The engine is
format-agnostic by design; implementation begins with EEG, the most
accessible starting point. The engine is designed AI-first — accessible as
a library, CLI, API, and agent tools (MCP) — so an autonomous agent can
build, operate, and tune it.

December 2026: Meta FAIR's Universal Brain Model validated signal
unification at the model layer. UNSE builds the layer it lacks — the
processing standard that gets *any* format into shape for models like it:
any format → Universal Signal Object → foundation models. See
`docs/MODELS.md`.

**Status: Phase 1 complete (December 2026).** The foundation is built and
tested: the Universal Signal Object (one common representation for any neural
signal), an append-only provenance graph (a receipt for every operation), and
lossless `.unse` persistence (save → load with bitwise-identical data). 23 tests
pass; ruff and pyright (strict) are clean. Positioning refreshed December 2026
after the Universal Brain Model release; see `docs/MODELS.md`. Next: Phase 2 —
format ingestion (EDF/EDF+ first), per `docs/PLAN.md`.

## Repository map

- `docs/PLAN.md` — the technical plan (phases, stack, risks)
- `docs/PLAN_PLAIN_ENGLISH.md` — the same plan, plain-English
- `docs/MODELS.md` — the model layer: bundled default, BYOK, verticals
- `docs/FOLDER_GUIDE.md` — the repo map, for non-engineers
- `docs/LOG.md` — development log
- `unse/` — the engine package; `unse/core/` holds the Phase 1 foundation (USO, provenance, persistence)
- `benchmarks/` — the testing ground (datasets stay out of version control)

## Author

Hoi Fung Lucan Leung — MRes Neurotechnology (Distinction), Imperial College
London. Contact via [lucanleung.com](https://lucanleung.com).

## License

**None granted.** © 2026. All rights reserved. This is a research preview
published for review; code and docs may not be reused without written
permission. Licensing will be decided as the project matures.
