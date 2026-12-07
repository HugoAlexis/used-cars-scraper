import os
import psycopg
from dotenv import load_dotenv
from psycopg import sql
from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT / 'src'))
from used_cars.utils.logger import get_logger


logger = get_logger(__name__)
load_dotenv()


DB_HOST = os.getenv('DB_HOST', 'localhost')
DB_PORT = int(os.getenv('DB_PORT', '5432'))
DB_NAME = os.getenv('DB_NAME', 'used_cars')
DB_ADMIN_USER = os.getenv('DB_ADMIN_USER', 'postgres')
DB_ADMIN_PASSWORD = os.getenv('DB_ADMIN_PASSWORD', 'postgres')


def create_database():
    logger.info('Starting database creation process.')
    try:
        # Connect to the default PostgreSQL database
        with psycopg.connect(
            host=DB_HOST,
            port=DB_PORT,
            dbname='postgres',
            user=DB_ADMIN_USER,
            autocommit=True,
            password=DB_ADMIN_PASSWORD
        ) as connection:
            logger.info('Connected to PostgreSQL succesfully.')

            with connection.cursor() as cursor:
                cursor.execute(
                    "SELECT 1 FROM pg_database WHERE datname = %s",
                    (DB_NAME,),
                )

                exists = cursor.fetchone()

                if exists:
                    logger.info(
                        'Database \'%s\' already exist. Skipping creation',
                        DB_NAME
                    )
                    return

                cursor.execute(
                    sql.SQL("CREATE DATABASE {}").format(
                        sql.Identifier(DB_NAME)
                    )
                )

                logger.info(
                    'Database \'%s\' created succesfully.',
                    DB_NAME
                )
    except psycopg.OperationalError as error:
        logger.exception(
            f'Database connection or operation failed for \'%s\'.',
            DB_NAME
        )
    except Exception as error:
        logger.exception(
            f'Database creation failed for \'%s\'.',
            DB_NAME
        )
        raise


if __name__ == "__main__":
    create_database()