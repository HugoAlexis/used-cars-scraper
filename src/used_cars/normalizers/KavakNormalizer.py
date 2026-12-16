import re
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
            payload = self.detail.payload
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
            name = self._version_name_clean,
            model = model_data,
            model_year = self.detail.year,
            engine_displacement_cc = displacement,
            transmission_type = self.detail.filter_items.get('Transmisión'),
            body_style = self.detail.detail_items.get('Tipo de Carrocería')
        )

        detail_items = self.detail.detail_items

        details_data = VersionDetailData(
            engine_type = detail_items.get('Tipo de motor', None),
            fuel_type = detail_items.get('Combustible', None),
            cylinders = detail_items.get('Cilindros', None),
            num_of_gears = detail_items.get('Número de Velocidades', None),

            fuel_range_km = detail_items.get('Autonomía combinada (km)', None),
            horsepower= detail_items.get('Caballos de Fuerza Estimado', None),
            acceleration_0to100_kph = detail_items.get('Aceleración Estimada 0-100 km/h', None),

            rim_inches= detail_items.get('Diámetro de Rin', None),
            rim_material= detail_items.get('Tipo de Rin', None),
            interior_material = detail_items.get('Material Asientos', None),
            parking_assistance = detail_items.get('Asistencia de estacionamiento', None),

            num_of_doors = detail_items.get('Número de Puertas', None),
            num_of_passengers = detail_items.get('Número de Pasajeros', None),
            num_of_airbags = detail_items.get('Número total de Airbags', None),
            num_of_break_disks = detail_items.get('Cantidad de discos de freno', None),
            radio = detail_items.get('Radio'),

            has_lane_keeping_system = as_bool(detail_items.get('Sistema de mantenimiento de carril', False)),
            has_autonomous_driving_system = as_bool(detail_items.get('Conducción Autónoma', False)),
            has_front_airbags = as_bool(detail_items.get('Bolsas de Aire Delanteras', False)),
            has_knee_airbags = as_bool(detail_items.get('Bolsa de Aire en Rodillas', False)),
            has_turbo_engine = 'turbo' in str(self.detail.version_full),
            has_start_stop = as_bool(detail_items.get('Start/Stop', False)),
            has_heated_front_seats = as_bool(detail_items.get('Asientos delanteros calefaccionados', False)),
            has_4wd = self._has_4wd,
            has_abs = as_bool(detail_items.get('Tipo Frenos ABS', False)),
            has_start_button = as_bool(detail_items.get('Boton de Encendido', False)),
            has_cruise_control = as_bool(detail_items.get('Control de Crucero', False)),
            has_distance_sensor = as_bool(detail_items.get('Sensor de distancia', False)),
            has_automatic_emergency_breaking = as_bool(detail_items.get('Asistencia de frenado', False)),
            has_bluetooth = as_bool(detail_items.get('Bluetooth', False)),
            has_rain_sensor = as_bool(detail_items.get('Sensor de lluvia', False)),
            has_gps = as_bool(detail_items.get('GPS', False)),
            has_touchscreen = as_bool(detail_items.get('Pantalla Táctil', False)),
            has_sunroof = as_bool(detail_items.get('Techo Panorámico', False)),
            has_android_auto = as_bool(detail_items.get('Android Auto', False)),
            has_apple_carplay = as_bool(detail_items.get('Apple CarPlay', False)),

            weight_kg = detail_items.get('Peso bruto (kg)')
            )

        vehicle_data = VehicleData(
            version = version_data,
            details = details_data
        )

        return vehicle_data

    @property
    def _has_4wd(self):
        items = self.detail.version_full.lower().split()
        return (
            'aud' in items or '4wd' in items
        )

    @property
    def _version_name_clean(self):
        displacement_pattern = re.compile(r'\d{1,2}\.\d{1}[tT]?')
        items = self.detail.version_full.lower().split()
        if displacement_pattern.match(items[0]):
            items.pop(0)
            version_1 = ' '.join(items).title()
        for item in items.copy():
            if item in ['auto', 'automatica', 'ta', 'at', 'manual', 'tm', 'mt']:
                items.remove(item)
        if not items:
            return version_1
        return ' '.join(items).title()
                