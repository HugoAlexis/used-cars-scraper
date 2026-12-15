from datetime import datetime
from .base import BaseModel


class Version(BaseModel):
    table_name = 'staging.versions'
    columns = (
        'version_id',
        'model_id',
        'version_name',
        'model_year',
        'engine_displacement_cc',
        'transmission_type',
        'body_style',
        'created_at',
        'updated_at'
    )
    primary_key = 'version_id'
    unique_columns = (
        'model_id',
        'version_name',
        'model_year',
        'body_style',
        'engine_displacement_cc',
        'transmission_type'
    )

    def __init__(
        self,
        version_id: int = None,
        model_id: int = None,
        version_name: str = None,
        model_year: int = None,
        engine_displacement_cc: int = None,
        transmission_type: str = None,
        body_style: str = None,
        created_at: datetime = None,
        updated_at: datetime = None
    ) -> None:
        self.version_id = version_id
        self.model_id = model_id
        self.version_name = version_name
        self.model_year = model_year
        self.engine_displacement_cc = engine_displacement_cc
        self.transmission_type = transmission_type
        self.body_style = body_style
        self.created_at = created_at
        self.updated_at = updated_at