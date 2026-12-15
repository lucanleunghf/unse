# Phase 1 — Execution Plan (sprint draft)

**Written:** 2026-12-15 · **Leg:** GLM burn-down sprint (opencode/GLM-5.3, local, credits expire tomorrow)
**Scope:** PLAN.md Phase 1 — Foundation (`unse/core/`). Steps 0–5 below; carry-over optional.
**Done when:** a USO can be constructed, saved to `.unse/` on disk, and loaded back with
zero loss or confusion (data bitwise-identical; metadata and provenance intact).

---

## Preconditions (already true)

- Repo clean, docs current (`b46677e`), Phase 1 spec in `docs/PLAN.md`
- Local environment: `uv` available; Python 3.11+ via uv-managed interpreter
- `tests/` and `unse/{core,ingest,flatten,decode,mcp,cli,dashboard}/` exist as empty packages

## Step 0 — Relay protocol (first commit)

Append to `CLAUDE.md` a session protocol section:

> Every session: read the tail of `docs/LOG.md` → `git pull` → work in small
> green increments → append a dated `LOG.md` entry → `git push`.
> Sessions end at milestone boundaries, never mid-file.

Commit: `CLAUDE.md: session relay protocol`. Push.

## Step 1 — Real scaffold (replaces the pyproject stub)

- `pyproject.toml` (full rewrite):
  - `[project]` unse v0.1.0, requires-python >=3.11
  - deps: `xarray`, `zarr`, `pydantic>=2`, `numpy`
  - dev extras: `pytest`, `ruff`, `pyright`
  - build: hatchling; `[tool.hatch.build.targets.wheel] packages = ["unse"]`
  - `[tool.ruff]`: line-length 100, target py311, rules E/F/W/I/UP/B/SIM/RUF
  - `[tool.pyright]`: strict, include `unse` + `tests` (narrow `type: ignore`s
    allowed where xarray typing is weak)
  - `[tool.pytest.ini_options]`: testpaths `tests`
- `uv sync` (creates `.venv` — already gitignored; commit `uv.lock`)
- `unse/__init__.py`: `__version__ = "0.1.0"`
- Gate: `uv run pytest` green (empty), `uv run ruff check .` clean, `uv run pyright` clean
- Commit: `Phase 1: package scaffold (hatchling, ruff, pyright strict, pytest)`. Push.

## Step 2 — Provenance graph (`unse/core/provenance.py`)

- `ProvenanceEntry`: frozen pydantic model — `op: str`, `params: dict`, `ts: datetime` (UTC)
- `ProvenanceGraph`: append-only; `append(op, **params) -> ProvenanceEntry`;
  `entries` (immutable tuple view); `to_jsonl() -> str`; `from_jsonl(str)` classmethod;
  `last`, `__len__`, `__iter__`
- Test `tests/test_provenance.py`: append → jsonl → reload → identical (order + values);
  frozen entry mutation rejected
- Gate: tests green, lint/type clean. Commit: `Phase 1: provenance graph`. Push.

## Step 3 — Universal Signal Object (`unse/core/uso.py`)

- `Modality` enum: `eeg, meg, ieeg, fmri, fnirs` + physio `ecg, emg, eog, eda` + `unknown`
- `ChannelType` enum: aligned per-channel labels (`eeg, eog, ecg, emg, eda, meg, ieeg,
  fnirs, fmri, misc`)
- `USOMetadata` (pydantic): `modality`, `channel_names`, `channel_types`,
  `sampling_rate` (>0), optional `recording_start`, `subject`, `session`, `source`
- `USO`: xarray `DataArray`-backed (dims `time × channel`), owns metadata + a
  `ProvenanceGraph` (auto-created); convenience constructor `USO.create(data, channels,
  channel_types, fs, ...)` building the time coord as `arange(n)/fs`
- Validation (constructor raises): wrong dims, channel count ≠ len(names) ≠ len(types),
  fs ≤ 0, non-finite sampling rate
- Properties: `data`, `metadata`, `provenance`, `shape`, `n_channels`, `n_samples`,
  `duration`, `channel_names`
- Test `tests/test_uso.py`: valid construction; every validation rule rejects;
  metadata access; provenance auto-created and appendable
- Gate: tests green, lint/type clean. Commit: `Phase 1: Universal Signal Object`. Push.

## Step 4 — `.unse` persistence (`unse/core/persistence.py`)

**Design decisions (binding for Phase 1):**

- `.unse/` directory layout:
  - `signal.zarr` — numeric array only (float64, dims time×channel)
  - `metadata.json` — serialized `USOMetadata`
  - `provenance.jsonl` — one `ProvenanceEntry` per line
- Channel names are **NOT** a zarr coordinate (string dtypes are the portability
  trap in zarr v3) — they live in `metadata.json`; the loader reattaches them
- Time coord is recomputed on load as `arange(n)/fs` (Phase 1 assumes uniform
  sampling; non-uniform support is a later design change, logged if needed)
- API: `save(uso, path)` / `load(path) -> USO` (module functions; re-exported from
  `unse` top level)
- Test `tests/test_persistence.py` — the phase gate:
  round-trip USO (with provenance entries + metadata) → save → load →
  `np.array_equal` on data, `==` on metadata, jsonl-identical provenance;
  loading a missing/corrupt path raises cleanly
- Gate: round-trip green. Commit: `Phase 1: .unse Zarr persistence + round-trip gate`.
  Push.

## Step 5 — Close-out

- `README.md` status: code no longer empty scaffolding — Phase 1 complete
- `docs/LOG.md` dated entry (what was built, gates passed, next)
- Commit: `Phase 1 complete: scaffold, USO, provenance, persistence`. Push.

## Carry-over (only if credits remain)

Phase 2 start, clean-boundary discipline: EDF/EDF+ reader in `unse/ingest/`
(reader protocol per PLAN.md Phase 2 step 4–5). Stop at any boundary; never
leave a file half-done when the switch to the Qwen leg approaches.

## Sprint rules (all steps)

1. Push after every step — the repo must always hold the last green state
2. Never leave a file half-done at a stopping point
3. Any deviation from this doc gets a `LOG.md` note in the same session
