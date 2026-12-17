# B1 notes (one block per try)

Rules: no ChatGPT/Claude. Papers, Google, docs only. Log your time in logs/b1/time_log.csv.

## Plan (hypotheses from looking at the SEM images)
| | Hypothesis | Why | Status |
|---|---|---|---|
| A | Per-image contrast normalisation (CLAHE) helps | Brightness/contrast differ between images; what separates the phases is the local martensite/ferrite contrast, not absolute grey values | try 1 |
| C | Boundary-weighted loss helps | Most errors sit at phase boundaries | planned |
| E | Sobel edge map as an extra input channel helps | Dark etching grooves mark the interfaces | planned |
| D | Morphological post-processing in forward() helps | Removes small speckles / fills holes; eval code is frozen, so it must live in the model | planned |
Order: A → C → E → D (+ follow-ups). Keep a try only if val mIoU beats the best so far (B0: 0.8589).

## Try 1: CLAHE (hypothesis A)
- Change: CLAHE on every image before the U-Net (clip limit 2.0, 8×8 tiles), in `model.py` forward(), so train, val and test get the same preprocessing. Everything else = B0.
- Hypothesis: normalising local contrast per image makes the martensite/ferrite contrast more uniform across images, so val mIoU and martensite IoU go up.
- Source: K. Zuiderveld, "Contrast Limited Adaptive Histogram Equalization", in P. S. Heckbert (ed.), *Graphics Gems IV*, Academic Press / Morgan Kaufmann, 1994, pp. 474–485, ISBN 0-12-336155-9.
  Background: S. M. Pizer et al., "Adaptive Histogram Equalization and Its Variations", *Computer Vision, Graphics, and Image Processing* 39, 355–368 (1987).
  (No DOI could be verified for either; no SEM/steel paper using CLAHE verified yet: add one here if you find it.)
- Result (val mIoU / frac. error):  kept / discarded
