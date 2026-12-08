from datetime import datetime
from decimal import Decimal

from .base import BaseModel


class VersionDetail(BaseModel):
    table_name = "staging.version_details"

    columns = (
        "version_id",
        "engine_type",
        "fuel_type",
        "cylinders",
        "drivetrain",
        "num_of_gears",
        "fuel_range",
        "fuel_range_km",
        "horsepower",
        "acceleration_0to100_kph",
        "rim_inches",
        "rim_material",
        "interior_material",
        "num_of_doors",
        "num_of_passengers",
        "num_of_airbags",
        "has_abs",
        "has_start_button",
        "has_cruise_control",
        "has_distance_sensor",
        "has_automatic_emergency_breaking",
        "has_bluetooth",
        "has_rain_sensor",
        "has_gps",
        "has_touchscreen",
        "has_sunroof",
        "has_android_auto",
        "has_apple_carplay",
        "length_meters",
        "height_meters",
        "width_meters",
        "weight_kg",
        "created_at",
        "updated_at"
    )

    primary_key = "version_id"

    unique_columns = ()

    def __init__(
        self,
        version_id: int = None,
        engine_type: str = None,
        fuel_type: str = None,
        cylinders: int = None,
        drivetrain: str = None,
        num_of_gears: int = None,
        fuel_range: int = None,
        fuel_range_km: int = None,
        horsepower: int = None,
        acceleration_0to100_kph: Decimal = None,
        rim_inches: int = None,
        rim_material: str = None,
        interior_material: str = None,
        num_of_doors: int = None,
        num_of_passengers: int = None,
        num_of_airbags: int = None,
        has_abs: bool = None,
        has_start_button: bool = None,
        has_cruise_control: bool = None,
        has_distance_sensor: bool = None,
        has_automatic_emergency_breaking: bool = None,
        has_bluetooth: bool = None,
        has_rain_sensor: bool = None,
        has_gps: bool = None,
        has_touchscreen: bool = None,
        has_sunroof: bool = None,
        has_android_auto: bool = None,
        has_apple_carplay: bool = None,
        length_meters: Decimal = None,
        height_meters: Decimal = None,
        width_meters: Decimal = None,
        weight_kg: int = None,
        created_at: datetime = None,
        updated_at: datetime = None
    ) -> None:
        self.version_id = version_id
        self.engine_type = engine_type
        self.fuel_type = fuel_type
        self.cylinders = cylinders
        self.drivetrain = drivetrain
        self.num_of_gears = num_of_gears
        self.fuel_range = fuel_range
        self.fuel_range_km = fuel_range_km
        self.horsepower = horsepower
        self.acceleration_0to100_kph = acceleration_0to100_kph
        self.rim_inches = rim_inches
        self.rim_material = rim_material
        self.interior_material = interior_material
        self.num_of_doors = num_of_doors
        self.num_of_passengers = num_of_passengers
        self.num_of_airbags = num_of_airbags
        self.has_abs = has_abs
        self.has_start_button = has_start_button
        self.has_cruise_control = has_cruise_control
        self.has_distance_sensor = has_distance_sensor
        self.has_automatic_emergency_breaking = has_automatic_emergency_breaking
        self.has_bluetooth = has_bluetooth
        self.has_rain_sensor = has_rain_sensor
        self.has_gps = has_gps
        self.has_touchscreen = has_touchscreen
        self.has_sunroof = has_sunroof
        self.has_android_auto = has_android_auto
        self.has_apple_carplay = has_apple_carplay
        self.length_meters = length_meters
        self.height_meters = height_meters
        self.width_meters = width_meters
        self.weight_kg = weight_kg
        self.created_at = created_at
        self.updated_at = updated_at