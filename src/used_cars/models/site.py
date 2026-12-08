from src.used_cars.models.base import BaseModel
from typing import Self


class Site(BaseModel):
    table_name = "staging.sites"
    columns = (
        "site_id",
        "name",
        "base_url",
        "is_active"
    )
    primary_key = "site_id"
    unique_columns = ('name', )

    def __init__(
            self, 
            site_id: int = None,
            name: str = None,
            base_url: str = None,
            is_active: bool = True
    ) -> None:
        self.site_id = site_id
        self.name = name
        self.base_url = base_url
        self.is_active = is_active

    @classmethod
    def from_name(cls, name: str) -> Self:
        ...

    @classmethod
    def get_active(cls) -> list[Self]:
        ...
