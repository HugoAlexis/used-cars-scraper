from src.used_cars.models.base import BaseModel
from typing import Self
from datetime import datetime


class Brand(BaseModel):
    table_name = 'staging.brands'
    columns = (
        'brand_id', 
        'brand_name',
        'country_iso',
        'founded_year',
        'website_url',
        'created_at',
        'updated_at'
    )
    primary_key = 'brand_id'
    unique_columns = (
        'brand_name',
    )

    def __init__(
        self,
        brand_id: int = None,
        brand_name: str = None,
        country_iso: str = None,
        founded_year: int = None,
        website_url: str = None,
        created_at: datetime = None,
        updated_at: datetime = None
    ) -> None:
        self.brand_id = brand_id
        self.brand_name = brand_name
        self.country_iso = country_iso
        self.founded_year = founded_year
        self.website_url = website_url
        self.created_at = created_at
        self.updated_at = updated_at