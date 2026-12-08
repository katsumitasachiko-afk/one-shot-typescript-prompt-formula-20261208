# One-Shot TypeScript Prompt Formula

[![repo](https://img.shields.io/badge/repo-one--shot--typescript--prompt--formula--20261208-blue)](.)

This repository contains the deterministic entry writer for the Make Fun competition `u-gabrieldo-one-shot-typescript-prompt-formula-7166b351`.

Run:

```bash
python3 main.py
```

The script resolves its own location, derives the absolute harness directory, and writes the UTF-8 prompt artifact to `/output/entry.txt`. The artifact is a fixed string with no network, clock, randomness, or external dependencies, and is designed to satisfy the competition's inclusive 1–1000 character, non-whitespace gate.
