"""B1 try 7 (hypothesis C): kept state of try 4 (MicroNet encoder) + boundary-weighted cross-entropy (+ B0 Dice).

Tries 5 (TopK) and 6 (dropout) were discarded. New: build_loss = CE with weight 1 + boundary_weight in a band of
boundary_width px around ferrite/martensite boundaries (1 elsewhere, 0 on ignore) + B0's soft Dice. Idea: border term of
the U-Net weight map, Ronneberger et al. 2015, Eq. 2 (there: extra weight on thin gaps between touching objects;
here approximated as a band around all phase boundaries).
Encoder (kept from try 4): ResNet34 pretrained on ImageNet and then fine-tuned on MicroNet (>100k micrographs),
Stuckner et al. 2022, npj Comput Mater 8, 200, doi:10.1038/s41524-022-00878-5. Weights: NASA, MIT licence,
github.com/nasa/pretrained-microscopy-models (same URL as pmm.util.get_pretrained_microscopynet_url).
The 3-channel first conv is summed to 1 channel, as segmentation_models_pytorch does for ImageNet weights.

Variant contract: build_model(cfg) REQUIRED; build_loss(cfg) optional (used); train_transform / optimizer: defaults."""
import segmentation_models_pytorch as smp
import torch
import torch.nn.functional as F

IGNORE = 255

URL = ("https://nasa-public-data.s3.amazonaws.com/microscopy_segmentation_models/"
       "{encoder}_pretrained_imagenet-microscopynet_v1.0.pth.tar")


def build_model(cfg):
    weights = cfg.get("encoder_weights", "imagenet")
    pretrained = cfg.get("pretrained", True)
    model = getattr(smp, cfg.get("arch", "Unet"))(
        encoder_name=cfg.get("encoder", "resnet34"),
        encoder_weights="imagenet" if pretrained and weights == "imagenet" else None,
        in_channels=1,
        classes=2,
    )
    if pretrained and weights == "imagenet-micronet":
        sd = torch.hub.load_state_dict_from_url(URL.format(encoder=cfg.get("encoder", "resnet34")),
                                                map_location="cpu", weights_only=True)
        sd = {k.replace("module.", ""): v for k, v in sd.items()}
        sd = {k: v for k, v in sd.items() if not k.startswith("fc.")}  # classifier head is not used
        sd["conv1.weight"] = sd["conv1.weight"].sum(1, keepdim=True)    # RGB -> 1 grey channel
        model.encoder.load_state_dict(sd, strict=True)
    return model


def boundary_band(target, width):
    """True where a pixel is within width//2 px of the other phase (ignore pixels excluded)."""
    valid = target != IGNORE
    t = torch.where(valid, target, torch.zeros_like(target)).float().unsqueeze(1)
    k = int(width) | 1  # odd kernel
    dil = F.max_pool2d(t, k, stride=1, padding=k // 2)
    ero = -F.max_pool2d(-t, k, stride=1, padding=k // 2)
    return ((dil - ero) > 0).squeeze(1) & valid


def build_loss(cfg):
    """Boundary-weighted CE + soft Dice (Dice identical to B0's default loss)."""
    w_b, width = float(cfg.get("boundary_weight", 2.0)), int(cfg.get("boundary_width", 5))

    def loss(logits, target):
        valid = target != IGNORE
        t = torch.where(valid, target, torch.zeros_like(target))
        weight = (1 + w_b * boundary_band(target, width).float()) * valid.float()
        ce = F.cross_entropy(logits, target, ignore_index=IGNORE, reduction="none")
        ce = (ce * weight).sum() / weight.sum().clamp(min=1e-6)
        keep = valid.float().unsqueeze(1)
        prob = logits.softmax(1) * keep
        onehot = F.one_hot(t, logits.shape[1]).permute(0, 3, 1, 2).float() * keep
        inter, denom = (prob * onehot).sum((0, 2, 3)), (prob + onehot).sum((0, 2, 3))
        return ce + (1 - ((2 * inter + 1) / (denom + 1)).mean())
    return loss
