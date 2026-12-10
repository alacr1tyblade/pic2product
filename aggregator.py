"""Build a unified set of marketplace search links."""

from dataclasses import dataclass

from marketplaces import (
    AvitoAdapter,
    OzonAdapter,
    WildberriesAdapter,
    YandexMarketAdapter,
)


@dataclass(frozen=True)
class SearchLink:
    marketplace: str
    url: str


def build_search_links(query: str) -> list[SearchLink]:
    adapters = (
        WildberriesAdapter(),
        OzonAdapter(),
        AvitoAdapter(),
        YandexMarketAdapter(),
    )
    return [
        SearchLink(
            marketplace=adapter.marketplace_name(),
            url=adapter.build_search_url(query),
        )
        for adapter in adapters
    ]
