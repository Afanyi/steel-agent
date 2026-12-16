# Challenge 1.21 submission guide

As of 2026-12-16. Based on the 2024/2025 winners analysis in [hackathon-winners/winners-summary.md](hackathon-winners/winners-summary.md).

## What we hand in

We submit three things by **Thu 17 Dec, 11:59 PM EST (Fri 18 Dec, 05:59 Berlin)**: a public repo, a short paper of about 2 pages, and a 2–3 minute video. This matches what every 2025 winner handed in. The organisers will announce the upload procedure; all data, code and results must be fully open.

| Deliverable | Format | Length | Modelled on |
| --- | --- | --- | --- |
| Code + results | Public GitHub repo (`Afanyi/steel-agent`) | Paper-style README | GANder (2024, 1st) |
| Short paper | Google Doc or PDF | 2 pages, one large figure | H-065 (2025, 2nd Overall) |
| Video | YouTube or Drive link | 2–3 min | All 2025 winners (mandatory in 2025) |

Open question: the exact upload form and whether a 1st-page abstract is required. Check the agenda page on 17 Dec.

## What past winners did

The winners of 2024 and 2025 did not win on size: several repos had 2–10 files. They won on a clear story, one strong figure and honesty about what failed.

| Project | Prize | What we copy |
| --- | --- | --- |
| GANder (pix2pix, PFM) | 2024, 1st | Paper-style README; a **good and a bad example** with a physical explanation; names possible leakage between train and test |
| AutoScriptCopilot (TEM agent) | 2024, 2nd | Explains **why** each agent design choice was made; a mock mode so it runs without hardware |
| Structure Discovery (nc-AFM) | 2024, 3rd | Clear motivation; won even with training unfinished |
| H-051 STEM digital twin | 2025, Overall | **One architecture figure** explains the project; LLM used only where it fits, the rest is classic code |
| H-065 EBSD microstructure | 2025, 2nd Overall | Exactly 2 pages, **key sentences in bold**, numbered concepts linked to the figure, prior work marked in a footnote |
| H-068 TwinSpec (GIWAXS) | 2025, 2nd (Covalent) | Every value traceable to its source; openly said the code was written with ChatGPT's help |
| H-064 RONIN (Ronchigrams) | 2025, 3rd (Covalent) | Simple ResNet done cleanly; results **per class**, weak classes explained, not hidden |

H-065 is closest to us: it is also about metal microstructure. Use its 2-page layout as the template.

## The 2-page short paper

The paper follows H-065: problem first, a measurable goal, numbered concepts, one large figure on page 2, and bold key sentences a judge finds in 30 seconds.

1. **Title, authors, affiliations.** Title states the question, e.g. *Can a literature-guided Claude agent tune a steel-segmentation model as well as a human?*
2. **Problem (first paragraph).** Martensite fraction sets the strength of DP800 steel; tuning segmentation models is slow, person-dependent and hard to reproduce. Goal in one number: beat B0's val mIoU of 0.859 and its 1.40 pp fraction error.
3. **Setup.** Dataset (Zenodo 11224127, CC BY 4.0, 144/20/7 split), the four contestants B0–B3, the shared budget (8 tries, 50 epochs, 15 min per try, $25 LLM cap per variant).
4. **Method as numbered concepts** ①②③, matching the numbers in the architecture figure:
    1. ① Frozen harness: same data, scoring and seeds for everyone; test set used once.
    2. ② Agent loop: summarise → search papers → plan one change → train in sandbox → keep or discard.
    3. ③ B3 model routing: cheap model for summaries and search, strong model for planning and code.
5. **Results.** The comparison table, then one sentence each on quality, cost and human effort. Bold the main finding.
6. **Error analysis.** One good and one bad test image, explained in materials terms (e.g. small martensite islands missed, boundaries blurred).
7. **Limitations and next steps.** See the transparency section below.
8. **References (3–5).** The dataset paper ([doi:10.1016/j.matdes.2024.113031](https://doi.org/10.1016/j.matdes.2024.113031)), the Zenodo record, and the papers the agent and B1 cited for their best change.

Link the repo and the video at the top of page 1.

## Figures and table

We need four exhibits; the first two are mandatory. `report/make_report.py` already builds the table and the per-image panels.

| # | Exhibit | Content | Source | Inspired by |
| --- | --- | --- | --- | --- |
| 1 | Architecture figure | Agent loop Read → Plan → Try → Test → Learn, sandbox, B2 vs B3 model choice, logs marked, numbers ①②③ | Draw by hand | H-051 Fig. 1, H-065 Fig. 1 |
| 2 | Comparison table B0–B3 | mIoU, IoU per phase, martensite fraction error (pp), human minutes, compute minutes, LLM calls, LLM cost ($); mean ± spread over seeds 0, 1, 2 | `report/comparison.md` | H-064 (per-class results) |
| 3 | Test-image panels | SEM image \| ground truth \| B0 \| best model \| error map; one good and one bad example | `report/figures/` | GANder Fig. 2 |
| 4 | Progress over tries (optional) | Best val mIoU after each of the 8 tries, one line each for B1, B2, B3 | `logs/<variant>/runs.jsonl` | Our own idea |

A cost-vs-quality plot (LLM $ or human minutes on x, test mIoU on y, one point per variant) would show the trade-off the brief asks for at a glance.

## The 2-minute video

The video tells the same story as the paper in six shots. Record screen plus voice; a live clip of the agent running is our version of TwinSpec's live demo.

| Time | Shot | What we say |
| --- | --- | --- |
| 0:00–0:15 | SEM image with martensite highlighted | Martensite share sets steel strength; measuring it needs a good segmentation model |
| 0:15–0:35 | Contestant slide B0–B3 | Question: can a Claude agent tune that model as well as a human, and at what cost? |
| 0:35–1:05 | Architecture figure, then the agent running live | The loop, the sandbox, and how B3 picks a cheap or strong model |
| 1:05–1:30 | One agent decision from `decisions.jsonl` | Hypothesis, the paper it cited, the score before and after |
| 1:30–1:50 | Comparison table and test panels | The main result in one sentence, plus the bad example |
| 1:50–2:10 | Limitations slide, repo link | What did not work, and what we would do next |

Put the video link in the README and on page 1 of the paper.

## Repo and README

The README should read like GANder's: a short paper with run instructions, so a judge can reproduce the result without asking us. RONIN won with no README at all, but our claim is about reproducibility, so we aim higher.

README sections, in order:

1. Title, one-sentence result, links to the paper and the video.
2. Background: the steel, the phases, why the martensite fraction matters.
3. Method: the architecture figure and the four contestants.
4. How to run: install, `prepare_data.py`, train, `agent.loop`, `evaluate --final`, `make_report.py`, and that training needs a GPU (we used a Colab T4).
5. Results: the comparison table and the test panels, good and bad.
6. Limitations and next steps.
7. Transparency statement and references, including the dataset licence (CC BY 4.0).

What must be in the repo:

- All logs under `logs/b0`–`logs/b3`, including failed tries: they are the evidence for every agent decision.
- The best `config.yaml` and `model.py` of each variant.
- Trained weights linked externally (Drive), as GANder did; `.pt` files stay out of git.
- Pinned library versions (`requirements.lock.txt`).
- The repo set to public before upload.

## Transparency, limitations and prizes

Winners were rewarded, not punished, for honesty: H-065 footnoted its prior work and TwinSpec said its code was written with ChatGPT. For us this matters twice, because B1 must be LLM-free.

**Transparency statement (paper and README):**

- What existed before: the dataset and paper by the challenge organisers, `segmentation_models_pytorch`, the U-Net + ResNet34 baseline design.
- What is new: the frozen harness, the agent loop, the B0–B3 comparison and the logs.
- Where AI helped: the harness and agent code were written with Claude's help; B1 used no LLM (papers, Google and docs only).
- Every human intervention during B2/B3 is listed from `time_log.csv`.

**Limitations to name:**

- One steel (DP800), one source, 171 image pairs; 20 validation and 7 test images give wide error bars.
- Possible leakage between neighbouring crops; we split val in blocks of 4 ids and checked it with `check_data.py`.
- 8 tries per contestant is small; one human in B1 is a sample of one.
- GPU non-determinism, hence 3 seeds; Colab GPU type may vary between sessions.
- Damage pixels set to ignore by team decision; the challenge says 143 training images, Zenodo gives 144.

**Materials interpretation:** say *why* the model fails, not just where. A 2 pp error in martensite fraction is relevant because it shifts predicted strength.

**Prize categories that fit us (2026):** Overall winner, Anthropic's award for the best agent-driven project, and Outstanding application of AI to microscopy.

## Final checklist

Tick these off in order before the upload.

- [ ] B1, B2 and B3 branches merged into `main`, logs included
- [ ] Best config of B0–B3 retrained with seeds 0, 1, 2 and each evaluated once on the test set
- [ ] `make_report.py` run: `report/comparison.md` and `report/figures/` exist
- [ ] Architecture figure drawn, with numbers matching the paper
- [ ] Good and bad test example chosen and explained
- [ ] Time logs filled in for B0 setup and B1
- [ ] Short paper written: 2 pages, bold key sentences, transparency statement, 3–5 references
- [ ] Video recorded (2–3 min) and uploaded with a public link
- [ ] README rewritten in paper style, with paper and video links
- [ ] Weights uploaded to Drive and linked
- [ ] `requirements.lock.txt` added
- [ ] Repo set to public
- [ ] Submitted via the organisers' form before Fri 18 Dec, 05:59 Berlin
