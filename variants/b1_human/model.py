"""B1 try 6 (hypothesis H8): kept state of try 4 (MicroNet encoder) + 50 % dropout before the segmentation head.

Try 5 (TopK + Dice) was discarded, so the loss is B0's default again. New: nn.Dropout(p=0.5) on the decoder output,
right before the segmentation head (3x3 conv) (active in training only; model.eval() switches it off).
Shen et al. 2021, J. Mater. Sci. Technol. 93, 191-204, doi:10.1016/j.jmst.2021.04.009, Sec. 2.2.1: U-Net for SEM
images of DP steel with "batch normalization and dropout regularization with a rate of 50%" against overfitting.
Encoder (kept from try 4): ResNet34 pretrained on ImageNet and then fine-tuned on MicroNet (>100k micrographs),
Stuckner et al. 2022, npj Comput Mater 8, 200, doi:10.1038/s41524-022-00878-5. Weights: NASA, MIT licence,
github.com/nasa/pretrained-microscopy-models (same URL as pmm.util.get_pretrained_microscopynet_url).
The 3-channel first conv is summed to 1 channel, as segmentation_models_pytorch does for ImageNet weights.

Variant contract: build_model(cfg) REQUIRED; loss / train_transform / optimizer: defaults."""
import segmentation_models_pytorch as smp
import torch
import torch.nn as nn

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
    p = float(cfg.get("head_dropout", 0.0))
    if p > 0:
        model.segmentation_head = nn.Sequential(nn.Dropout(p), model.segmentation_head)
    return model
