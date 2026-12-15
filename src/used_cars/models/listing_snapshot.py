from typing import Any
from datetime import datetime
from .base import BaseModel
from psycopg.types.json import Jsonb


class ListingSnapshot(BaseModel):
    table_name = "raw.listing_snapshots"

    columns = (
        "snapshot_id",
        "scraping_run_id",
        "listing_id",
        "price",
        "mileage",
        "location",
        "url",
        "collected_at",
        "payload"
    )

    primary_key = "snapshot_id"
    json_columns = ('payload',)

    unique_columns = ()

    def __init__(
        self,
        snapshot_id: int = None,
        scraping_run_id: int = None,
        listing_id: str = None,
        price: int = None,
        mileage: int = None,
        location: str = None,
        url: str = None,

        collected_at: datetime = None,
        payload: dict[str, Any] = None
    ) -> None:
        self.snapshot_id = snapshot_id
        self.scraping_run_id = scraping_run_id
        self.listing_id = listing_id
        self.price = price
        self.mileage = mileage
        self.location = location
        self.url = url
        self.collected_at = collected_at
        self.payload = payload