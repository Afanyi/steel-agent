# Solution Overview: Challenge 1.21

**Goal:** Find out whether an AI agent can improve a computer-vision model as well as a human researcher, and what each approach costs.

## The task
We have about 170 microscope photos of steel. Each pixel is one of two materials: **ferrite** (soft) or **martensite** (hard). A model has to colour each photo by material. The share of martensite in a photo matters most, because it decides how strong the steel is.

## What we compare
Everyone starts from the same simple model, then four contestants try to improve it:

| Contestant | Who does the work |
|---|---|
| **B0: Starting point** | A standard, untuned model. The reference everyone must beat. |
| **B1: Humans** | Our team members improve the model by hand and write down how many minutes they spend. |
| **B2: AI agent, one model** | An AI does the researcher's job on its own, always using the same Claude model. |
| **B3: AI agent, smart choice** | The same AI, but it picks a cheap, fast Claude model for easy steps and a stronger one for hard steps. |

## How the AI agent works
It repeats a loop, like a researcher would:
1. **Read:** search scientific papers for ideas ("how do others find small regions?").
2. **Plan:** decide on one change and say why ("small hard spots are missed, so try a different loss").
3. **Try:** write a short training script for that change.
4. **Test:** we run the script and get a score back.
5. **Learn:** look at what went wrong and decide the next step.

It does this a fixed number of times (about 8 tries), the same as the humans get.

## Safety
The AI writes code that we run. So that code runs in a closed box: it can't see our API key, is stopped after 15 minutes, and never sees the final test photos.

## Keeping it fair
- Everyone uses the same photos, the same number of tries and the same scoring code.
- 7 photos are kept secret until the very end. Each contestant's best model is tested on them exactly once, so nobody can cheat by tuning on them.

## What we measure
- **Quality:** how accurately each material is coloured, and how close the martensite share is to the truth.
- **Cost:** human minutes, computer time, number of AI calls and the money they cost.

## What we hand in
- a table comparing B0, B1, B2 and B3;
- pictures for each test photo showing the original, the correct answer, the starting model, the best model, and where it's wrong;
- all code, the saved models and a log explaining every decision the AI made;
- an honest section on what didn't work and the limits of the study.

## The 5 work steps
1. Prepare the photos and the scoring code.
2. Build and train the starting model, and measure how long one try takes.
3. Build the agent's tools (paper search, running code in the closed box).
4. Build the agent and let B2 and B3 run.
5. Final test and the report.

## In one sentence
We let humans and an AI each try to improve the same steel-photo model under the same rules, then compare who did better and at what cost.

---
Details: [analysis](analysis/2026-12-14-challenge-1-21-agent-segmentation.md) · [plan](plans/2026-12-15-challenge-1-21-agent-segmentation-plan.md)
