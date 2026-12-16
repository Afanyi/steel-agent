# Challenge 1.21: Can a research agent tune a segmentation model as well as a human?

Ferrite/martensite segmentation of DP800 SEM images. We compare B0 (baseline), B1 (human),
B2 (one Claude model) and B3 (cheap + strong Claude model) under the same budget and scoring.

## Setup (once per person)
**With [uv](https://docs.astral.sh/uv/) (recommended).** Dependencies are listed in `pyproject.toml`; the exact versions
everyone uses are pinned in `uv.lock` (both in git).
```bash
uv sync                            # creates .venv/ with the exact versions from uv.lock
.venv\Scripts\activate             # Windows (macOS/Linux: source .venv/bin/activate)
python scripts/prepare_data.py     # data/raw/{train,val,test} (in git) -> data/processed/ (labels 0/1/255)
python tests/test_metrics.py       # checks the frozen scoring code (6 hand-computed tests, numpy only)
```
Without activating, prefix commands with `uv run`, e.g. `uv run python scripts/prepare_data.py`.
To add a package: `uv add <package>`, then commit `pyproject.toml` and `uv.lock` together. Never edit `uv.lock` by hand.

**Without uv (e.g. Google Colab).** `requirements.txt` is kept for pip (minimum versions only, not pinned):
```bash
pip install -r requirements.txt && pip install -e .
python scripts/prepare_data.py
```
The raw data is already in git, split into folders: `data/raw/train` (144), `data/raw/val` (20), `data/raw/test` (7),
each with `input/` (SEM images) and `output/` (masks). `download_data.py` + `make_split.py` only rebuild it from Zenodo.

## Steps, in order
1. **Data**: `prepare_data.py`, then `check_data.py` (leakage check).
2. **Freeze**: train B0, set `frozen: true` in `experiment_spec.yaml`, commit, tag `v-freeze`.
3. **B1 / B2 / B3**: one branch each, made from the `v-freeze` tag. Same budget, every try logged in `logs/<variant>/`.
4. **Final**: merge the branches into main (no conflicts: each touches only its own folders), then best config of each variant, seeds 0, 1, 2, test set once.
5. **Report**: `report/make_report.py`.
6. **Submit**: checklist in [docs/submission.md](docs/submission.md).

Challenge brief: [docs/challenge-1-21-brief.md](docs/challenge-1-21-brief.md). Team decisions: [docs/decisions.md](docs/decisions.md).

## Folders
| Folder | What | Who may change it |
|---|---|---|
| `experiment_spec.yaml` | split, seeds, budget, LLM models. Frozen before B1–B3 | team decision only |
| `src/steelseg/` | data loading, training loop, scoring, logging | nobody after freeze |
| `scripts/` | download, prepare, data check (+ one-time split) | A, B |
| `variants/b0_baseline/` | B0: U-Net + ResNet34, CE+Dice, untuned | frozen |
| `variants/b1_human/` | B1: `config.yaml`, `model.py`, `NOTES.md` | B1 person |
| `variants/b2_agent/`, `b3_agent/` | agent workspaces (`config.yaml`, `model.py`) | only the agent |
| `agent/` | agent loop, LLM calls, paper search, sandbox | C, D |
| `tests/` | hand-computed tests for `src/steelseg/metrics.py` | anyone (never change `src/` to make a test pass) |
| `logs/<variant>/` | one folder per variant: `runs.jsonl`, `llm_calls.jsonl`, `decisions.jsonl`, `test_results.jsonl`, `time_log.csv` | written by code (time log by hand), only on that variant's branch |
| `report/` | `make_report.py` → comparison table + figures | A |
| `test_set.sha256` | SHA-256 seal of the 14 test files, checked by `scripts/seal_test_set.py` | nobody (written once) |
| `data/raw/{train,val,test}/` | the 171 original pairs from Zenodo, split 144/20/7 | nobody (read only) |
| `data/processed/`, `outputs/` | converted data, weights, predictions | **not in git** |

## Commands
```bash
python -m steelseg.train --variant b0 --dir variants/b0_baseline                       # B0
python -m steelseg.train --variant b1 --dir variants/b1_human --try 1 \
       --hypothesis "..." --reason "..." --source "doi:..."                             # B1, one try
python -m agent.loop --variant b2                                                      # B2 (or b3)
python -m steelseg.evaluate --run-id <run_id> --final                                  # test set, final runs only
python scripts/seal_test_set.py                                                        # test set unchanged + used once per run
python report/make_report.py
```
How we work: [docs/how-we-work.md](docs/how-we-work.md). Data details: [docs/data.md](docs/data.md).
