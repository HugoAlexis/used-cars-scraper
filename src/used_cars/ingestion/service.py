from typing import Self
from ..normalizers.schemas import ListingData
from ..models import *
from datetime import datetime
from dataclasses import dataclass

@dataclass
class IngestionResult:
    listing_id: int
    snapshot_id: int

def clean_string(value):
    return (
    ' '
    .join(value.split())
    .title()
    )

class IngestionService:
    def __init__(
        self: Self,
        site: str,
    ) -> None:
        self.site = Site.from_value('name', site)
        self.scraping_run = None

        self.stats = {
            'processed': 0,
            'created': 0, 
            'existing': 0,
            'failed': 0
        }

    def start_run(self):
        self.scraping_run = ScrapingRun.create(
            site_id = self.site.site_id,
            started_at = datetime.now(),
            status='running',

        )

    def ingest(
        self: Self,
        listing_data: ListingData,
    ) -> ListingSnapshot:
        if self.scraping_run is None:
            raise RuntimeError(
                "Call start_run() before ingesting listings."
            )

        # 1. Resolve vehicle entities
        brand = self._resolve_brand(listing_data)
        model = self._resolve_model(listing_data, brand)
        version = self._resolve_version(listing_data, model)
        version_details = self._resolve_version_detail(listing_data, version)

        # 2. Create or retrieve listing
        if Listing.exists(site_id=self.site.site_id, external_id=listing_data.external_id):
            # Si ya existe, devuelve la instancia con (site_id, external_id) unico
            listing = Listing.create(
                site_id=self.site.site_id,
                external_id=listing_data.external_id
            )
        else:
            listing = Listing.create(
                site_id=self.site.site_id,
                external_id=listing_data.external_id,
                version_id=version.version_id,
                price=listing_data.price,
                mileage=listing_data.mileage,
                location=listing_data.location,
                url=listing_data.url
            )

        # 3. Create snapshot
        snapshot = ListingSnapshot.create(
            scraping_run_id=self.scraping_run.scraping_run_id,
            listing_id=listing.listing_id,
            price=listing_data.price,
            mileage=listing_data.mileage,
            url=listing_data.url,
            location=listing_data.location,
            payload=listing_data.payload
        )

        # Update Listing values
        #listing.update(
        #    price=snapshot.price,
        #    mileage=snapshot.mileage,
        #    location=snapshot.location
        #)

        # 4. Update statistics
        self.stats['processed'] += 1

        return IngestionResult(
            listing_id=listing.listing_id,
            snapshot_id=snapshot.snapshot_id
        )

    def _resolve_brand(self, listing_data: ListingData) -> Brand:
        brand_name=clean_string(listing_data.vehicle.version.model.brand.name)

        existing_brand_id = Brand.get_id_if_exists(brand_name=brand_name)
        print(existing_brand_id)
        if existing_brand_id is not None:
            print('RETURNING EXISTING BRAND', brand_name)
            return Brand.from_id(existing_brand_id)

        print('CREATING NEW BRAND', brand_name)
        brand = Brand.create(
            brand_name=brand_name
        )
        return brand

    def _resolve_model(self, listing_data: ListingData, brand: Brand) -> Model:
        model_name = clean_string(listing_data.vehicle.version.model.name)

        existing_model_id = Model.get_id_if_exists(
            model_name=model_name,
            brand_id=brand.brand_id
        )
        if existing_model_id is not None:
            return Model.from_id(existing_model_id)
        
        model = Model.create(
            model_name=clean_string(model_name),
            brand_id=brand.brand_id
        )
        return model

    def _resolve_version(self, listing_data: ListingData, model: Model) -> Version:
        version_name = listing_data.vehicle.version.name
        model_year = listing_data.vehicle.version.model_year
        transmission_type = listing_data.vehicle.version.transmission_type
        engine_displacement_cc = listing_data.vehicle.version.engine_displacement_cc
        body_style = listing_data.vehicle.version.body_style

        existing_version_id = Version.get_id_if_exists(
            model_id = model.model_id,
            version_name = clean_string(version_name),
            model_year=model_year,
            engine_displacement_cc=engine_displacement_cc,
            transmission_type=clean_string(transmission_type),
            body_style=clean_string(body_style)
        )
        if existing_version_id is not None:
            return Version.from_id(existing_version_id)

        version = Version.create(
            model_id = model.model_id,
            version_name = clean_string(version_name),
            model_year=model_year,
            engine_displacement_cc=engine_displacement_cc,
            transmission_type=clean_string(transmission_type),
            body_style=clean_string(body_style)
        )
        return version

    def _resolve_version_detail(
        self: Self,
        listing_data: ListingData,
        version: Version
    ) -> VersionDetail:
        if VersionDetail.exists(version_id=version.version_id):
            return VersionDetail.from_id(version.version_id)
        
        details = listing_data.vehicle.details
        version_detail = VersionDetail.create(
            version_id=version.version_id,
            engine_type=details.engine_type,
            fuel_type=details.fuel_type,
            cylinders=details.cylinders,
            num_of_gears=details.num_of_gears,
            fuel_range_km=details.fuel_range_km,
            horsepower=details.horsepower,
            acceleration_0to100_kph=details.acceleration_0to100_kph,
            rim_inches=details.rim_inches,
            rim_material=details.rim_material,
            interior_material=details.interior_material,
            parking_assistance=details.parking_assistance,
            num_of_doors=details.num_of_doors,
            num_of_passengers=details.num_of_passengers,
            num_of_airbags=details.num_of_airbags,
            num_of_break_disks=details.num_of_break_disks,
            radio=details.radio,
            has_lane_keeping_system=details.has_lane_keeping_system,
            has_autonomous_driving_system=details.has_autonomous_driving_system,
            has_front_airbags=details.has_front_airbags,
            has_knee_airbags=details.has_knee_airbags,
            has_turbo_engine=details.has_turbo_engine,
            has_start_stop=details.has_start_stop,
            has_heated_front_seats=details.has_heated_front_seats,
            has_4wd=details.has_4wd,
            has_abs=details.has_abs,
            has_start_button=details.has_start_button,
            has_cruise_control=details.has_cruise_control,
            has_distance_sensor=details.has_distance_sensor,
            has_automatic_emergency_breaking=details.has_automatic_emergency_breaking,
            has_bluetooth=details.has_bluetooth,
            has_rain_sensor=details.has_rain_sensor,
            has_gps=details.has_gps,
            has_touchscreen=details.has_touchscreen,
            has_sunroof=details.has_sunroof,
            has_android_auto=details.has_android_auto,
            has_apple_carplay=details.has_apple_carplay,
            length_meters=details.length_meters,
            height_meters=details.height_meters,
            width_meters=details.width_meters,
            weight_kg=details.weight_kg
        )
        return version_detail

    def finish_run(self):
        ...

    def fail_run(self, error: Exception):
        ...