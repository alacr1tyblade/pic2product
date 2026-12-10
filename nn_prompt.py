"""Generate a concise marketplace query with SmolVLM."""

import torch
from PIL import Image

from aggregator import build_search_links
from formatter import format_search_links
from load_model import load_model
from query_builder import build_prompt

processor, model = load_model()


def generate_search_query(
    query: str | None = None,
    *,
    image: Image.Image | None = None,
) -> str:
    prompt = build_prompt(query, has_image=image is not None)
    content = []
    images = None

    if image is not None:
        content.append({"type": "image"})
        images = [image]
    content.append({"type": "text", "text": prompt})

    messages = [{"role": "user", "content": content}]
    formatted_prompt = processor.apply_chat_template(
        messages,
        tokenize=False,
        add_generation_prompt=True,
    )
    if images is None:
        model_inputs = processor(text=formatted_prompt, return_tensors="pt")
    else:
        model_inputs = processor(
            text=formatted_prompt,
            images=images,
            return_tensors="pt",
        )

    model_inputs = model_inputs.to(model.device)
    with torch.inference_mode():
        generated_ids = model.generate(
            **model_inputs,
            max_new_tokens=64,
            do_sample=False,
        )

    input_length = model_inputs.input_ids.shape[1]
    output_ids = generated_ids[:, input_length:]
    result = processor.batch_decode(
        output_ids,
        skip_special_tokens=True,
    )[0].strip()

    if not result:
        raise RuntimeError("The model returned an empty search query.")

    return result


def search(query: str) -> str:
    normalized_query = generate_search_query(query)
    return format_search_links(build_search_links(normalized_query))
