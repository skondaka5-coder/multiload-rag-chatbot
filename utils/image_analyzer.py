from PIL import Image
from transformers import BlipForConditionalGeneration, BlipProcessor

_processor = BlipProcessor.from_pretrained(  # nosec B615
    "Salesforce/blip-image-captioning-base",
    revision="main",
)

_model = BlipForConditionalGeneration.from_pretrained(  # nosec B615
    "Salesforce/blip-image-captioning-base",
    revision="main",
)


def analyze_image(image_path: str) -> str:
    image = Image.open(image_path).convert("RGB")

    inputs = _processor(
        images=image,
        return_tensors="pt",
    )

    output = _model.generate(**inputs)

    caption = str(
        _processor.decode(
            output[0],
            skip_special_tokens=True,
        )
    )

    return caption
