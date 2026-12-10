"""Marketplace search-link adapters."""

from marketplaces.avito import AvitoAdapter
from marketplaces.ozon import OzonAdapter
from marketplaces.wildberries import WildberriesAdapter
from marketplaces.yandex_market import YandexMarketAdapter

__all__ = [
    "AvitoAdapter",
    "OzonAdapter",
    "WildberriesAdapter",
    "YandexMarketAdapter",
]
