"""Ozon search-link adapter."""

from marketplaces.base import MarketplaceAdapter


class OzonAdapter(MarketplaceAdapter):
    name = "Ozon"
    search_url = "https://www.ozon.ru/search/"
    query_parameter = "text"

    def marketplace_name(self) -> str:
        return self.name
