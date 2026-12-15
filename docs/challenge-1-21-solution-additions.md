# Additions to the Solution Overview: Challenge 1.21

These points add to the existing *Solution Overview*. Where the two documents differ, the decision we need to make is marked **→ decide**.

---

## 1. Data details

| Topic | What to do |
|---|---|
| **Labels** | `0` = ferrite, `1` = martensite, `255` = ignore. Pixels with `255` are excluded from the loss **and** from scoring. |
| **Split** | Fixed: 143 training / 20 validation / 7 test. Validation is for decisions, test only for the final evaluation. |
| **Leakage check** | Several crops may come from the same original image. Check this at the start so near-identical crops don't end up in both training and test. |
| **Where to get it** | The prepared split is **not** in the original Zenodo record and not in the challenge GitHub folder (that only has the README and proposal). → open question, see section 8. |

---

## 2. Rules for B1 (humans)

- Allowed: papers, Google, library documentation.
- **Not allowed: ChatGPT, Claude or other chat LLMs.** Otherwise we compare "human + AI" with "AI", and the B1 vs. B2 comparison loses its meaning.
- Ideally **one person** does B1, so the time measurement stays clean.
- B1 also records *why* each change was made and *which source* it came from, just like the agent.

---

## 3. Rules for B2/B3 (agent)

- The loop runs **automatically**: the sandbox runs the agent's script and passes the score back. No human copies results back and forth.
  → The overview says "we run the script". Clarify that this means the sandbox, not a person.
- If a human has to step in (crash, stuck loop), that counts as an **intervention** and is logged.
- The agent may only change defined files (e.g. `config.yaml`, `model.py`), not the scoring code or the data split.
- Every decision is linked to a hypothesis and a literature source (as described in the challenge proposal).

---

## 4. Set once, then never change

One shared file in the repo (e.g. `experiment_spec.yaml`), fixed **before** B1–B3 start:

- list of file names per split (train / val / test)
- seeds
- Python libraries with exact versions (`requirements.txt`)
- scoring code (everyone measures the same way)
- budget: number of tries (overview: ~8 → **decide**) and max. epochs / max. time per try
- for B2/B3: LLM model IDs with exact version, temperature 0, fixed system prompt
- B0 config and weights (frozen)

---

## 5. What we log

Recommended format: one JSON line per training run (`runs.jsonl`), one per LLM call (`llm_calls.jsonl`).

### Per training run (B0–B3)
- run ID, variant, timestamp, Git commit
- full config (model, encoder, loss, learning rate, optimizer, epochs, batch size, augmentation, preprocessing) + seed
- hypothesis, reason, literature source, result: kept / discarded
- validation scores (see section 6)
- training time, total time, hardware
- path to saved weights and predictions

### Per LLM call (B2/B3)
- model + version, prompt, response
- tokens in/out, cost, latency, retries
- B3 only: which model for which task, and why

### Time log (everyone)
- person, variant, start, end, activity
- B2/B3: number of human interventions
- setup and reading-in time logged **separately**; it doesn't count toward the comparison

Failed attempts stay in the log.

---

## 6. Metrics in detail

| Category | Metric |
|---|---|
| Segmentation | IoU per phase (ferrite, martensite), mean IoU, precision, recall |
| Phase share | martensite share error in **percentage points**, signed and as mean absolute error |
| Efficiency | human minutes, interventions, compute time, LLM calls, tokens, cost |

---

## 7. Robustness

GPU training is never 100 % deterministic. At the end we retrain the best config of each variant with **3 different seeds** and report **mean ± standard deviation**. This makes the comparison much more convincing for the jury.

---

## 8. Open questions (clarify today)

1. **Dataset:** Where is the prepared 143/20/7 split? → ask Heeju Ahn (hjahn8395@g.skku.edu) or Slack
2. **B0:** Is it provided, or does each team define it? (Suggestion if we build it: U-Net with a pretrained ResNet34 encoder, `segmentation_models_pytorch`)
3. **API credits:** apply for Claude API credits → https://tally.so/r/J12BPr
4. **Compute:** Google Colab?
5. **Literature search:** which API for the agent (e.g. Semantic Scholar, arXiv)?
6. **Budget:** number of tries and max. epochs per try (→ section 4)
7. **Submission:** confirm format and deadline (last year: GitHub repo, 2–3 min video, max. 2-page document)

---

## 9. Roles (suggestion)

| Person | Task |
|---|---|
| **A** | B0 + shared code (data loading, training, scoring, logging); must be ready on the morning of day 1. Later: comparison and presentation. |
| **B** | data check (leakage, masks) + B1 |
| **C** | B2 (agent loop, sandbox, literature search) |
| **D** | B3 (builds on C's loop) + cost tracking |

---

## 10. Presentation

- **Main slide:** for the same image, side by side: original, correct answer, B0, best model, error map.
- **Comparison table:** B0–B3 with accuracy, martensite share error, human time, compute time, cost.
- **Story:** "Can an AI agent build better models than a human, and what does it cost?"
- Show at least one failure case honestly; scientific juries value that.
