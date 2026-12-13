from .base import BaseNormalizer
from .schemas import (
    ListingData, 
    VehicleData, 
    BrandData,
    ModelData,
    VersionData, 
    VersionDetailData
)


def as_bool(value: str | bool | None) -> bool | None:
    if value is None:
        return None

    if isinstance(value, bool):
        return value

    value = str(value).strip().lower()

    if value in ('yes', 'si', 'sí', 'true', '1'):
        return True

    if value in ('no', 'false', '0'):
        return False

    return None

def as_int(value: str | None) -> int | None:
    if value is None:
        return None

    value = value.replace(',', '').strip()
    return int(value) if value else None


class KavakNormalizer(BaseNormalizer):
    def __init__(self, card, detail):
        self.card = card
        self.detail = detail

        self.values = None # Mas adelante

    def _extract_values(self):
        ...

    def normalize(self):
        listing = self._normalize_listing()
        return listing

    def _normalize_listing(self):
        mileage_text = (
            self.card.subtitle
            .split('•')[1]
            .strip()
            .removesuffix('km')
        )

        listing = ListingData(
            external_id = self.card.external_id,
            url = self.card.listing_url,
            site = 'Kavak',

            price = as_int(self.card.price),
            title = f'{self.card.title} {self.card.subtitle}',
            year = self.detail.year,
            mileage = as_int(mileage_text),
            location = self.card.location,
            image_urls = [],#self.detail.gallery_image_links,
            vehicle = self._normalize_vehicle(),
        )
        return listing

    def _normalize_vehicle(self):

        brand_data = BrandData(
            name = self.detail.brand
        )

        model_data = ModelData(
            name=self.detail.model,
            brand=brand_data
        )

        version_full_name = self.detail.version_full
        litros = self.detail.detail_items.get('Litros', '')
        displacement = (
            int(1000 * float(litros))
            if litros != '' else None
        )

        version_data = VersionData(
            name = version_full_name.replace(litros, '').strip(),
            model = model_data,
            model_year = self.detail.year,
            engine_displacement_cc = displacement,
            transmission_type = self.detail.filter_items.get('Transmisión'),
            body_style = self.detail.detail_items.get('Tipo de Carrocería')
        )

        detail_items = self.detail.detail_items

        details_data = VersionDetailData(
            engine_type = detail_items.get('Tipo de motor'),
            fuel_type = detail_items.get('Combustible'),
            cylinders = detail_items.get('Cilindros'),
            drivetrain = None,
            num_of_gears = detail_items.get('Número de Velocidades'),

            #fuel_range: int | None = None
            fuel_range_km = detail_items.get('Autonomía combinada (km)'),
            horsepower= detail_items.get('Caballos de Fuerza Estimado'),
            acceleration_0to100_kph = detail_items.get('Aceleración Estimada 0-100 km/h'),

            rim_inches= detail_items.get('Diámetro de Rin'),
            rim_material= detail_items.get('Tipo de Rin'),
            interior_material = detail_items.get('Material Asientos'),

            num_of_doors = detail_items.get('Número de Puertas'),
            num_of_passengers = detail_items.get('Número de Pasajeros'),
            num_of_airbags = detail_items.get('Número total de Airbags'),

            has_abs = as_bool(detail_items.get('Tipo Frenos ABS')),
            has_start_button = as_bool(detail_items.get('Boton de Encendido')),
            has_cruise_control = as_bool(detail_items.get('Control de Crucero')),
            has_distance_sensor = as_bool(detail_items.get('Sensor de distancia')),
            has_automatic_emergency_breaking = as_bool(detail_items.get('Asistencia de frenado')),
            has_bluetooth = as_bool(detail_items.get('Bluetooth')),
            has_rain_sensor = as_bool(detail_items.get('Sensor de lluvia')),
            has_gps = as_bool(detail_items.get('GPS')),
            has_touchscreen = as_bool(detail_items.get('Pantalla Táctil')),
            has_sunroof = as_bool(detail_items.get('Techo Panorámico')),
            has_android_auto = as_bool(detail_items.get('Android Auto')),
            has_apple_carplay = as_bool(detail_items.get('Apple CarPlay')),

            weight_kg = detail_items.get('Peso bruto (kg)')
            )

        vehicle_data = VehicleData(
            version = version_data,
            details = details_data
        )


        return vehicle_data