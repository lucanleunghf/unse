# UNSE — The Building Plan, Explained in Plain English

This is the same plan as `PLAN.md`, but written for someone who is not a software engineer. No jargon without explanation. If you read only one planning document, read this one.

---

## The Problem We Are Solving

Brain signals are recorded by many different machines — EEG caps, implanted probes, muscle sensors — and every lab saves them in a different file format, with different quirks, and cleans them up in a different way. The result: every engineer who wants to build something with brain data has to start almost from scratch, every time.

**UNSE is an attempt at one universal tool:** feed it brain (or muscle) signals from *anywhere*, and it converts them into one standard form, cleans them up automatically, and makes it as fast as possible to train a "decoder" — a model that turns raw signal into meaning, like *"the person is imagining moving their left hand."*

---

## How to Talk About UNSE (What It Actually Is)

People ask: "is it an app? A plugin for AI? A skill?" The words matter, so here is the agreed vocabulary:

- **UNSE is an engine, not an app.** An engine is infrastructure software that does heavy, precise work behind the scenes. Nobody calls a compiler an "app," yet every app needs one. UNSE aims to be that layer for brain-computer interfaces.
- **Its primary form is a library** — a box of machinery that other developers plug into their own software (`import unse`), the way AI products are built on TensorFlow.
- **It is NOT an AI skill.** A "skill" is a folder of tips that teaches an AI *how* to do something. UNSE is the opposite: real machinery that *does the work*. An AI agent doesn't learn UNSE — it *operates* it, like a scientist operating lab equipment.
- **It has five faces, one brain:** library (for developers), command line (for terminal users), API (for connecting other software), MCP tools (for AI agents), and a dashboard (for humans who want pictures). All five are windows onto the same deterministic engine — which is exactly why every result is reproducible.

**One-sentence explanations by audience:**
- *Anyone:* "A universal translator and cleaner for brain-signal data — any device, any format in; clean, standardised, analysis-ready data out."
- *Technical:* "An abstraction layer over fragmented BCI pipelines: universal ingestion, variance-flattening preprocessing, and pluggable decoders."
- *AI-minded:* "Domain expertise for AI agents, encoded as tools — an LLM with UNSE can do in minutes what takes a neuroscience engineer weeks."
- *Elevator pitch:* "The missing software layer of brain-computer interfaces. Hardware got cheap; the software is still hand-built per device. UNSE is the standard engine."

---

## The Big Bet (and How We Test It Honestly)

The heart of the idea is a cleaning step we call **"flattening."**

Think of a choir where every singer is at a different volume — the song (the brain's message) is buried under differences that have nothing to do with the song itself: some singers are naturally loud (your heartbeat leaking into the signal), some microphones are cheap (hardware noise), every choir is different (every person's brain is different).

"Flattening" tries to even out all those irrelevant differences so the song stands out clearly — making the actual decoding faster and more accurate.

**But this is a bet, not a fact.** Some reading methods might actually *need* those volume differences. So instead of just claiming it works, we will run a fair three-way contest on real public brain datasets:

1. **UNSE with flattening ON**
2. **UNSE with flattening OFF** (same tool, cleaning step skipped)
3. **The classic traditional approach** (what labs use today)

Whichever wins, we report it. If flattening loses, that's still a valuable scientific finding — and the tool remains useful either way. This honesty is deliberate: it's what separates a real product from a demo.

---

## A New Neighbor Moved In (December 2026)

While we were planning, Meta's research lab released a **Universal Brain Model**: a giant pre-trained "brain reader" that studied 113,000 hours of recordings and can summarise what a recording says — sleep stages, seizures, even which image a person was looking at. It is free to download, with one catch: it is a **picky eater**. It only accepts data that is already cleaned, labelled, and in a standard shape. Hand it a messy file from a random device and it refuses.

That is good news for us, not bad: **someone built a brilliant guest, but nobody built the door.** UNSE is the door — and the kitchen that feeds the guest. The plan gains exactly one idea, borrowed from how this usually plays out in software:

- **Borrow a brain, don't build one.** We wire Meta's model in as the default "reader" (free for research use), while the engine keeps working with any other model — including none.
- **Grow specialists only where the borrowed one visibly fails** — for example, cheap consumer headsets. That is far future, and it will be decided by real usage, not guessed in advance.

The full thinking lives in `docs/MODELS.md`. Nothing about the six phases below changes.

---

## The Six Phases, In Order

### Phase 1 — Build the Foundation: the "Universal Signal Object"

**Goal:** create the one standard shape that every signal gets converted into.

Imagine a universal travel adapter. Plugs differ around the world, but behind the adapter everything sees the same socket. Our "Universal Signal Object" is that socket: no matter whether the data came from a hospital EEG file or a gamer's headband, after this step it looks identical to the rest of the system — same layout, same labels, same structure.

We also give it a **memory**: every processing step applied to the data is written down, like a receipt. So anyone can always ask "what exactly was done to this signal?" — essential for science, where you must be able to reproduce your results.

**Done when:** any supported file can be loaded, saved to disk in our own format, and loaded back with zero loss or confusion.

### Phase 2 — Layer 1: The Reception Desk (Ingestion)

**Goal:** open files from many different devices and formats.

This phase teaches UNSE to *read* the many dialects of brain data: the hospital standard (EDF), the research standard (FIF), the modern neuroscience archive (NWB), live-streaming recordings (XDF), and plain spreadsheets from consumer headbands like OpenBCI and Muse. Five dialects first; the design makes adding more easy forever after.

It also includes an automatic **health check** on incoming data: which channels are dead? which are mostly noise? did the recording drop out? — a "triage nurse" that flags problems before they pollute the analysis. And it **auto-detects** what kind of signal it's looking at (brain vs muscle vs heart) using channel names and the signal's own character.

**Done when:** you hand UNSE a file from any of the five sources and it correctly identifies what it is, loads it, and hands you a health report.

### Phase 3 — Layer 2: The Cleaner (Flattening)

**Goal:** remove the irrelevant noise and even out the differences — the heart of the hypothesis.

Individual cleaning operations, each small and well-understood:
- **Re-referencing** — subtracting a common background hum from all channels
- **Filtering** — removing frequencies we don't care about (like the 50/60 Hz electrical grid hum)
- **Variance normalisation** — the actual "flattening": scaling channels so none dominates
- **Epoching** — slicing the continuous stream around events of interest (e.g., each time the person was cued)
- **ASR & ICA** — two established techniques that detect and remove big artifacts like eye blinks and heartbeats

Then one composed pipeline, simply called `flatten()`, chains these together into the calibrated cleaning step.

**Done when:** messy real recordings go in, and a clean, standardised, well-behaved matrix comes out — with every step recorded on the receipt.

### Phase 4 — The Contest (Benchmark Experiment)

**Goal:** find out, with real data and fair rules, whether flattening actually helps.

Using two well-known public datasets (used by hundreds of researchers, so results are comparable), we run the three-way contest described above. For each contestant we measure:

- **Accuracy** — how often the decoder reads the signal correctly
- **Consistency** — does it work well across many different people, or just some?
- **Speed** — how long did it take to get a working decoder?

The scoreboard goes in `benchmarks/results/`, along with an honest written conclusion.

*(Added December 2026: once the "socket" from Phase 5 exists, a fourth contestant — the borrowed brain from the new neighbor above, running through UNSE — joins the contest as a separately-registered extension. The original three-way contest stays exactly as designed.)*

**Done when:** the tables and charts exist, and the conclusion — whatever it is — is written down.

### Phase 5 — Opening It Up (Interfaces)

**Goal:** let both humans and AI assistants use everything we built.

Three doors into the same house:
- **Decoder Lab** — a menu of proven reading methods (two classic, one deep-learning) plus an automatic "try them all and pick the best" search
- **AI tools** — an interface that lets AI assistants like Claude drive UNSE themselves: load this, clean that, train this, report back
- **Command line** — simple typed commands for humans: `unse ingest file.edf`, `unse flatten`, `unse decode`

**Done when:** a person (or an AI) can go from raw file to trained decoder through any of the three doors.

The house also gains a **socket** (added December 2026): pre-trained "borrowed brains" like Meta's Universal Brain Model can be plugged in as extra readers — swappable like appliances, never load-bearing.

### Phase 6 — The Window (Dashboard)

**Goal:** a visual web dashboard so non-programmers can see and use everything the engine does.

You drag a recording onto a webpage, and UNSE shows you: a health report of the data (dead channels, noise), the raw signals scrolling by, a before/after comparison of the cleaning step (with blinks and heartbeats flagged), and the final scoreboard of the contest — all as clear charts.

Two strict rules keep it honest:
- **The dashboard only shows; it never decides.** Every button simply calls the engine underneath — zero duplicated logic, so the pictures can never disagree with the real results.
- **Every result carries a reproducibility footer** — a fingerprint of the input plus the exact list of steps applied — so anything you see on screen can be regenerated exactly.

This is the closest UNSE gets to being an "app" — but really it's a *window onto the engine*, added last precisely because windows are cheap once the building is solid.

**Done when:** someone who has never used a terminal can load a file, see its quality report, see the cleaning effect, and see decoder results — all in a browser.

---

## Why This Order?

Each phase is a floor built on the one below, and each is independently useful:

1. You can't clean data you can't represent → Foundation first
2. You can't clean data you can't load → Reception second
3. No point testing what doesn't exist → Cleaner third
4. The contest needs all three → Experiment fourth
5. Interfaces are easiest to build last, on stable ground → Doors fifth

If the project stopped after Phase 3, it would already be a useful tool. That's deliberate — every phase leaves something of standing value.

---

## The Risks, Stated Honestly

| Risk | Plain English |
|------|---------------|
| Flattening might backfire | The most modern reading methods (deep learning) sometimes *use* the differences we remove. The contest is designed to reveal exactly this. |
| Some noise can't be removed | No tool can fix a recording that was broken at capture. UNSE does its best and then *tells you* what it removed and how confident it is. |
| Every brain is different | Making one decoder work for all people is an unsolved problem in the whole field. UNSE reduces the friction; it does not perform miracles. |
| The borrowed brain could change under us | Meta's model is version 0.1 and its licence forbids commercial use. We keep it optional and swappable — the engine must never depend on any single guest. |
