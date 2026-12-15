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
        "num_of_gears",
        "fuel_range_km",
        "horsepower",
        "acceleration_0to100_kph",
        "rim_inches",
        "rim_material",
        "interior_material",
        "breaking_assistance",
        "num_of_doors",
        "num_of_passengers",
        "num_of_airbags",
        "num_of_break_disks",
        "radio",
        "has_lane_keeping_system",
        "has_autonomous_driving_system",
        "has_front_airbags",
        "has_knee_airbags",
        "has_turbo_engine",
        "has_start_stop",
        "has_heated_front_seats",
        "has_4wd",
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

    unique_columns = (
        "version_id",
    )

    def __init__(
        self,
        version_id: int = None,
        engine_type: str = None,
        fuel_type: str = None,
        cylinders: int = None,
        num_of_gears: int = None,
        fuel_range_km: int = None,
        horsepower: int = None,
        acceleration_0to100_kph: Decimal = None,
        rim_inches: int = None,
        rim_material: str = None,
        interior_material: str = None,
        breaking_assistance: str = None,
        num_of_doors: int = None,
        num_of_passengers: int = None,
        num_of_airbags: int = None,
        num_of_break_disks: int = None,
        radio: str = None,
        has_lane_keeping_system: bool = None,
        has_autonomous_driving_system: bool = None,
        has_front_airbags: bool = None,
        has_knee_airbags: bool = None,
        has_turbo_engine: bool = None,
        has_start_stop: bool = None,
        has_heated_front_seats: bool = None,
        has_4wd: bool = None,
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
        self.num_of_gears = num_of_gears
        self.fuel_range_km = fuel_range_km
        self.horsepower = horsepower
        self.acceleration_0to100_kph = acceleration_0to100_kph
        self.rim_inches = rim_inches
        self.rim_material = rim_material
        self.interior_material = interior_material
        self.breaking_assistance = breaking_assistance
        self.num_of_doors = num_of_doors
        self.num_of_passengers = num_of_passengers
        self.num_of_airbags = num_of_airbags
        self.num_of_break_disks = num_of_break_disks
        self.radio = radio
        self.has_lane_keeping_system = has_lane_keeping_system
        self.has_autonomous_driving_system = has_autonomous_driving_system
        self.has_front_airbags = has_front_airbags
        self.has_knee_airbags = has_knee_airbags
        self.has_turbo_engine = has_turbo_engine
        self.has_start_stop = has_start_stop
        self.has_heated_front_seats = has_heated_front_seats
        self.has_4wd = has_4wd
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