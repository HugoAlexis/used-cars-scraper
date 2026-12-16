from .parser import KavakListingPage, KavakDetailPage
from src.used_cars.scraping.core.http_client import HTTPClient

class KavakScraper:
    BASE_URL = 'https://www.kavak.com/mx/seminuevos'
    def __init__(self, client: HTTPClient):
        self.client = client

    def get_listing_page(self, page: int) -> KavakListingPage:
        url = f'{self.BASE_URL}?page={page}'
        response = self.client.get(url)

        return KavakListingPage(response.text)

    def iter_listing_cards(
            self, 
            start_page: int=0, 
            max_pages: int=500
        ):
        page = start_page
        seen_ids = set()

        while True:
            # Accede a página i
            listing_page = self.get_listing_page(page)
            cards = listing_page.cards
            if not cards:
                break

            new_cards = 0

            # Itera sobre cada anuncio
            for card in cards:
                if card.external_id in seen_ids:
                    continue

                if card.external_id:
                    seen_ids.add(card.external_id)
                    new_cards += 1
                    yield card

            # Salir del iterador
            if new_cards == 0 or page >= max_pages:
                break
            page += 1

    def get_listing_details(self, url: str) -> KavakDetailPage:
        response = self.client.get(url)

        return KavakDetailPage(response.text)

    def iter_listing_details(self, cards):
        for card in cards:
            if not card.listing_url:
                continue
            detail_page = self.get_listing_detail(card.listing_url)
            yield card, detail_page

    def scrape(self, start_page=0, max_pages=10):
        for card in self.iter_listing_cards(start_page=start_page, max_pages=max_pages):
            if not card.listing_url:
                continue

            detailed_page = self.get_listing_details(card.listing_url)
            yield card, detailed_page