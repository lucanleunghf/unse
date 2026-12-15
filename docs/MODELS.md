# UNSE — The Model Layer

How UNSE relates to neural-signal foundation models: bundled default, BYOK, and verticals. Written 2026-12-15, after Meta FAIR's Universal Brain Model (UBM) release.

---

## What happened in December 2026

Meta FAIR released the **Universal Brain Model**: one encoder across EEG, MEG, iEEG, fMRI and fNIRS, pretrained on 113,000 hours from 526 studies, ranked first on every device of their NeuralBench benchmark. Model, code and benchmark are open — code MIT, **weights CC BY-NC 4.0** (non-commercial). Checkpoints are v0.1 (trained on a subset; updated checkpoints and a larger model are promised).

## Positioning: complement, not competitor

UBM unified the **model** layer. It did nothing for the **processing** layer, and its own input contract proves it: it accepts only data that is already cleaned, filtered to spec, windowed, and carries channel positions in MNI305 coordinates. Messy real-world data — vendor exports, wearables, nonstandard montages — cannot enter. That gap is UNSE's territory:

```
any format ──▶ UNSE engine ──▶ standardized, provenance-tracked USO ──▶ any model
                (ingest, flatten,              │
                 validate, provenance)         ├── classic baselines (MNE, FBCSP, EEGNet)
                                                ├── bundled default (UBM)
                                                ├── BYOK (user-supplied)
                                                └── verticals (ours, later)
```

One sentence: **UBM is a brilliant guest; UNSE is the door and the kitchen.**

## The three routes

| Route | What it is | Whose model | When |
|---|---|---|---|
| **BYOK** | The engine works with no model, or any user-supplied one | The user's / none | Day one — the base architecture, never changes |
| **Bundled default** | UBM wired in as the default analysis model, free for research use | Meta's — borrowed, packaged | Day one, convenience only |
| **Verticals** | Our own trained models for niches the general model serves badly | **Ours** | Later, optional |

The umbrella is the UNSE **standard**, not the UNSE development team: anything that speaks the USO contract — built by us, borrowed, or brought — is a member. Ownership varies per guest; the contract does not.

## Design rule (pre-registered)

> **A vertical must be a module over the Universal Signal Object — never a parallel pipeline.** It inherits ingest, provenance and benchmarks from the engine; it adds zero new ways of entering the system.

This rule is what keeps the engine universal as specialists multiply. A vertical that needs its own ingest path is fragmentation — that failure mode is forbidden.

## Vertical route (deferred, with triggers)

Decision deferred until real usage data exists. When it fires:

- **Route A — fine-tune on UBM** (default): cheap, fast, thesis-demonstrating ("messy niche data → standardized → general model adapts"). Constraint: derivatives inherit CC BY-NC — research use only.
- **Route B — own small models from scratch**: full license freedom and a tailored input contract. Triggers: (a) a vertical must be commercially usable, or (b) UBM's input contract cannot honestly represent the niche (e.g. few-channel dry-electrode headsets with no real positions).

Vertical #1's target is chosen from observed gaps (OOD flags, routing behavior, benchmark deltas) — not in advance.

## Engine intelligence (design notes)

- **OOD flag at the gate:** before data reaches the bundled model, the engine checks it against that model's known training world; out-of-world data is flagged ("treat outputs with caution") rather than silently misread. A foundation model gives a vector for anything — including confident nonsense for inputs outside its experience. The flag is the honesty layer.
- **Routing on flag:** flagged data can be routed to a BYOK model that covers it. The model-agnostic layer is what makes switching possible.
- **Discovery queue:** every flag is a mapped gap. The queue of unresolved gaps is the roadmap for future verticals.
- **Self-tuning loop:** pipeline parameters may adapt to usage (which settings led to better downstream results for this user's data). Guardrails: every auto-adjustment is exactly one provenance-graph entry, and tuning respects held-out discipline so the engine cannot quietly overfit a user's test data.

## Upstream churn

UBM is v0.1 with promised breaking updates. The adapter lives behind the model registry, is never a hard dependency, and no core phase requires it. Benchmark arms that use UBM are optional and labeled as extensions.
