# Additions to the Solution Overview: Challenge 1.21

## Dates
- Hackathon: Tue 15 – Thu 17 Dec.
- **Deadline: Thu 17 Dec, 11:59 PM EST** (Fri 18 Dec, 5:59 AM Berlin time).
- Hand in: ~2-min video, 1–2 page summary (Google Docs), code (GitHub or drive). The upload procedure will be announced later.

## Data
- Labels: `0` ferrite, `1` martensite, `255` ignore. Ignored pixels don't count in training or scoring.
- Check for leakage: several crops may come from the same original image.

## Rules
- **B1:** no ChatGPT or Claude, only papers, Google and docs. Ideally one person does it.
- **B2/B3:** the sandbox runs the scripts, not a person. Every human intervention is logged.
- The agent may only change model and training files, never the scoring code or the split.

## Fixed before B1–B3 start
Split file list, seeds, library versions, scoring code, budget (tries and time per try), Claude model versions, and the B0 model.

## Logging
One line per training run and one per AI call: settings, reason, source, scores, time, tokens, cost. Failed attempts stay in.

## Fairness
At the end, retrain each best model with 3 seeds and report mean ± spread.

## Open questions
1. Where is the 143/20/7 split? Ask Heeju Ahn or on Slack.
2. Is B0 given, or do we build it (e.g. U-Net + ResNet34)?
3. Apply for Claude API credits: https://tally.so/r/J12BPr
4. Compute: Google Colab?
5. Paper search for the agent: Semantic Scholar or arXiv?
6. Budget: how many tries (about 8?) and how long each?
