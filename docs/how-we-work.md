# How we work

**Freeze (A, on main):** prepare, check, run B0, set `frozen: true` in the spec, commit, tag `v-freeze`.
Nothing in `src/`, `scripts/`, `agent/`, `data/raw/` or the spec changes after that tag.

**Branches:** one per variant, made from the tag: `git switch -c b1 v-freeze` (same for b2, b3).
On your branch you change ONLY `variants/<your variant>/` and `logs/<your variant>/`.
At the end all branches are merged into main. They touch different files, so there are no conflicts.
A bug in frozen code? Fix it on main, note it in `docs/decisions.md`, and everyone merges main into their branch.

**Every try (B1, B2, B3)**
1. Change only `config.yaml` / `model.py` in your variant folder. One idea per try.
2. Train with `steelseg.train` (the agent does this itself). Give hypothesis, reason and source.
3. Compare validation mIoU and martensite-fraction error with your best so far. Keep or discard.
4. Same budget for everyone: `budget` in `experiment_spec.yaml`. A crashed try still counts.

**Rules**
- B1: no ChatGPT/Claude. Papers, Google, docs only. Write each try in `variants/b1_human/NOTES.md`.
- B2/B3: no human edits. Any manual fix (crash, stuck loop) = intervention, log it in `logs/<variant>/time_log.csv`.
- Nobody looks at the test set until the final step.

**Time log** (`logs/<variant>/time_log.csv`, by hand): one row per work block. Setup work goes in `logs/b0/`.
`counts_for_comparison = no` for setup and reading-in.

**Final step (A, on main after merging)**: `notebooks/final_eval_colab.ipynb` (or `python report/final_eval.py`) retrains the best config of each variant with seeds 0, 1, 2 and scores each model once on test (logs: `final_runs.jsonl`, `test_results.jsonl`). Then `python scripts/seal_test_set.py` and `python report/make_report.py`.

**Git**: small commits, message starts with the variant, e.g. `b1: try 3 focal loss`.
Logs are committed (they are the evidence). Weights and data are not.
