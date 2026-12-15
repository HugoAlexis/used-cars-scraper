-- ============================================================
-- Migration: 001_initial_schema
-- Description: Initial database structure
-- ============================================================


-- ============================================================
-- 1. SCHEMAS
-- ============================================================

CREATE SCHEMA raw;
CREATE SCHEMA staging;
CREATE SCHEMA analytics;


-- ============================================================
-- 2. SITES
-- ============================================================

CREATE TABLE staging.sites (
    site_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE,
    base_url TEXT NOT NULL,
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP NOT NULL DEFAULT NOW()
);


-- ============================================================
-- 3. BRANDS
-- ============================================================

CREATE TABLE staging.brands (
    brand_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    brand_name VARCHAR(100) NOT NULL UNIQUE,
    country_iso CHAR(3),
    founded_year SMALLINT,
    website_url TEXT,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),

    CONSTRAINT founded_year_valid 
        CHECK(
            founded_year IS NULL
            OR founded_year BETWEEN 1800 AND 2100
        )
);

-- ============================================================
-- 4. MODELS
-- ============================================================

CREATE TABLE staging.models (
    model_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    brand_id BIGINT NOT NULL,
    model_name VARCHAR(100) NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),

    CONSTRAINT fk_models_brand
        FOREIGN KEY (brand_id)
        REFERENCES staging.brands (brand_id)
        ON DELETE RESTRICT,

    CONSTRAINT unique_brand_model 
        UNIQUE (brand_id, model_name)
);

-- ============================================================
-- 5. VERSIONS
-- ============================================================

CREATE TABLE staging.versions (
    version_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    model_id BIGINT NOT NULL,
    version_name VARCHAR(100) NOT NULL,
    model_year SMALLINT NOT NULL,
    engine_displacement_cc INTEGER,
    transmission_type VARCHAR(30),
    body_style VARCHAR(50),
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP NOT NULL DEFAULT NOW(),

    CONSTRAINT fk_version_model
        FOREIGN KEY (model_id)
        REFERENCES staging.models (model_id)
        ON DELETE RESTRICT,
    
    CONSTRAINT model_year_valid
        CHECK (model_year BETWEEN 1885 AND 2100),

    CONSTRAINT engine_displacement_valid
        CHECK (
            engine_displacement_CC IS NULL
            OR engine_displacement_cc > 0
        ),

    CONSTRAINT unique_versions
    UNIQUE NULLS NOT DISTINCT (
        model_id,
        version_name,
        model_year,
        body_style,
        engine_displacement_cc,
        transmission_type
    )
);


-- ============================================================
-- 6. VERSION DETAILS
-- ===========================================================

CREATE TABLE staging.version_details (
    version_id BIGINT PRIMARY KEY,
    engine_type VARCHAR(50),
    fuel_type VARCHAR(50),
    cylinders SMALLINT,
    num_of_gears SMALLINT,
    fuel_range_km INTEGER,
    horsepower SMALLINT,
    acceleration_0to100_kph NUMERIC(4,1),
    rim_inches SMALLINT,
    rim_material VARCHAR(35),
    interior_material VARCHAR(35),
    breaking_assistance VARCHAR(75),
    num_of_doors SMALLINT,
    num_of_passengers SMALLINT,
    num_of_airbags SMALLINT,
    num_of_break_disks INTEGER,
    radio VARCHAR(35),
    has_lane_keeping_system BOOLEAN,
    has_autonomous_driving_system BOOLEAN,
    has_front_airbags BOOLEAN,
    has_knee_airbags BOOLEAN,
    has_turbo_engine BOOLEAN,
    has_start_stop BOOLEAN,
    has_heated_front_seats BOOLEAN,
    has_4wd BOOLEAN,
    has_abs BOOLEAN,
    has_start_button BOOLEAN,
    has_cruise_control BOOLEAN,
    has_distance_sensor BOOLEAN,
    has_automatic_emergency_breaking BOOLEAN,
    has_bluetooth BOOLEAN,
    has_rain_sensor BOOLEAN,
    has_gps BOOLEAN,
    has_touchscreen BOOLEAN,
    has_sunroof BOOLEAN, 
    has_android_auto BOOLEAN,
    has_apple_carplay BOOLEAN,
    length_meters NUMERIC(5, 2),
    height_meters NUMERIC(5, 2),
    width_meters NUMERIC(5, 2),
    weight_kg INTEGER,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP NOT NULL DEFAULT NOW(),

    CONSTRAINT fk_version_details_version
        FOREIGN KEY (version_id)
        REFERENCES staging.versions (version_id)
        ON DELETE CASCADE,

    CONSTRAINT cylinders_valid
        CHECK (cylinders IS NULL OR cylinders > 0),

    CONSTRAINT horsepower_valid
        CHECK (horsepower IS NULL OR horsepower > 0),

    CONSTRAINT doors_valid 
        CHECK (num_of_doors IS NULL OR num_of_doors > 0),

    CONSTRAINT passengers_valid
        CHECK (num_of_passengers IS NULL OR num_of_passengers > 0),

    CONSTRAINT airbags_valid 
        CHECK (num_of_airbags IS NULL OR num_of_airbags > 0)
);


-- ============================================================
-- 7. SCRAPING RUNS
-- ============================================================

CREATE TABLE raw.scraping_runs (
    scraping_run_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    site_id BIGINT NOT NULL,
    started_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    finished_at TIMESTAMPTZ,
    status VARCHAR(20) NOT NULL DEFAULT 'running',
    listings_found INTEGER NOT NULL DEFAULT 0,
    listings_saved INTEGER NOT NULL DEFAULT 0,
    error_type VARCHAR(100),
    error_message TEXT,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),

    CONSTRAINT fk_scraping_runs_site
        FOREIGN KEY (site_id)
        REFERENCES staging.sites (site_id)
        ON DELETE RESTRICT,

    CONSTRAINT scraping_status_valid
        CHECK (
            status IN (
                'running',
                'succeeded',
                'partial',
                'failed'
            )
        ),

    CONSTRAINT scraping_dates_valid
        CHECK (
            finished_at IS NULL
            OR finished_at >= started_at
        ),

    CONSTRAINT listings_found_valid
        CHECK (listings_found >= 0),

    CONSTRAINT listings_saved_valid
        CHECK (listings_saved >= 0)

);

-- ============================================================
-- 8. LISTINGS
-- ============================================================
CREATE TABLE staging.listings (
    listing_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,

    site_id BIGINT NOT NULL,
    external_id VARCHAR(200) NOT NULL,
    version_id BIGINT,

    -- Estado actual del anuncio
    price INTEGER,
    mileage INTEGER,
    location TEXT,
    url TEXT,

    -- Fechas de control
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP NOT NULL DEFAULT NOW(),

    -- Última observación
    last_seen_at TIMESTAMPTZ,

    CONSTRAINT fk_listings_sites
        FOREIGN KEY (site_id)
        REFERENCES staging.sites (site_id)
        ON DELETE RESTRICT,

    CONSTRAINT fk_listings_versions
        FOREIGN KEY (version_id)
        REFERENCES staging.versions (version_id)
        ON DELETE RESTRICT,

    CONSTRAINT uq_listings_site_external
        UNIQUE (site_id, external_id)
);


-- ============================================================
-- 9. LISTING SNAPSHOTS
-- ============================================================

CREATE TABLE raw.listing_snapshots (
    snapshot_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,

    scraping_run_id BIGINT NOT NULL,
    listing_id BIGINT NOT NULL,

    price INTEGER,
    mileage INTEGER,
    location TEXT,
    url TEXT,

    payload JSONB NOT NULL,

    collected_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),

    CONSTRAINT fk_snapshots_listings
        FOREIGN KEY (listing_id)
        REFERENCES staging.listings (listing_id)
        ON DELETE RESTRICT,

    CONSTRAINT fk_snapshots_scraping_run
        FOREIGN KEY (scraping_run_id)
        REFERENCES raw.scraping_runs (scraping_run_id)
        ON DELETE RESTRICT,

    CONSTRAINT uq_listing_snapshot_per_run
        UNIQUE (scraping_run_id, listing_id),

    CONSTRAINT payload_is_object
        CHECK (jsonb_typeof(payload) = 'object')
);


-- ============================================================
-- 9. INDEXES
-- ============================================================

CREATE INDEX idx_models_brand
    ON staging.models (brand_id);

CREATE INDEX idx_versions_model
    ON staging.versions (model_id);

CREATE INDEX idx_scraping_runs_site_started
    ON raw.scraping_runs (site_id, started_at DESC);

CREATE INDEX idx_scraping_runs_status
    ON raw.scraping_runs (status);

CREATE INDEX idx_snapshots_collected_at
    ON raw.listing_snapshots (collected_at DESC);