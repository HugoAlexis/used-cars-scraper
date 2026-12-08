from datetime import datetime
from .base import BaseModel


class ScrapingRun(BaseModel):
    table_name = "raw.scraping_runs"

    columns = (
        "scraping_run_id",
        "site_id",
        "started_at",
        "finished_at",
        "status",
        "listings_found",
        "listings_saved",
        "error_type",
        "error_message",
        "created_at"
    )

    primary_key = "scraping_run_id"

    unique_columns = ()

    def __init__(
        self,
        scraping_run_id: int = None,
        site_id: int = None,
        started_at: datetime = None,
        finished_at: datetime = None,
        status: str = "running",
        listings_found: int = 0,
        listings_saved: int = 0,
        error_type: str = None,
        error_message: str = None,
        created_at: datetime = None
    ) -> None:
        self.scraping_run_id = scraping_run_id
        self.site_id = site_id
        self.started_at = started_at
        self.finished_at = finished_at
        self.status = status
        self.listings_found = listings_found
        self.listings_saved = listings_saved
        self.error_type = error_type
        self.error_message = error_message
        self.created_at = created_at