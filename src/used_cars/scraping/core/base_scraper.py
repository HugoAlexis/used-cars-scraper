from abc import ABC, abstractmethod
from typing import Iterator

from src.used_cars.models.site import Site

from .http_client import HTTPCLient
from scraping.schemas.listing import ListingSummary
from scraping.schemas.vehicle import VehicleData


class BaseScraper(ABC):
    """
    Clase base para los scrapers de los diferentes portales.
    """
    def __init__(
        self,
        site: Site,
        client: HTTPCLient | None = None
    ):
        self._owns_client = client is None

        self.site = site
        self.client = client or HTTPCLient()

    @abstractmethod
    def iter_listings(self) -> Iterator[ListingSummary]:
        """
        Recorre el catálogo y devuelve sus publicaciones
        """
        raise NotImplementedError

    @abstractmethod
    def get_details(
        self,
        listing: ListingSummary
    ) -> VehicleData:
        """
        Obtiene la información completa de una publicación.
        """
        raise NotImplementedError

    def close(self) -> None:
        """
        Cierra los recursos utilizados por el scraper.
        """
        if self._owns_client:
            self.client.close()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        self.close()