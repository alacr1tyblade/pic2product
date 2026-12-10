"""Prompt construction for turning user input into marketplace search terms."""


def build_prompt(query: str | None = None, *, has_image: bool = False) -> str:
    if query is not None:
        query = query.strip()

    if not query and not has_image:
        raise ValueError("Provide text, an image, or both to build a search query.")

    parts = [
        "Identify the product from the user's text and/or image.",
        "Return exactly one concise search phrase in Russian for Russian marketplaces.",
        "Keep any stated brand, model, size, and useful product attributes.",
        "Do not invent details that are not stated or clearly visible.",
        "Do not add explanations, labels, or quotation marks.",
    ]

    if query:
        parts.append(f"User's text: {query}")
    if has_image:
        parts.append("Use the attached image as additional product context.")

    return "\n".join(parts)
