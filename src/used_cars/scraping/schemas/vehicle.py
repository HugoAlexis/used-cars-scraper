from dataclasses import dataclass


@dataclass(slots=True)
class BrandData:
    name: str


@dataclass(slots=True)
class ModelData:
    name: str


@dataclass(slots=True)
class VersionData:
    name: str
    model_year: int

    engine_displacement_cc: int | None = None
    transmission_type: str | None = None
    body_style: str | None = None


@dataclass(slots=True)
class VersionDetailData:
    engine_type: str | None = None
    fuel_type: str | None = None
    cylinders: int | None = None
    drivetrain: str | None = None
    num_of_gears: int | None = None

    fuel_range: int | None = None
    fuel_range_km: int | None = None
    horsepower: int | None = None
    acceleration_0to100_kph: float | None = None

    rim_inches: int | None = None
    rim_material: str | None = None
    interior_material: str | None = None

    num_of_doors: int | None = None
    num_of_passengers: int | None = None
    num_of_airbags: int | None = None

    has_abs: bool | None = None
    has_start_button: bool | None = None
    has_cruise_control: bool | None = None
    has_distance_sensor: bool | None = None
    has_automatic_emergency_breaking: bool | None = None
    has_bluetooth: bool | None = None
    has_rain_sensor: bool | None = None
    has_gps: bool | None = None
    has_touchscreen: bool | None = None
    has_sunroof: bool | None = None
    has_android_auto: bool | None = None
    has_apple_carplay: bool | None = None

    length_meters: float | None = None
    height_meters: float | None = None
    width_meters: float | None = None
    weight_kg: int | None = None


@dataclass(slots=True)
class VehicleData:
    brand: BrandData
    model: ModelData
    version: VersionData
    details: VersionDetailData