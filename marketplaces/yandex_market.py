"""Yandex Market search-link adapter."""

from marketplaces.base import MarketplaceAdapter


class YandexMarketAdapter(MarketplaceAdapter):
    name = "Yandex Market"
    search_url = "https://market.yandex.ru/search"
    query_parameter = "text"

    def marketplace_name(self) -> str:
        return self.name
