from src.used_cars.models.base import BaseModel
from typing import Self
from datetime import datetime


class Listing(BaseModel):
    table_name = 'staging.listings'
    columns = (
        "listing_id",
        "site_id",
        "external_id",
        "version_id",
        "price",
        "mileage",
        "location",
        "url",
        "created_at",
        "updated_at",
        "last_seen_at"
    )
    primary_key = ('listing_id')
    unique_columns = (
        "site_id",
        "external_id"
    )

    
    