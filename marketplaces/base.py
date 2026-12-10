"""Shared interface for marketplace search-link adapters."""

from abc import ABC, abstractmethod
from urllib.parse import urlencode


class MarketplaceAdapter(ABC):
    name: str
    search_url: str
    query_parameter: str

    def build_search_url(self, query: str) -> str:
        query = query.strip()
        if not query:
            raise ValueError("Search query cannot be empty.")

        return f"{self.search_url}?{urlencode({self.query_parameter: query})}"

    @abstractmethod
    def marketplace_name(self) -> str:
        """Return the marketplace's display name."""
