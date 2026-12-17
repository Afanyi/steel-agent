"""B1 try 2 (hypothesis H4): B0 + intensity augmentation as in nnU-Net (training only).

Try 1 (CLAHE) was discarded, so the model is B0's again (plain U-Net + ResNet34).
New: train_transform = B0's flips/90-degree rotations, then the intensity part of the nnU-Net default augmentation
(Gaussian noise, Gaussian blur, brightness, contrast, low resolution, gamma), with nnU-Net's probabilities and ranges
(nnunetv2/training/nnUNetTrainer/nnUNetTrainer.py, get_training_transforms). nnU-Net applies these to z-scored images,
so we z-score each image, augment, and map back to its own mean/std. Val/test images are never augmented.

Variant contract: build_model(cfg) REQUIRED; train_transform(img, mask) optional (used here); loss/optimizer: defaults."""
import random

import numpy as np
import segmentation_models_pytorch as smp
import torch
import torch.nn.functional as F

from steelseg.data import default_train_transform

_CFG = {}


def build_model(cfg):
    _CFG.clear(); _CFG.update(cfg)  # train_transform has no cfg argument, so it reads the switches from here
    return getattr(smp, cfg.get("arch", "Unet"))(
        encoder_name=cfg.get("encoder", "resnet34"),
        encoder_weights="imagenet" if cfg.get("pretrained", True) else None,
        in_channels=1,
        classes=2,
    )


def _bg(lo, hi):
    """nnU-Net BGContrast sampling: half the time a factor below 1, else above 1."""
    return random.uniform(lo, min(1.0, hi)) if random.random() < 0.5 and lo < 1 else random.uniform(max(lo, 1.0), hi)


def _blur(x, sigma):
    r = int(np.ceil(3 * sigma))
    k = torch.exp(-torch.arange(-r, r + 1, dtype=torch.float32) ** 2 / (2 * sigma ** 2)); k = k / k.sum()
    x = F.conv2d(F.pad(x[None, None], (r, r, 0, 0), mode="reflect"), k.view(1, 1, 1, -1))
    x = F.conv2d(F.pad(x, (0, 0, r, r), mode="reflect"), k.view(1, 1, -1, 1))
    return x[0, 0]


def _gamma(x, g, invert):
    if invert:
        x = -x
    mean, std = x.mean(), x.std()
    mn, rng = x.min(), x.max() - x.min()
    x = ((x - mn) / (rng + 1e-7)) ** g * (rng + 1e-7) + mn
    x = (x - x.mean()) / (x.std() + 1e-8) * std + mean  # retain stats (p_retain_stats=1)
    return -x if invert else x


def intensity_augment(img):
    """img: HxW float in [0,1]. Same order, probabilities and ranges as nnU-Net's default training transforms."""
    x = torch.from_numpy(np.ascontiguousarray(img, dtype=np.float32))
    mean, std = x.mean(), x.std().clamp(min=1e-6)
    x = (x - mean) / std                                                  # z-score as in nnU-Net
    if random.random() < 0.1:                                             # Gaussian noise, variance (0, 0.1)
        x = x + torch.randn_like(x) * np.sqrt(random.uniform(0, 0.1))
    if random.random() < 0.2 and random.random() < 0.5:                   # Gaussian blur, sigma (0.5, 1)
        x = _blur(x, random.uniform(0.5, 1.0))
    if random.random() < 0.15:                                            # brightness (multiplicative) 0.75-1.25
        x = x * _bg(0.75, 1.25)
    if random.random() < 0.15:                                            # contrast 0.75-1.25, preserve range
        lo, hi, m = x.min(), x.max(), x.mean()
        x = ((x - m) * _bg(0.75, 1.25) + m).clamp(lo, hi)
    if random.random() < 0.25 and random.random() < 0.5:                  # low resolution, scale (0.5, 1)
        h, w = x.shape; s = random.uniform(0.5, 1.0)
        small = F.interpolate(x[None, None], size=(max(1, round(h * s)), max(1, round(w * s))), mode="nearest")
        x = F.interpolate(small, size=(h, w), mode="bicubic", align_corners=False)[0, 0]
    if random.random() < 0.1:                                             # gamma on inverted image, 0.7-1.5
        x = _gamma(x, _bg(0.7, 1.5), invert=True)
    if random.random() < 0.3:                                             # gamma, 0.7-1.5
        x = _gamma(x, _bg(0.7, 1.5), invert=False)
    return (x * std + mean).clamp(0, 1).numpy()                           # back to [0,1] grey values


def train_transform(img, mask):
    img, mask = default_train_transform(img, mask)                        # B0: flips + 90-degree rotations
    if _CFG.get("intensity_aug", True):
        img = intensity_augment(img)
    return img, mask
