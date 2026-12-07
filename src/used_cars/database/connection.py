import os
import psycopg 
from dotenv import load_dotenv

load_dotenv()


def get_connection(autocommit: bool = False) -> psycopg.Connection:
    """Establece y devuelve una conexión síncrona a base de datos PostgreSQL.

    Lee las credenciales y parámetros de red desde las variables de entorno
    cargadas (`DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`).

    Args:
        autocommit: Si es `True`, las sentencias SQL se confirman automáticamente
            sin necesidad de llamar a `conn.commit()`. Por defecto es `False`.

    Returns:
        psycopg.Connection: Objeto de conexión activa listo para ejecutar
        consultas o usarse dentro de un gestor de contexto (`with`).

    Raises:
        psycopg.OperationalError: Si falla la autenticación, la red o los
            parámetros de conexión son inválidos o faltantes.
    """
    return psycopg.connect(
        host=os.getenv('DB_HOST'),
        port=os.getenv('DB_PORT'),
        dbname=os.getenv('DB_NAME'),
        user=os.getenv('DB_USER'),
        password=os.getenv('DB_PASSWORD'),
        autocommit=autocommit
    )