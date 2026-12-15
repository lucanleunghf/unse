
# UNSE — The Unified Neural Signal Engine

A unified **engine + library** for ingesting any neural signal format, flattening biological/hardware variance, and enabling the fastest path from raw signal to trained decoder. Accessible as a library, CLI, API, AI-agent toolkit (MCP), and visual dashboard — never an "app."

## Terminology (use consistently)

- **UNSE** = an **engine**: deterministic infrastructure that does the heavy computation
- **Library** = the primary identity (`import unse`) — an SDK developers build on
- **Interfaces** = the faces of the engine: library, CLI, API (FastAPI), MCP tools (AI agents), dashboard
- **Not** an app (except the dashboard is app-*like*), **not** an AI skill — AI agents *operate* UNSE via MCP; they don't "learn" it
- **Model layer** = the engine's guests: bundled default (UBM), BYOK, verticals — see `docs/MODELS.md`

## Design principles

- Python 3.11+ · uv · pyright strict · ruff · pytest · pydantic v2 · xarray + Zarr
- Every op is a plugin with a common contract; every step is recorded in a provenance graph
- Rust hot-path reserved via clean interface boundary (future optimization, not day one)
- Phase 4 is a controlled experiment, not a demo: results are reported honestly whatever they show

## Repository layout

```
unified-neural-signal-engine/
├── unse/               # Main package
│   ├── core/           # Universal Signal Object (USO), provenance, Zarr persistence
│   ├── ingest/         # Layer 1: reader plugins, modality detection, quality report
│   ├── flatten/        # Layer 2: ops (CAR, filters, ASR, ICA), flatten() composite
│   ├── decode/         # Decoder Lab: benches (FBCSP+SVM, xDAWN+LDA, EEGNet), Optuna search
│   ├── mcp/            # FastMCP server exposing all ops as agent tools
│   ├── cli/            # Typer CLI with pipeable verbs
│   └── dashboard/      # Phase 6: FastAPI + web signal inspector (visualizes core, duplicates no logic)
├── benchmarks/         # 3-arm experiment harness
│   ├── data/           # Downloaded datasets (gitignored)
│   └── results/        # Tables, plots, conclusions
├── tests/              # Unit + integration tests
├── docs/               # PLAN.md, MODELS.md, LOG.md, references
├── assets/             # Diagrams, screenshots
└── .src/               # Original planning docs (proposal, hypothesis)
```

## Phases

### Phase 1 — Foundation (`unse/core/`)

1. Scaffold: package, pyproject, lint/type/test config
2. Universal Signal Object (USO): xarray-backed, pydantic metadata, modality enums, provenance graph `(op, params, ts)`
3. `.unse` Zarr persistence, round-trip tested

### Phase 2 — Layer 1: Ingestion (`unse/ingest/`)

4. `Reader.read(path) -> USO` protocol
5. First readers: EDF/BDF, FIF, NWB, XDF, OpenBCI/Muse CSV
6. Modality auto-detection (channel ontology + spectral fingerprint)
7. Signal quality report: flatline, noise, dropouts, impedance proxy

### Phase 3 — Layer 2: Flattening (`unse/flatten/`)

8. `Op(USO, params) -> USO` composable plugin protocol
9. Ops: CAR re-reference, bandpass/notch, robust variance normalization, epoching, ASR, ICA
10. `flatten()` composite pipeline (calibrated)

### Phase 4 — Experiment (`benchmarks/`)

11. Datasets: BCI Competition IV-2a, PhysioNet MI
12. **3-arm design**: flatten-on / flatten-off / raw-MNE baseline
13. Metrics: accuracy, kappa, std across subjects, time-to-decoder, per-modality breakdown
14. Output: `benchmarks/results/` tables + plots; conclusion written from data, whatever it says

### Phase 4X — Foundation-model arm (added 2026-12-15, after Meta's UBM release)

- **Separately registered extension:** the 3-arm pre-registration above is untouched; this arm runs only when the Phase 5 UBM adapter exists.
- Arm: `universal-brain-base` linear probe on flatten-on USO — tests whether flattening helps foundation-model probes too (the "flattening may hurt deep nets" risk, extended to the foundation-model regime).
- UBM weights are CC BY-NC 4.0 (research use); the adapter stays isolated behind the model registry (`docs/MODELS.md`).

### Phase 5 — Interfaces

15. Decoder Lab: FBCSP+SVM, xDAWN+LDA, EEGNet (braindecode), Optuna search
- Model socket (added 2026-12-15): model registry + bundled UBM adapter (USO → UBM input contract: MNI305 positions, device-specific filtering, windows) + BYOK plug-point — see `docs/MODELS.md`
16. FastMCP server: `ingest/inspect/calibrate/flatten/epoch/search_decoder/evaluate/export` as agent tools with structured reports + plot artifacts
17. Typer CLI: pipeable verbs

### Phase 6 — Signal Inspector Dashboard (`unse/dashboard/`)

18. FastAPI backend (thin — every endpoint calls one `unse` op; zero duplicated logic)
19. Views: Ingest (drag-drop + health report), Inspect (traces, spectra, spectrograms), Flatten (before/after split, artifact markers, provenance timeline), Decode (search results, confusion matrix, 3-arm comparison)
20. Every view carries a reproducibility footer (input hash + op chain)
21. Est. 1–2 weeks post-Phase 5 — pure presentation over existing machinery

## Known risks (logged honestly)

- Flattening may help classic decoders (LDA/CSP) but hurt deep nets (EEGNet) — the 3-arm experiment tests exactly this
- Artifacts cannot be fully removed blind; UNSE reports what was removed and with what confidence
- Cross-subject/cross-device generalization is an open problem in BCI; UNSE reduces friction, does not solve it
- External foundation-model dependence (added 2026-12-15): UBM is v0.1 (subset-trained, breaking updates promised) and CC BY-NC — the adapter is isolated behind the model registry and all UBM-dependent benchmark arms are optional; no core phase depends on it
- Self-tuning loop (design note, `docs/MODELS.md`): pipeline parameters may adapt to usage — every auto-adjustment is a provenance entry and tuning respects held-out discipline
