import hashlib
import re
import sys
from pathlib import Path
import psycopg
from typing import TypedDict


PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT / 'src'))

from used_cars.database.connection import get_connection
from used_cars.utils.logger import get_logger


MIGRATIONS_DIR = PROJECT_ROOT / 'migrations'
MIGRATION_PATTERN = re.compile(r'^(\d{3})_(.+)\.sql$')
logger = get_logger(__name__)


###############################################################
##                 CUSTOM TYPES FOR ANNOTATIONS              ##
###############################################################
class MigrationInfo(TypedDict):
    """Metadatos de un archivo de migración SQL detectado en disco."""
    version: str
    filename: str
    path: Path


class AppliedMigrationInfo(TypedDict):
    """Registro de una migración ya aplicada en la base de datos."""
    filename: str
    checksum: str


###############################################################
##                    AUXILIARY FUNCTIONS                    ##
###############################################################
def calculate_checksum(sql_content: str) -> str:
    """Calcula el hash SHA-256 hexadecimal del contenido de un script SQL.

    Args:
        sql_content: Código SQL completo de la migración.

    Returns:
        str: Cadena hexadecimal de 64 caracteres con el digest SHA-256
        codificado en UTF-8.
    """
    return hashlib.sha256(
        sql_content.encode('utf-8')
    ).hexdigest()


def get_migration_files() -> list[MigrationInfo]:
    """Busca, valida y ordena los archivos de migración SQL en `MIGRATIONS_DIR`.

    Cada archivo `*.sql` debe cumplir con el patrón `XXX_nombre.sql` (tres dígitos
    de versión seguidos de guion bajo y descripción).

    Returns:
        list[MigrationInfo]: Lista de diccionarios con `version`, `filename` y
        `path`, ordenada ascendentemente por versión.

    Raises:
        ValueError: Si algún archivo `.sql` no coincide con `MIGRATION_PATTERN`.
    """
    migrations = []
    for file_path in MIGRATIONS_DIR.glob('*.sql'):
        match = MIGRATION_PATTERN.match(file_path.name)
        if not match:
            raise ValueError(
                f"Invalid migration filename: {file_path.name}"
            )

        version = match.group(1)

        migrations.append({
            "version": version,
            "filename": file_path.name,
            "path": file_path
        })

    return sorted(migrations, key=lambda item: item["version"])


def ensure_migrations_table(conn: psycopg.Connection) -> None:
    """Crea la tabla `public.schema_migrations` si aún no existe.

    Args:
        conn: Conexión activa a PostgreSQL.

    Raises:
        psycopg.Error: Si ocurre un error al ejecutar la sentencia DDL.
    """
    with conn.transaction():
        conn.execute("""
            CREATE TABLE IF NOT EXISTS public.schema_migrations (
                version VARCHAR(20) PRIMARY KEY,
                filename VARCHAR(255) NOT NULL,
                checksum VARCHAR(64) NOT NULL,
                applied_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
            );
        """)


def get_applied_migrations(
    conn: psycopg.Connection,
) -> dict[str, AppliedMigrationInfo]:
    """Recupera las migraciones registradas como aplicadas en la base de datos.

    Args:
        conn: Conexión activa a PostgreSQL.

    Returns:
        dict[str, AppliedMigrationInfo]: Diccionario indexado por versión
        (`version`) con `filename` y `checksum` de cada migración aplicada.

    Raises:
        psycopg.Error: Si falla la consulta a `public.schema_migrations`.
    """
    rows = conn.execute("""
        SELECT
            version,
            filename,
            checksum
        FROM public.schema_migrations
        ORDER BY version;
    """).fetchall()

    return {
        row[0]: {
            'filename': row[1],
            'checksum': row[2]
        }
        for row in rows
    }


def apply_migrations(conn: psycopg.Connection) -> None:
    """Aplica las migraciones pendientes y verifica la integridad de las previas.

    Compara el checksum actual de cada archivo con el registrado en
    `public.schema_migrations`. Omite las migraciones ya aplicadas sin cambios,
    ejecuta las nuevas dentro de una transacción y registra su checksum.

    Args:
        conn: Conexión activa a PostgreSQL.

    Raises:
        ValueError: Si algún archivo de migración tiene un nombre inválido.
        RuntimeError: Si una migración ya aplicada fue modificada después de
            ejecutarse.
        psycopg.Error: Si ocurre un error SQL durante la ejecución de un
            script o al insertar el registro de migración.
    """
    migration_files = get_migration_files()
    applied_migrations = get_applied_migrations(conn)

    logger.info(
        "Found %d migration files.",
        len(migration_files)
    )

    for migration in migration_files:
        version = migration['version']
        filename = migration['filename']
        file_path = migration['path']

        sql_content = file_path.read_text(encoding='utf-8')
        checksum = calculate_checksum(sql_content)

        # Comprobar si ya fue aplicada la migración
        if version in applied_migrations:
            previous_checksum = applied_migrations[version]['checksum']
            if checksum != previous_checksum:
                raise RuntimeError(
                    f"Migration {filename} has been modified"
                     "after being applied." 
                )
            logger.info('Skipping migrations: %s', filename)
            continue

        # Ejecutar migración y registrar su aplicación 
        logger.info('Applying migrations: %s', filename)
        with conn.transaction():
            conn.execute(sql_content, prepare=False)
            conn.execute("""
                INSERT INTO public.schema_migrations 
                    (version, filename, checksum)
                VALUES
                    (%s, %s, %s);
                """, 
                (version, filename, checksum)
            )
            logger.info('Migration applied succesfully: %s', filename)


###############################################################
##                     MAIN FUNCTIONALITY                    ##
###############################################################
def main() -> None:
    """Ejecuta el flujo completo de migraciones de base de datos.

    Abre una conexión con autocommit habilitado, asegura la existencia de la
    tabla de control y aplica las migraciones pendientes.

    Raises:
        Exception: Propaga cualquier error ocurrido durante la conexión o
            ejecución de migraciones tras registrarlo en consola.
    """

    logger.info('Starting database migrations.')

    try:
        with get_connection(autocommit=True) as conn:
            ensure_migrations_table(conn)
            apply_migrations(conn)

        logger.info('Database migrations completed successfully.')

    except psycopg.OperationalError:
        logger.exception('Database connection or operation failed.')
        raise

    except Exception:
        logger.exception('Database migration process failed.')
        raise


if __name__ == '__main__':
    main()