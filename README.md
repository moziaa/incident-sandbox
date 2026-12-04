# Incident Sandbox

Investigate a fictional checkout outage without touching infrastructure. An original, dependency-free terminal exercise for cloud operations and QA practice: inspect timestamped evidence, choose a diagnosis and mitigation, then review the reasoning and follow-up questions.

## Play

Python 3.9 or newer. No packages, credentials, accounts or network access required.

```sh
python3 incident.py
```

Use `list` to see evidence IDs, `inspect trace` to open a clue, `solve` when ready, and `quit` to exit. The debrief separately reports diagnosis, mitigation and whether the key supporting evidence was reviewed. Guessing the right answer does not count as reviewing the evidence. Nothing is saved. `python3 incident.py --brief` prints a spoiler-free introduction.

## The first case

Checkout latency rises after a deployment. Is the database saturated, did traffic surge, or is a downstream service struggling? Six timestamped clues help you distinguish correlations from a supported hypothesis. All telemetry, releases and services are invented. Selecting a mitigation only grades your choice; it executes nothing.

This is one authored scenario with a fixed explanation, not a production incident-response tool or a certification assessment. Source code contains spoilers. The CLI is the implemented interface; a browser interface is not included.

## Test

```sh
python3 -m unittest -v
```

Tests cover evidence versus answer correctness, invalid choices, complete play and interrupted input. Next possibilities: a second case with a different failure mode, facilitated discussion cards and a visual evidence board. Keep new cases original and use synthetic telemetry only.

MIT licensed.
