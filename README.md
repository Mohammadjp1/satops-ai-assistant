# SatOps AI Assistant

A ChatGPT-style chat assistant specialised in **satellite operations** — link budgets, rain fade, amplifiers, antenna tracking, modulation/FEC, teleport and NOC operations — that runs **fully offline** on your own machine.

No API keys. No cloud services. No pip installs. Pure Python 3 standard library.

![Python](https://img.shields.io/badge/python-3.8%2B-blue) ![Dependencies](https://img.shields.io/badge/dependencies-none-green) ![Mode](https://img.shields.io/badge/mode-fully%20offline-green)

## What it is

SatOps AI Assistant answers satellite-operations questions from a built-in, hand-written knowledge base of 20+ professional Q&A entries covering:

- Link budgets, EIRP and G/T
- Rain fade and its mitigation (fade margin, uplink power control, ACM, site diversity)
- HPA, BUC, LNB/LNA equipment
- Antenna tracking (step-track, monopulse, beacon receivers)
- Es/No vs Eb/N0, modulation & FEC trade-offs, intermodulation and back-off
- GEO vs LEO, latency, Doppler, frequency bands (C / Ku / Ka)
- Polarisation and cross-pol isolation
- Teleport operations, carrier line-up, spectrum monitoring, interference handling
- NOC incident handling and escalation
- Redundancy and protection switching

## How the retrieval works (honestly)

This project does **not** use an external large language model, and it does not call any AI API. Answers are retrieved, not generated:

1. Your question is tokenised (technical compounds such as `Es/No`, `Eb/N0` and `cross-pol` are normalised so they match as single terms).
2. Every knowledge-base entry is scored with a TF-style weighted overlap: keyword hits weigh most, then the entry's canonical question and topic, then its answer text, with mild length normalisation.
3. The best-scoring entry's answer is returned, together with its topic and a confidence label.
4. If the best score is below a confidence threshold, the assistant says so plainly and suggests topics it *can* answer — it never invents an answer outside the knowledge base.
5. The web UI and CLI remember the last matched entry, so short follow-up questions can reuse that context.

The trade-off is deliberate: coverage is limited to the knowledge base, but every answer is accurate, reviewable, instant and works with no network connection.

## Quick start

### Web UI (chat interface)

```bash
python3 server.py
```

Then open **http://localhost:8000** in your browser. Press Enter to send a message.

### Terminal CLI

```bash
python3 chat_cli.py
```

Commands inside the CLI: `/topics` lists answerable topics, `/reset` clears follow-up context, `/quit` exits.

## Example questions

- "What is a link budget and what does it include?"
- "How is rain fade mitigated on a Ku-band link?"
- "What is the difference between Es/No and Eb/N0?"
- "How does ACM work?"
- "What is the difference between GEO and LEO satellites?"
- "What does a BUC do?"
- "How should a NOC escalate an incident?"
- "Why do amplifiers run with back-off?"

Ask something outside the knowledge base (try "How do I bake a cake?") and the assistant will tell you it doesn't know, and show what it can answer instead.

## Project structure

```
satops-ai-assistant/
├── server.py        # Web server (http.server) — serves the UI and POST /chat
├── index.html       # Single-page chat UI (inline CSS/JS, no external assets)
├── chat_cli.py      # Terminal chat using the same engine
├── engine.py        # Tokenisation, TF-style scoring, confidence handling
├── knowledge.py     # The knowledge base (20+ satellite-operations Q&A entries)
└── tests/
    └── test_engine.py
```

## Running the tests

```bash
python3 -m unittest discover -s tests -v
```

The tests verify that representative questions retrieve the correct knowledge-base entries, and that an unrelated question returns an honest low-confidence response.

## Extending it

Add a Q&A entry to `knowledge.py` — an `id`, `topic`, canonical `question`, a `keywords` list and the `answer` text — and it is immediately searchable in both the web UI and the CLI. No retraining, no configuration.

## About the author

Built by **Mohammad Monirul Islam** — Senior Satellite Network Engineer, SES Satellites, Tokyo; previously Intelsat NOC (Principal Technician, Network Operations). This project combines day-to-day teleport/NOC operational knowledge with an interest in applying AI-style interfaces to engineering work.

## License

MIT — free to use, adapt and learn from.
