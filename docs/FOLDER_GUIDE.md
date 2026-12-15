# UNSE — Project Folder Guide

A plain-English map of what lives where in this project. If you are not a software engineer, read this first: it tells you what each folder is for, in the order you would naturally encounter them.

---

## Table of Contents

| # | Folder / File | What it is (plain English) |
|---|---------------|---------------------------|
| 1 | [docs/](#1-docs--the-paperwork) | The paperwork: the plan, the diary, and this guide |
| 2 | [.src/](#2-src--the-original-ideas) | The original idea documents that started it all |
| 3 | [unse/](#3-unse--the-machine-itself) | The machine itself — all the working code lives here |
| 4 | [benchmarks/](#4-benchmarks--the-testing-ground) | The testing ground where we prove (or disprove) the idea |
| 5 | [tests/](#5-tests--the-safety-checks) | The safety checks that catch mistakes before they ship |
| 6 | [assets/](#6-assets--pictures-and-diagrams) | Pictures: diagrams and screenshots |
| 7 | [Loose files](#7-loose-files-in-the-root) | The small but important files sitting in the root folder |

---

## 1. `docs/` — The paperwork

Think of this as the project's office drawer.

| File | What it contains |
|------|------------------|
| `PLAN.md` | The master plan (technical). What we are building, in what order (6 phases), and what risks we have honestly admitted to. |
| `PLAN_PLAIN_ENGLISH.md` | The same master plan explained for non-engineers — including the "big bet" of flattening and why we test it as a fair contest. |
| `MODELS.md` | How UNSE relates to brain foundation models (Meta's Universal Brain Model and future ones): the bundled default, bring-your-own-model, and the "vertical" specialists — plus the rules that keep the engine universal. |
| `PHASE1.md` | The detailed Phase 1 execution plan (sprint draft): step-by-step build order, binding design decisions, test gates, and commit points for the first working code. |
| `LOG.md` | The diary. Every work session gets a dated entry: what was decided, what was done, what comes next. |
| `FOLDER_GUIDE.md` | The file you are reading right now. |

## 2. `.src/` — The original ideas

Where the project was born. Contains the first rough hypothesis ("what if one tool could read ANY brain signal?"). An internal early application draft also lives here on disk but is excluded from the public repository.

## 3. `unse/` — The machine itself

This is the actual software, split into seven workshops. Each folder inside is one workshop with a single clear job:

| Folder | Its one job, in plain English |
|--------|-------------------------------|
| `unse/core/` | **The translator.** Defines one common "shape" that every brain signal gets converted into, no matter where it came from. Like converting pounds, kilos, and stones into one standard unit. Also keeps a receipt of every processing step applied. |
| `unse/ingest/` | **Layer 1 — The reception desk.** Opens files from dozens of different brain-recording devices and formats (EEG caps, muscle sensors, implanted probes...) and hands them to the translator above. It also gives each recording a quick health check ("is this channel broken? is this one just noise?"). |
| `unse/flatten/` | **Layer 2 — The cleaner.** Takes the messy raw signal and removes the "noise" that comes from the body and the equipment — things like heartbeats, eye blinks, and cheap wiring. The goal is a clean, standardised signal that is easy and fast to analyse. This is the heart of the UNSE idea. |
| `unse/decode/` | **The interpreter.** Once the signal is clean, this workshop trains models to actually *read* it — for example, turning brain activity into "the person wants to move their left hand". It can automatically try several reading methods and pick the best one. |
| `unse/mcp/` | **The AI receptionist.** Lets AI assistants (like Claude) use all of the above as tools — so an AI can analyse brain data by itself, step by step. |
| `unse/cli/` | **The control panel.** Lets a human type simple commands in a terminal to do the same things ("load this file, clean it, train a decoder"). |
| `unse/dashboard/` | **The window.** A web dashboard with charts and drag-and-drop, for people who prefer pictures to terminals. It only *displays* what the engine does — it never makes its own decisions. |

## 4. `benchmarks/` — The testing ground

Where we find out if the idea actually works, using real public brain datasets.

| Folder | Purpose |
|--------|---------|
| `benchmarks/data/` | Where downloaded datasets are stored (kept out of version control — they are large). |
| `benchmarks/results/` | The scoreboard: tables and charts comparing UNSE against the standard approach. **We commit to reporting the truth here, even if UNSE loses.** |

## 5. `tests/` — The safety checks

Small automated scripts that constantly poke at the code to make sure nothing broke. Every time a change is made, these run to catch mistakes early — like a spell-checker, but for logic.

## 6. `assets/` — Pictures and diagrams

Diagrams of the architecture, screenshots, anything visual. No code.

## 7. Loose files in the root

| File | Plain English |
|------|---------------|
| `CLAUDE.md` | The agent handoff: operating instructions for AI coding assistants (like Claude Code) — where the docs live, the session-log discipline, and open items such as the tentative name. |
| `pyproject.toml` | The project's ID card and shopping list: its name, version, and which helper libraries it needs. |
| `README.md` | The front door: the first thing a newcomer reads. |
| `.gitignore` | A list telling version control which files *not* to track (big data files, temporary junk). |

*All four exist as of 2026-12-02: `CLAUDE.md`, plus `README.md`, `pyproject.toml`, and `.gitignore` added at public-release prep. `pyproject.toml` is a metadata stub — the real package scaffold is still created by Phase 1 (see `PLAN.md`).*

---

## The one-paragraph summary

**`docs/`** is what we're doing and why, **`.src/`** is where the idea came from, **`unse/`** is the actual machine (translate → clean in → clean up → read out), **`benchmarks/`** is where we prove it works, **`tests/`** keeps it from breaking, and **`assets/`** holds the pictures.
