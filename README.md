# Used Cars Scraper

A Python-based web scraping project designed to collect, normalize, and store information about used vehicles from multiple online marketplaces.

---

## Overview

**Used Cars Scraper** is a data collection project focused on extracting information about used vehicles from different automotive marketplaces.

The project follows a modular architecture in which each website has its own scraper implementation, while sharing common components for HTTP requests, data processing, and database operations.

The collected information is normalized and stored in a PostgreSQL database, allowing data from different sources to be managed through a consistent structure.

The architecture is designed to make it easy to incorporate new websites without having to modify the existing scraping infrastructure.

## Objectives

The main objectives of this project are:

- **Multi-source data collection:** Extract vehicle listings from different online marketplaces.
- **Modular architecture:** Keep each website's scraping logic independent and reusable.
- **Data normalization:** Transform heterogeneous information into a consistent data structure.
- **Persistent storage:** Store the collected information in a relational PostgreSQL database.
- **Extensibility:** Make it easy to integrate additional websites and improve existing scrapers.

## Technologies

The project is built using the following technologies:

| Technology | Purpose                          |
| ---------- | -------------------------------- |
|            | Main programming language        |
|            | Relational database              |
|            | HTML parsing and data extraction |
|            | HTTP communication               |

Additional Python libraries are used for database connectivity, retry management, and other supporting operations.

## Architecture

The scraping system follows a modular, site-oriented architecture.

Each website has its own scraper and iterator, responsible for navigating its listings and extracting vehicle information. Shared components handle HTTP communication and other common operations.

### Scraping pipeline

The following diagram illustrates the general scraping workflow:

```mermaid
flowchart TD
    A["Scraper A Iterator"] --> B["HTTPClient (Site A)"]
    C["Scraper B Iterator"] --> D["HTTPClient (Site B)"]
    E["..."] --> F["..."]
    G["Scraper N Iterator"] --> H["HTTPClient (Site N)"]

    B --> I["Listing Parser"]
    D --> I
    F --> I
    H --> I

    I --> J["Detail Parser"]
    J --> K["Data Normalization"]
    K --> L["PostgreSQL Database"]
```

Each scraper is responsible for adapting the source website's structure to the project's common data model.

This separation allows new scrapers to be implemented independently while reusing the underlying infrastructure.

## Project Structure

The project is organized into modules according to their responsibilities.

```text
used-cars-scraper/
│
├── database/
│   ├── migrations/
│   ├── models/
│   └── ...
│
├── scrapers/
│   ├── base/
│   │   ├── http_client.py
│   │   └── ...
│   │
│   ├── kavak/
│   │   ├── scraper.py
│   │   ├── ...
│   │   └── parsers/
│   │
│   └── ...
│
├── scripts/
│   ├── create_database.py
│   └── migrate.py
│
├── config/
│
├── main.py
├── requirements.txt
├── .env.example
└── README.md
```

> The directory tree is illustrative and may change as the project evolves.

### Main components

- **Scrapers:** Website-specific implementations responsible for collecting vehicle listings.
- **HTTP Client:** Centralized HTTP communication, including request configuration, timeouts, delays, and retries.
- **Parsers:** Extract structured information from listing pages and individual vehicle details.
- **Database Models:** Provide an abstraction for interacting with PostgreSQL tables and performing CRUD operations.
- **Migrations:** Manage database schema creation and updates.
- **Scripts:** Provide utilities for database initialization and maintenance.

## Database

PostgreSQL is used to store the collected information in a relational structure.

The database is designed to separate vehicle brands, models, versions, and their associated technical details, avoiding unnecessary duplication and facilitating data normalization.

### Entity Relationship Diagram

The following diagram illustrates the main vehicle catalog relationships:

```mermaid
erDiagram
    BRANDS ||--o{ MODELS : has
    MODELS ||--o{ VERSIONS : has
    VERSIONS ||--o{ VERSION_DETAILS : has

    BRANDS {
        int id PK
        string name
    }

    MODELS {
        int id PK
        int brand_id FK
        string name
    }

    VERSIONS {
        int id PK
        int model_id FK
        string name
        string body_type
    }

    VERSION_DETAILS {
        int id PK
        int version_id FK
        string detail
        string value
    }
```

The catalog hierarchy allows different listings to reference the same normalized vehicle information.

Additional tables are used to manage scraping sources and collected data.

## Installation

### Requirements

Before getting started, make sure you have installed:

- Python 3.10 or later.
- PostgreSQL.
- Git.

### 1. Clone the repository

```bash
git clone <repository-url>
cd used-cars-scraper
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**Windows:**

```bash
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root using `.env.example` as a reference.

Configure the PostgreSQL connection parameters according to your local environment.

## Usage

The project provides scripts to initialize the database, apply migrations, and execute the scraping process.

### 1. Create the database

Run the database initialization script:

```bash
python scripts/create_database.py
```

This script creates the PostgreSQL database if it does not already exist.

### 2. Run migrations

Apply the database migrations:

```bash
python scripts/migrate.py
```

This initializes or updates the database schema.

### 3. Execute the scraper

Run the main entry point:

```bash
python main.py
```

The application initializes the scraping process, collects vehicle information from the configured sources, and stores the resulting data in PostgreSQL.

## Future Improvements

The project is being developed incrementally. Potential improvements include:

- [ ] Integrate additional automotive marketplaces.
- [ ] Improve data normalization and vehicle version matching.
- [ ] Implement more robust error handling and logging.
- [ ] Add automated tests for parsers and database models.
- [ ] Implement scheduled scraping executions.
- [ ] Add historical tracking of vehicle prices and availability.
- [ ] Store raw HTML responses for debugging and parser improvements.
- [ ] Implement monitoring and scraping statistics.

---

## License

This project is intended for educational and development purposes.

