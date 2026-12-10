"""Avito search-link adapter."""

from marketplaces.base import MarketplaceAdapter


class AvitoAdapter(MarketplaceAdapter):
    name = "Avito"
    search_url = "https://www.avito.ru/all"
    query_parameter = "q"

    def marketplace_name(self) -> str:
        return self.name
