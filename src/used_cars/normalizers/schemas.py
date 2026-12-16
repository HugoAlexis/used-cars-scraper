from pydantic import BaseModel, Field


class BrandData(BaseModel):
    name: str


class ModelData(BaseModel):
    name: str
    brand: BrandData


class VersionData(BaseModel):
    name: str
    model: ModelData
    model_year: int | None = None

    engine_displacement_cc: int | None = None
    transmission_type: str | None = None
    body_style: str | None = None


# Falta actualizar
class VersionDetailData(BaseModel):
    engine_type: str | None = None
    fuel_type: str | None = None
    cylinders: int | None = None
    num_of_gears: int | None = None
    fuel_range_km: int | None = None
    horsepower: int | None = None
    acceleration_0to100_kph: float | None = None
    rim_inches: int | None = None
    rim_material: str | None = None
    interior_material: str | None = None
    parking_assistance: str | None = None,

    num_of_doors: int | None = None
    num_of_passengers: int | None = None
    num_of_airbags: int | None = None
    num_of_break_disks: int | None = None

    radio: str | None = None,

    has_lane_keeping_system: bool | None = None
    has_autonomous_driving_system: bool = None
    has_front_airbags: bool | None = None
    has_knee_airbags: bool | None = None
    has_turbo_engine: bool | None = None
    has_start_stop: bool | None = None
    has_heated_front_seats: bool | None = None
    has_4wd: bool = None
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


class VehicleData(BaseModel):
    version: VersionData
    details: VersionDetailData | None


class ListingData(BaseModel):
    external_id: str
    url: str
    site: str

    price: int | None = None
    title: str | None = None
    year: int | None = None
    mileage: int | None = None
    location: str | None = None
    image_urls: list[str] = Field(default_factory=list)

    vehicle: VehicleData | None = None
    payload: dict = {}