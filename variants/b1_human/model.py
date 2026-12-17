"""B1 try 4 (hypothesis H5): B0 with a microscopy-pretrained encoder (ImageNet -> MicroNet) instead of ImageNet only.

Tries 1-3 were discarded, so everything is B0 (U-Net + ResNet34, default loss, flips/rotations, AdamW) except the
encoder's starting weights: ResNet34 pretrained on ImageNet and then fine-tuned on MicroNet (>100k micrographs),
Stuckner et al. 2022, npj Comput Mater 8, 200, doi:10.1038/s41524-022-00878-5. Weights: NASA, MIT licence,
github.com/nasa/pretrained-microscopy-models (same URL as pmm.util.get_pretrained_microscopynet_url).
The 3-channel first conv is summed to 1 channel, as segmentation_models_pytorch does for ImageNet weights.

Variant contract: build_model(cfg) REQUIRED; loss / train_transform / optimizer: defaults."""
import segmentation_models_pytorch as smp
import torch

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
