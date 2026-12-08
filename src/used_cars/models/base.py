from collections.abc import Sequence
from typing import Any, Self
import psycopg
from psycopg import sql
from psycopg.rows import dict_row
from collections.abc import Sequence
from psycopg.types.json import Jsonb


from src.used_cars.database.connection import get_connection
from src.used_cars.utils.logger import get_logger


logger = get_logger(__name__)


class BaseModel:
    """Clase base para modelos mapeados a tablas de PostgreSQL.

    Proporciona operaciones CRUD básicas (`from_id`, `get_all`, `create` y
    `from_value`) construyendo consultas SQL de forma segura mediante
    `psycopg.sql` y materializando filas como instancias del modelo.

    Attributes:
        table_name: Nombre de la tabla en la base de datos (puede incluir
            esquema, por ejemplo `'public.cars'`).
        columns: Secuencia con los nombres de columnas mapeadas del modelo.
        primary_key: Nombre de la columna clave primaria de la tabla.
        unique_columns: Secuencia con los nombres de columnas que tienen
            restricción de unicidad.
    """
    table_name: str | None = None
    columns: Sequence[str] = ()
    primary_key: str | None = None
    unique_columns: Sequence[str] = ()
    json_columns: Sequence[str] = ()

    def __init__(self, **kwargs: Any) -> None:
        """Inicializa una instancia del modelo asignando sus atributos.

        Args:
            **kwargs: Pares columna-valor correspondientes al registro.
        """
        for key, value in kwargs.items():
            setattr(self, key, value)


    @classmethod
    def from_id(cls, record_id: Any) -> Self | None:
        """Busca y devuelve una instancia a partir de su clave primaria.

        Args:
            record_id: Valor de la clave primaria a consultar.

        Returns:
            Self | None: Instancia de la clase si se encuentra el registro, o
            `None` si no existe.

        Raises:
            psycopg.Error: Si ocurre un error en la conexión o en la
                ejecución de la consulta SQL.
        """
        query = sql.SQL("""
            SELECT
                {columns}
            FROM {table}
            WHERE {primary_key} = %s;
        """).format(
            columns=sql.SQL(", ").join(
                map(sql.Identifier, cls.columns)
            ),
            table=sql.Identifier(*cls.table_name.split(".")),
            primary_key=sql.Identifier(cls.primary_key)
        )

        try:
            with get_connection() as conn:
                conn.row_factory = dict_row

                record = conn.execute(
                    query,
                    (record_id,)
                ).fetchone()

            if record is None:
                logger.warning(
                    "%s with ID '%s' was not found.",
                    cls.__name__,
                    record_id
                )
                return None    
            return cls(**record)
        
        except psycopg.Error:
            logger.exception(
                "Failed to retrieve %s with ID '%s'.",
                cls.__name__,
                record_id
            )
            raise

    @classmethod
    def get_all(cls) -> list[Self]:
        """Recupera todos los registros de la tabla como instancias del modelo.

        Returns:
            list[Self]: Lista de instancias construidas a partir de las filas
            obtenidas (vacía si no hay registros o si ocurre un error SQL
            capturado sin relanzar).
        """
        query = sql.SQL("""
            SELECT
                {columns}
            FROM {table};
        """).format(
            columns=sql.SQL(', ').join(
                map(sql.Identifier, cls.columns)
            ),
            table=sql.Identifier(*cls.table_name.split('.'))
        )

        try:
            with get_connection() as conn:
                conn.row_factory = dict_row
                records = conn.execute(query).fetchall()

            return [
                cls(**record)
                for record in records
            ]

        except psycopg.Error:
            logger.exception(
                "Failed to retrieve all records from %s.",
                cls.table_name
            )

    @classmethod
    def create(cls, **kwargs: Any) -> Self:
        """Inserta un nuevo registro en la tabla y devuelve su instancia.

        Valida que todas las claves pertenezcan a `cls.columns` y que se envíe
        al menos un campo. Si ocurre una violación de unicidad
        (`UniqueViolation`), intenta recuperar y devolver el registro existente
        mediante `from_value`.

        Args:
            **kwargs: Pares `columna=valor` para insertar en la tabla.

        Returns:
            Self: Instancia creada a partir del registro retornado por
            `RETURNING` (o el registro ya existente si hubo conflicto único).

        Raises:
            ValueError: Si no se proporciona ningún campo o si alguna columna
                no pertenece a `cls.columns`.
            psycopg.errors.UniqueViolation: Si ocurre conflicto de unicidad y
                no se puede recuperar un registro existente con `from_value`.
            psycopg.Error: Si ocurre cualquier otro error en PostgreSQL.
        """
        invalid_columns = set(kwargs) - set(cls.columns)

        if invalid_columns:
            raise ValueError(
                f"Invalid columns for {cls.__name__} "
                f"{invalid_columns}"
            )

        if not kwargs:
            raise ValueError("At lest one field must be provided.")

        # Preparar los valores para la inserción
        values = kwargs.copy()
        for column in cls.json_columns:
            if column in values and values[column] is not None:
                if not isinstance(values[column], Jsonb):
                    values[column] = Jsonb(values[column])


        # Query SQL para operación
        query = sql.SQL("""
            INSERT INTO {table}
                ({columns})
            VALUES
                ({placeholders})
            RETURNING {returning_columns};
        """).format(
            table = sql.Identifier(*cls.table_name.split(".")),
            columns=sql.SQL(", ").join(
                map(sql.Identifier, kwargs.keys())
            ),
            placeholders=sql.SQL(', ').join(
                sql.Placeholder() for _ in kwargs
            ),
            returning_columns=sql.SQL(", ").join(
                map(sql.Identifier, cls.columns)
            )
        )

        try:
            with get_connection() as conn:
                conn.row_factory = dict_row

                record = conn.execute(
                    query,
                    tuple(values.values())
                ).fetchone()

            logger.info(
                "%s created succesfully.",
                cls.__name__
            )
            return cls(**record)
        except psycopg.errors.UniqueViolation:
            logger.warning(
                "%s already exists. Attempting to retrieve existing record.",
                cls.__name__
            )

            for column in cls.unique_columns:
                if column in kwargs:
                    existing_record = cls.from_value(
                        column,
                        kwargs[column]
                    )

                    if existing_record is not None:
                        return existing_record

            raise

        except psycopg.Error:
            logger.exception(
                "Failed to create %s.",
                cls.__name__
            )
            raise

    @classmethod
    def from_value(cls, column: str, value: Any) -> Self | None:
        """Busca y devuelve una instancia filtrando por una columna única.

        Args:
            column: Nombre de la columna; debe estar incluida en
                `cls.unique_columns`.
            value: Valor buscado en la columna indicada.

        Returns:
            Self | None: Instancia encontrada o `None` si no existe ningún
            registro con ese valor.

        Raises:
            ValueError: Si `column` no está declarada en `cls.unique_columns`.
            psycopg.Error: Si ocurre un error en la conexión o ejecución SQL.
        """
        if column not in cls.unique_columns:
            raise ValueError(
                f"'{column}' is not a unique column of {cls.__name__}"
            )

        query = sql.SQL("""
            SELECT
                {columns}
            FROM {table}
            WHERE {column} = %s;
        """).format(
            columns=sql.SQL(', ').join(
                map(sql.Identifier, cls.columns)
            ),
            table=sql.Identifier(*cls.table_name.split(".")),
            column=sql.Identifier(column)
        )
        try:
            with get_connection() as conn:
                conn.row_factory = dict_row

                record = conn.execute(
                    query,
                    (value,)
                ).fetchone()

            if record is None:
                logger.warning(
                    "%s with %s '%s' was not found.",
                    cls.__name__,
                    column, 
                    value
                )
                return None
            return cls(**record)
        except psycopg.Error:
            logger.exception(
                "Failed to retrieve %s using %s.",
                cls.__name__,
                column
            )
            raise

    def update(self, **kwargs: Any) -> Self:
        ...

    def delete(self) -> None:
        ...

    @classmethod
    def delete_by_id(cls, record_id: Any) -> bool:
        ...

    @classmethod
    def exists(cls, **kwargs: Any) -> bool:
        ...

    @classmethod
    def filter(cls, **kwargs: Any) -> list[Self]:
        ...

    @classmethod
    def count(cls, **kwargs: Any) -> int:
        ...

    @classmethod
    def get_or_create(
        cls,
        defaults: dict[str, Any] | None = None,
        **kwargs: Any
    ) -> tuple[Self, bool]:
        ...
    