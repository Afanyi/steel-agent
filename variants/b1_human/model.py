"""B1 try 3 (hypothesis H1): B0 + class-weighted cross-entropy (Dice unchanged).

Tries 1 (CLAHE) and 2 (H4 augmentation) were discarded, so the model is B0's again (plain U-Net + ResNet34,
default flips/rotations, default AdamW). New: build_loss = cross-entropy with a weight per class (w_c in
Ronneberger et al. 2015, Eq. 2: weight map that balances class frequencies) + B0's soft Dice.

Variant contract: build_model(cfg) REQUIRED; build_loss(cfg) optional (used here); train_transform / build_optimizer: defaults."""
import segmentation_models_pytorch as smp
import torch
import torch.nn.functional as F

IGNORE = 255


def build_model(cfg):
    return getattr(smp, cfg.get("arch", "Unet"))(
        encoder_name=cfg.get("encoder", "resnet34"),
        encoder_weights="imagenet" if cfg.get("pretrained", True) else None,
        in_channels=1,
        classes=2,
    )


def build_loss(cfg):
    """Class-weighted CE + soft Dice. With class_weights [1, 1] this is exactly B0's default loss."""
    cw = torch.tensor(cfg.get("class_weights", [1.0, 1.0]), dtype=torch.float32)

    def loss(logits, target):
        valid = target != IGNORE
        t = torch.where(valid, target, torch.zeros_like(target))
        weight = cw.to(logits.device)[t] * valid.float()                 # w_c per pixel, 0 on ignore
        ce = F.cross_entropy(logits, target, ignore_index=IGNORE, reduction="none")
        ce = (ce * weight).sum() / weight.sum().clamp(min=1e-6)          # weighted mean
        keep = valid.float().unsqueeze(1)
        prob = logits.softmax(1) * keep
        onehot = F.one_hot(t, logits.shape[1]).permute(0, 3, 1, 2).float() * keep
        inter, denom = (prob * onehot).sum((0, 2, 3)), (prob + onehot).sum((0, 2, 3))
        return ce + (1 - ((2 * inter + 1) / (denom + 1)).mean())         # same Dice as B0
    return loss
