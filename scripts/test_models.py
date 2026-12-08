from src.used_cars.models import (
    Site,
    Brand,
    Model,
    Version,
    VersionDetail,
    ScrapingRun,
    ListingSnapshot
)
from psycopg.types.json import Jsonb


def test_site():
    print("\n--- SITE ---")

    try:
        site = Site.create(
            name="Ejemplo",
            base_url="https://www.example.com"
        )
    except Exception:
        site = Site.from_value("name", "Ejemplo")

    print(site.site_id, site.name)

    site = Site.from_id(site.site_id)
    print("Recuperado:", site.name)

    for item in Site.get_all():
        print(item.site_id, item.name)

    return site


def test_catalog():
    print("\n--- CATALOG ---")

    # Crear marca
    brand = Brand.create(
        brand_name="Mazda",
        country_iso="JPN",
        founded_year=1920,
        website_url="https://www.mazda.com"
    )

    print("Brand:", brand.brand_id, brand.brand_name)

    # Crear modelo
    model = Model.create(
        brand_id=brand.brand_id,
        model_name="Mazda 2"
    )

    print("Model:", model.model_id, model.model_name)

    # Crear versión
    version = Version.create(
        model_id=model.model_id,
        version_name="i Sport",
        model_year=2024,
        engine_displacement_cc=1500,
        transmission_type="Automatic",
        body_style="Sedan"
    )

    print("Version:", version.version_id, version.version_name)

    # Crear detalles de la versión
    details = VersionDetail.create(
        version_id=version.version_id,
        engine_type="Combustion",
        fuel_type="Gasoline",
        cylinders=4,
        drivetrain="FWD",
        num_of_gears=6,
        horsepower=109,
        num_of_doors=4,
        num_of_passengers=5,
        has_abs=True,
        has_bluetooth=True
    )

    print("VersionDetail:", details.version_id)

    return brand, model, version, details


def test_scraping(brand, site):
    print("\n--- SCRAPING ---")

    # Crear ejecución de scraping
    run = ScrapingRun.create(
        site_id=site.site_id,
        status="running"
    )

    print("ScrapingRun:", run.scraping_run_id)

    # Crear snapshot de un anuncio
    snapshot = ListingSnapshot.create(
        scraping_run_id=run.scraping_run_id,
        external_listing_id="MAZDA-001",
        listing_url="https://www.example.com/cars/mazda-001",
        payload={
            "brand": brand.brand_name,
            "model": "Mazda 2",
            "year": 2024,
            "price": 250000,
            "currency": "MXN"
        }
    )

    print("ListingSnapshot:", snapshot.snapshot_id)

    return run, snapshot


def main():
    site = test_site()

    brand, model, version, details = test_catalog()

    run, snapshot = test_scraping(brand, site)

    print("\n--- TEST COMPLETED ---")


if __name__ == "__main__":
    main()