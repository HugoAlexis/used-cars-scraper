from datetime import datetime
from src.used_cars.models.base import BaseModel


class Model(BaseModel):
    table_name = 'staging.models'
    columns = (
        'model_id', 
        'brand_id',
        'model_name',
        'created_at',
        'updated_at'
    )
    primary_key = 'model_id'
    unique_columns = (
        'model_name',
    )

    def __init__(
        self,
        model_id: int = None,
        brand_id: int = None,
        model_name: str = None,
        created_at: datetime = None,
        updated_at: datetime = None
    ) -> None:
        self.model_id = model_id
        self.brand_id = brand_id 
        self.model_name = model_name
        self.created_at = created_at
        self.updated_at = updated_at