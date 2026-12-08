from dataclasses import dataclass


@dataclass(slots=True)
class ListingSummary:
    """
    Representa la información básica de una publicación.
    """
    external_id: str
    url: str

    price: int | None = None
    title: str | None = None
    year: int | None = None
    mileage: int | None = None
    version: str | None = None
    transmission: str | None = None
    location: str | None = None
    image_url: str | None = None