"""Load product images and search marketplaces using their visual content."""

from pathlib import Path

from PIL import Image, ImageOps, UnidentifiedImageError

from aggregator import build_search_links
from formatter import format_search_links


def load_product_image(image_path: str | Path) -> Image.Image:
    path = Path(image_path)
    if not path.is_file():
        raise FileNotFoundError(f"Image file does not exist: {path}")

    try:
        with Image.open(path) as source:
            oriented = ImageOps.exif_transpose(source)
            oriented.load()
            return oriented.convert("RGB")
    except (OSError, UnidentifiedImageError) as error:
        raise ValueError(f"Could not read a valid image from: {path}") from error


def search_by_image(image_path: str | Path) -> str:
    from nn_prompt import generate_search_query

    image = load_product_image(image_path)
    normalized_query = generate_search_query(image=image)
    return format_search_links(build_search_links(normalized_query))
