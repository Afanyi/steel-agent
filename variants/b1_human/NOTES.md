# B1 notes (one block per try)

Rules: no ChatGPT/Claude. Papers, Google, docs only. Log your time in logs/b1/time_log.csv.

## Plan (ranked: most to least promising, after reading the papers)
| Rank | | Hypothesis | Paper basis | Status |
|---|---|---|---|---|
| 1 | H4 | Intensity augmentation (noise, blur, brightness, contrast, gamma) | Medghalchi et al. 2024 (our dataset), Sec. 2.1.1 p. 3: their nnU-Net trains with exactly these; Ronneberger et al. 2015 Sec. 3.1: robustness to grey-value variation. B0 has only flips/rotations | try 2: discarded |
| 2 | H1 | Class-weighted cross-entropy (inverse class frequency) | Ronneberger et al. 2015, Eq. 2 (w_c balances class frequencies). Azimi et al. 2018 Table 2 balance 4 steel classes by patch stride, not ferrite vs martensite (weaker). Martensite = 28.6 % of train pixels, lower IoU | planned (try 3) |
| 3 | C | Boundary-weighted cross-entropy | Ronneberger et al. 2015, Eq. 2 border term (w0 = 10, sigma ~ 5 px); our band version is an approximation | planned (try 4) |
| 4 | H3 | Deeper encoder: ResNet50 instead of ResNet34 (from teammate) | Azimi et al. 2018, Sec. 6 Discussion: "deeper networks show better results than shallower ones i.e. depth matters" (Table 1). Caveat: their comparisons also change training strategy (VGG19 features + SVM 64.84 % vs fine-tuned VGG16 66.50 %), so depth is not isolated. VGG16 would be shallower than ResNet34, so only ResNet50 tests "deeper". Risk: ~1.5–2× slower per step, may hit the 15-min limit (then report stopped_by: time_limit) | planned (try 5) |
| – | A | CLAHE | Zuiderveld 1994 (algorithm only) | try 1: discarded |
Removed (no solid paper basis for our problem, team rule: every change must be justified by a paper and our problem):
- H2 lr 1e-4: Azimi's 1e-4 is for their object-classification CNN, not segmentation; no segmentation paper found that shows a lower lr helps here.
- D morphological post-processing: Medghalchi et al. 2024 (p. 3) deliberately use none, so small martensite islands are not removed.
- E Sobel edge channel: no paper found.

Sequential: keep a try only if val mIoU beats the best so far (B0: 0.8589).

## Try 1: CLAHE (hypothesis A)
- Change: CLAHE on every image before the U-Net (clip limit 2.0, 8×8 tiles), in `model.py` forward(), so train, val and test get the same preprocessing. Everything else = B0.
- Hypothesis: normalising local contrast per image makes the martensite/ferrite contrast more uniform across images, so val mIoU and martensite IoU go up.
- Source: K. Zuiderveld, "Contrast Limited Adaptive Histogram Equalization", in P. S. Heckbert (ed.), *Graphics Gems IV*, Academic Press / Morgan Kaufmann, 1994, pp. 474–485, ISBN 0-12-336155-9.
  Background: S. M. Pizer et al., "Adaptive Histogram Equalization and Its Variations", *Computer Vision, Graphics, and Image Processing* 39, 355–368 (1987).
  (No DOI could be verified for either; no SEM/steel paper using CLAHE verified yet: add one here if you find it.)
- Result: val mIoU 0.8504 (B0 0.8589, −0.0085) → DISCARDED (worse than B0). Reverted to B0 state for try 2.

## Try 2: nnU-Net intensity augmentation (hypothesis H4)
- Change: B0 (CLAHE removed) + `train_transform`: B0's flips/90° rotations, then the intensity part of the nnU-Net default augmentation with its probabilities and ranges: Gaussian noise (p 0.1, variance 0–0.1), Gaussian blur (p 0.1, sigma 0.5–1), brightness ×0.75–1.25 (p 0.15), contrast 0.75–1.25 (p 0.15), low resolution 0.5–1 (p 0.125), gamma 0.7–1.5 (p 0.1 inverted, p 0.3 normal). Applied on the z-scored image, mapped back to [0,1]. Training only.
- Hypothesis: SEM images vary in brightness, contrast and noise (etching, preparation, imaging); training with this variation improves generalisation, so val mIoU goes up.
- Source: S. Medghalchi et al., "Automated segmentation of large image datasets using artificial intelligence for microstructure characterisation and damage analysis", *Materials & Design* 243, 113031 (2024), Sec. 2.1.1 (nnU-Net default augmentation). Parameters from nnU-Net v2 code (nnUNetTrainer.get_training_transforms). Background: Ronneberger et al. 2015, Sec. 3.1.
  Note: Azimi et al. 2018 only used rotations (+~2–3 pp, Table 2) and tested noise robustness (Fig. 8b), but never augmented grey values.
- Result: val mIoU 0.8568 (best so far B0 0.8589, −0.0021) → DISCARDED. Reverted to B0 state for try 3.

## Try 3: class-weighted cross-entropy (hypothesis H1)
- Change: B0 (tries 1 and 2 removed) + `build_loss`: cross-entropy weighted per class with inverse pixel frequency of the 144 train masks (ferrite 0.573, martensite 1.427; mean 1), soft Dice unchanged.
- Hypothesis: martensite is the minority class (28.6 % of train pixels) and has the lower IoU in B0 (val 0.793 vs 0.925); weighting it up makes the model miss fewer martensite pixels, so martensite IoU and val mIoU go up.
- Source: O. Ronneberger, P. Fischer, T. Brox, "U-Net: Convolutional Networks for Biomedical Image Segmentation", MICCAI 2015, LNCS 9351, doi:10.1007/978-3-319-24574-4_28, Sec. 3, Eq. 2 (w_c: weight map that balances class frequencies). Related: Azimi et al. 2018, Sci Rep 8, 2128, Table 2 (class balancing 87.98 → 90.97 %, done by sampling, not by loss weights).
- Result (val mIoU / frac. error):  kept / discarded

