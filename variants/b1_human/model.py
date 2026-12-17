"""B1 try 1 (hypothesis A): CLAHE contrast normalisation per image, then the B0 U-Net.

Variant contract (same for every variant):
  build_model(cfg) -> nn.Module          REQUIRED. Input (N,1,512,512) in [0,1], output logits (N,2,H,W).
  build_loss / train_transform / build_optimizer: optional, B1 uses the defaults (CE + Dice, flips/rotations, AdamW).

Why CLAHE sits inside forward(): the frozen pipeline only lets a variant change the TRAINING transform; validation
and test images go straight to the model. Putting CLAHE in forward() applies exactly the same preprocessing to
train, val and test, without touching the frozen code. It has no trainable weights and runs on the CPU (numpy).
Settings in config.yaml: clahe (on/off), clahe_clip_limit (OpenCV-style clip limit), clahe_tiles (tiles per side)."""
import numpy as np
import segmentation_models_pytorch as smp
import torch
import torch.nn as nn


def clahe(img, clip_limit=2.0, tiles=8):
    """Contrast Limited Adaptive Histogram Equalization (Zuiderveld 1994) for one uint8 HxW image.
    Per tile: histogram, clipped at clip_limit x the mean bin height, excess spread evenly over all bins,
    cumulative histogram = grey-value mapping. Each pixel is mapped with a bilinear blend of the 4 nearest
    tiles' mappings, so there are no tile edges. Same idea as OpenCV's createCLAHE(clipLimit, tileGridSize)."""
    h, w = img.shape
    th, tw = -(-h // tiles), -(-w // tiles)                      # tile size, rounded up
    pad = np.pad(img, ((0, th * tiles - h), (0, tw * tiles - w)), mode="reflect")
    t = pad.reshape(tiles, th, tiles, tw).transpose(0, 2, 1, 3).reshape(tiles * tiles, th * tw)
    hist = np.stack([np.bincount(r, minlength=256) for r in t]).astype(np.float64)   # (tiles², 256)
    n = th * tw
    limit = max(1.0, clip_limit * n / 256)
    excess = np.clip(hist - limit, 0, None).sum(1, keepdims=True)
    hist = np.minimum(hist, limit) + excess / 256
    lut = (np.cumsum(hist, 1) * (255.0 / n)).reshape(tiles, tiles, 256)
    def axis(size, ts):
        g = (np.arange(size) + 0.5) / ts - 0.5                   # position in tile-centre units
        f = np.floor(g).astype(int)
        return np.clip(f, 0, tiles - 1), np.clip(f + 1, 0, tiles - 1), (g - f)
    y0, y1, wy = axis(h, th)
    x0, x1, wx = axis(w, tw)
    y0, y1, wy = y0[:, None], y1[:, None], wy[:, None]
    v = img.astype(int)
    top = (1 - wx) * lut[y0, x0, v] + wx * lut[y0, x1, v]
    bot = (1 - wx) * lut[y1, x0, v] + wx * lut[y1, x1, v]
    return np.clip((1 - wy) * top + wy * bot, 0, 255)


class ClaheUnet(nn.Module):
    def __init__(self, cfg):
        super().__init__()
        self.use_clahe = bool(cfg.get("clahe", True))
        self.clip, self.tiles = float(cfg.get("clahe_clip_limit", 2.0)), int(cfg.get("clahe_tiles", 8))
        self.net = getattr(smp, cfg.get("arch", "Unet"))(
            encoder_name=cfg.get("encoder", "resnet34"),
            encoder_weights="imagenet" if cfg.get("pretrained", True) else None,
            in_channels=1,
            classes=2,
        )

    @torch.no_grad()
    def preprocess(self, x):
        imgs = (x[:, 0].clamp(0, 1) * 255).round().to(torch.uint8).cpu().numpy()
        out = np.stack([clahe(i, self.clip, self.tiles) for i in imgs]) / 255.0
        return torch.from_numpy(out).to(x.device, x.dtype)[:, None]

    def forward(self, x):
        if self.use_clahe:
            x = self.preprocess(x)
        return self.net(x)


def build_model(cfg):
    return ClaheUnet(cfg)
