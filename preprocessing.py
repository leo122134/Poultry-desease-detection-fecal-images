import numpy as np
from PIL import Image


def load_image(image_path: str) -> Image.Image:
    return Image.open(image_path).convert("RGB")


def resize_image(image: Image.Image, size=(224, 224)) -> Image.Image:
    return image.resize(size)


def normalize_image(image: Image.Image) -> np.ndarray:
    img_array = np.array(image.resize((224, 224))) / 255.0
    return img_array


def prepare_for_model(image: Image.Image) -> np.ndarray:
    img = resize_image(image)
    img_array = np.array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)
    return img_array


def convert_to_rgb(image: Image.Image) -> Image.Image:
    return image.convert("RGB")
