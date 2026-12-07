import os
import psycopg
from dotenv import load_dotenv
from psycopg import sql


load_dotenv()


DB_HOST = os.getenv('DB_HOST', 'localhost')
DB_PORT = int(os.getenv('DB_PORT', '5432'))
DB_NAME = os.getenv('DB_NAME', 'used_cars')
DB_ADMIN_USER = os.getenv('DB_ADMIN_USER', 'postgres')
DB_ADMIN_PASSWORD = os.getenv('DB_ADMIN_PASSWORD', 'postgres')


def create_database():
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
            with connection.cursor() as cursor:
                cursor.execute(
                    "SELECT 1 FROM pg_database WHERE datname = %s",
                    (DB_NAME,),
                )

                exists = cursor.fetchone()

                if exists:
                    print(f'Database \'{DB_NAME}\' already exists.')
                    return

                cursor.execute(
                    sql.SQL("CREATE DATABASE {}".format(
                        sql.Identifier(DB_NAME)
                    ))
                )

                print(f'Database \'{DB_NAME}\' created succesfully.')
    except psycopg.Error as error:
        print(f"Database creation failed: {error}")


if __name__ == "__main__":
    create_database()