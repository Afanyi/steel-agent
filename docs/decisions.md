# Decisions

One line per team decision that changes the spec, split or rules. Newest at the bottom.

| Date | Decision | Why | Who |
|---|---|---|---|
| 15 Dec | Raw data (171 pairs) kept in git under `data/raw/` | Zenodo is a 3.6 GB zip and hard to reach; 35 MB is fine | team |
| 15 Dec | Damage pixels (yellow) -> 255 ignore (final) | Challenge has only ferrite/martensite/ignore; organiser did not answer | team |
| 15 Dec | Split stored as folders `data/raw/{train,val,test}` (144/20/7) instead of lists | Easier to see and use | team |
| 16 Dec | Environments managed with uv: dependencies in `pyproject.toml`, exact versions in `uv.lock`; `requirements.txt` kept for pip/Colab | Everyone (and the client) gets the same library versions | Arthur |
| 16 Dec | Metric tests added (`tests/test_metrics.py`) and Dice martensite added to the report (Dice = 2 IoU / (1 + IoU), from the frozen pooled IoU) | The proposal requires Dice; the frozen scoring code stays unchanged | Arthur |
| 16 Dec | Keep 144 training images (171 Zenodo pairs − 20 val − 7 test) instead of the brief's 143 | The brief says 170 pairs but Zenodo has 171; no official list and the organiser could not be asked, so no image is dropped | Arthur |
| 16 Dec | Test set sealed: SHA-256 of the 14 test files in `test_set.sha256`, checked by `scripts/seal_test_set.py` together with the test-use log | Proves the test set was never changed and each final run was evaluated on it only once | Arthur |
