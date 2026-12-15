# Data

**Source:** Zenodo 11224127 (CC BY 4.0), one 3.6 GB zip. We need only `0_nnU_Net/nnU_Net.zip → nnU_Net/data/`
(~35 MB): 164 training + 7 test images (512×512 SEM) with masks. They are in git, already split (see below).
`scripts/download_data.py` + `scripts/make_split.py` can rebuild them from Zenodo.

**Masks:** RGB, 3 colours. Mapped by `scripts/prepare_data.py`:
blue → 0 ferrite, teal → 1 martensite, yellow (damage, <1 % of pixels) → 255 ignore.

**Split (fixed, in folders):** `data/raw/{train,val,test}/{input,output}/<n>.png`, file names = Zenodo numbers.
test = Zenodo's 7 test images (same as the paper). val = 20 training images in blocks of 4 neighbouring ids
(seed 0), so neighbouring crops don't end up on both sides. train = the other 144. Made once by `scripts/make_split.py`.

**Open (ask Heeju Ahn / Slack):**
- The challenge says 170 pairs, 143/20/7. Zenodo has 171 (164 + 7). Which one is dropped, and is there an official list?
  If yes, move the files by that list.
- Is damage really "ignore" (255)? That is our assumption.
