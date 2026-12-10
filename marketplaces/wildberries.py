"""Wildberries search-link adapter."""

from marketplaces.base import MarketplaceAdapter


class WildberriesAdapter(MarketplaceAdapter):
    name = "Wildberries"
    search_url = "https://www.wildberries.ru/catalog/0/search.aspx"
    query_parameter = "search"

    def marketplace_name(self) -> str:
        return self.name
