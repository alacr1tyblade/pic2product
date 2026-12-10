"""Format marketplace search links for console output."""

from aggregator import SearchLink


def format_search_links(links: list[SearchLink]) -> str:
    if not links:
        raise ValueError("No marketplace search links were provided.")

    return "\n".join(f"{link.marketplace}: {link.url}" for link in links)
