from bs4 import BeautifulSoup, Tag
from functools import cached_property


class KavakListingCard:
    TITLE_SELECTOR = 'h3.card-product_cardProduct__title__RR0CK'
    SUBTITLE_SELECTOR = 'p.card-product_cardProduct__subtitle__hbN2a'
    IMAGE_SELECTOR = 'div.card-product_cardProduct__imageContainer__nn_0a img'
    PRICE_SELECTOR = 'span.amount_uki-amount__large__price__2NvVx'
    LOCATION_SELECTOR = 'span.card-product_cardProduct__footerInfo__HrxVa'
    BADGES_CONTAINER_SELECTOR = 'div.badge_container__ncGWu'
    BADGE_SELECTOR = 'div.badge_content___ZHbD'

    def __init__(self, element: Tag) -> None:
        self.element = element

    @property
    def external_id(self) -> str | None:
        test_id = self.element.get('data-testid')

        if not test_id:
            return None

        return test_id.rsplit('-', 1)[-1]

    @property
    def listing_url(self) -> str | None:
        return self.element.get('href') + '?id=' + self.external_id

    @property
    def title(self) -> str | None:
        element = self.element.select_one(self.TITLE_SELECTOR)

        if element is None:
            return None

        return element.get_text(' ', strip=True)

    @property
    def subtitle(self) -> str | None:
        element = self.element.select_one(self.SUBTITLE_SELECTOR)

        if element is None:
            return None

        return element.get_text(' ', strip=True)

    @property
    def badges(self) -> list[str]:
        container = self.element.select_one(self.BADGES_CONTAINER_SELECTOR)

        if container is None:
            return []

        return [
            badge.get_text(' ', strip=True)
            for badge in container.select(self.BADGE_SELECTOR)
        ]

    @property
    def image_url(self) -> str | None:
        element = self.element.select_one(self.IMAGE_SELECTOR)

        if element is None:
            return None

        return element.get('src')

    @property
    def price(self) -> str | None:
        element = self.element.select_one(self.PRICE_SELECTOR)

        if element is None:
            return None

        return element.get_text(' ', strip=True)

    @property
    def location(self) -> str | None:
        element = self.element.select_one(self.LOCATION_SELECTOR)

        if element is None:
            return None

        return element.get_text(' ', strip=True)


class KavakListingPage:
    CARD_SELECTOR = 'a.card-product_cardProduct__3qZCJ '

    def __init__(self, html: str):
        self.soup = BeautifulSoup(html, 'html.parser')
        self._cards = self._parse_cards()

    def _parse_cards(self) -> list[Tag]:
        card_tags = self.soup.select(self.CARD_SELECTOR)
        if not card_tags:
            return []
        
        return [KavakListingCard(tag) for tag in card_tags]

    @property
    def cards(self) -> list[KavakListingCard]:
        return self._cards


class KavakDetailPage:
    HEADER_TITLE_SELECTOR = 'h1.header_title__4lCGs'
    HEADER_SUBTITLE_SELECTOR = 'span.header_wrapper__subtitle__7PJ9c'
    PRICE_KAVAK_SELECTOR = 'span.amount_uki-amount__large__price__Rzrbd'
    PRICE_SELECTOR = 'span.amount_uki-amount__medium__price__xA9ng'

    GALLERY_IMGS_SELECTOR = (
        "div.gallery_keen-slider__slide__IznQ_ img"
        ":not(div.gallery_keen-slider__slide-thumb___cak_ img)"
    )

    YEAR_SELECTOR = 'H3.filters_seo-header__1gnno span.filters_description__jS9hm'
    BREADCRUMB_SELECTOR = 'ul.breadcrumb_breadcrumb__Q9sYC'
    BREADCRUMB_ITEM_SELECTOR = 'li.breadcrumb_breadcrumb__item__4d5i2'

    DETAILS_ACCORDION_ITEMS_SELECTOR = (
        'ul.accordion_uki-accordion__ENszr li '
        'div.item-list_main__SQV5N'
    )
    DETAILS_ITEM_TITLE_SELECTOR = 'p.item-list_text__Kp6Rw'
    DETAILS_ITEM_VALUE_SELECTOR = 'P.item-list_headline__n4cEr'

    # Lista de filtros
    FILTERS_ACCORDION_ITEMS_SELECTOR = 'ul.buy-box_filters__Z082u li'
    FILTERS_ITEM_TITLE_SELECTOR = 'span.filters_title__lV5lw'
    FILTERS_ITEM_VALUE_SELECTOR = 'SPAN.filters_description__jS9hm'

    # Raiting and comments (not always exist)
    OVERALL_RAITING_SCORE_SELECTOR = 'span.overall-rating-summary_score__rmS6i'

    def __init__(self, html: str) -> None:
        self.soup = BeautifulSoup(html, 'html.parser')

    def _css_select_one(self, selector: str) -> str | None:
        element = self.soup.select_one(selector)
        if element is None:
            return None
        return element.get_text(' ', strip=True)

    def _css_select_multiple_tags(self, selector: str) -> list[Tag]:
        elements = self.soup.select(selector)
        return elements

    @property
    def header_title(self):
        return self._css_select_one(self.HEADER_TITLE_SELECTOR)

    @property
    def header_subtitle(self):
        return self._css_select_one(self.HEADER_SUBTITLE_SELECTOR)

    @property
    def price(self):
        return self._css_select_one(self.PRICE_SELECTOR)


    @property
    def kavak_financing_price(self):
        return self._css_select_one(self.PRICE_KAVAK_SELECTOR)

    @property
    def gallery_image_links(self):
        tags_imgs = self._css_select_multiple_tags(
            self.GALLERY_IMGS_SELECTOR
        )
        return [tag_i.get('src') for tag_i in tags_imgs]

    @property
    def year(self):
        return self._css_select_one(self.YEAR_SELECTOR)

    @cached_property
    def breadcrumb(self) -> list[str]:
        items = self._css_select_multiple_tags(
            self.BREADCRUMB_SELECTOR + ' ' + self.BREADCRUMB_ITEM_SELECTOR
        )
        return [
            item.get_text(' ', strip=True).replace('>', '').strip()
            for item in items
        ]

    @property
    def brand(self) -> str | None:
        return self.breadcrumb[1] if len(self.breadcrumb) > 1 else None

    @property
    def model(self) -> str | None:
        return self.breadcrumb[2] if len(self.breadcrumb) > 2 else None

    @property
    def version_full(self) -> str | None:
        return self.breadcrumb[4] if len(self.breadcrumb) > 4 else None

    @cached_property
    def detail_items(self) -> dict[str, str]:
        items = self._css_select_multiple_tags(
            self.DETAILS_ACCORDION_ITEMS_SELECTOR
        )

        result = {}

        for item in items:
            title_tag = item.select_one(self.DETAILS_ITEM_TITLE_SELECTOR)
            value_tag = item.select_one(self.DETAILS_ITEM_VALUE_SELECTOR)

            if title_tag is None or value_tag is None:
                continue

            title = title_tag.get_text(' ', strip=True)
            value = value_tag.get_text(' ', strip=True)

            result[title] = value

        return result

    @cached_property
    def filter_items(self) -> dict[str, str]:
        items = self._css_select_multiple_tags(
            self.FILTERS_ACCORDION_ITEMS_SELECTOR
        )

        results = {}
        for item in items:
            title_tag = item.select_one(self.FILTERS_ITEM_TITLE_SELECTOR)
            value_tag = item.select_one(self.FILTERS_ITEM_VALUE_SELECTOR)

            if title_tag is None or value_tag is None:
                continue

            title = title_tag.get_text(' ', strip=True)
            value = value_tag.get_text(' ', strip=True)

            results[title] = value
        return results


    @property
    def overall_rating_score(self) -> str | None:
        return self._css_select_one(self.OVERALL_RAITING_SCORE_SELECTOR)

    def check_html_elements():
        """
        Verifica que el html mantenga la misma estructura.
        """
        ...

    @cached_property
    def payload(self):
        data = {}
        data.update(self.detail_items)
        data.update(self.filter_items)
        data.update({
            'header_title': self.header_title,
            'header_subtitle': self.header_subtitle,
            'price': self.price,
            'kavak_financing_price': self.kavak_financing_price,
            'gallery_image_links': self.gallery_image_links,
            'year': self.year,
            'breadcrumb': self.breadcrumb,
            'brand': self.brand,
            'model': self.model,
            'version_full': self.version_full,
            'overall_rating_score': self.overall_rating_score
        })
        return data