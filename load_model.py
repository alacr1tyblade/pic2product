"""Load the local SmolVLM model and processor."""

import torch
from transformers import AutoModelForImageTextToText, AutoProcessor
from transformers.utils.logging import disable_progress_bar

disable_progress_bar()

MODEL_ID = "HuggingFaceTB/SmolVLM-500M-Instruct"


def load_model():
    processor = AutoProcessor.from_pretrained(MODEL_ID)
    model = AutoModelForImageTextToText.from_pretrained(MODEL_ID)
    model.to("cuda" if torch.cuda.is_available() else "cpu")
    model.eval()
    return processor, model
