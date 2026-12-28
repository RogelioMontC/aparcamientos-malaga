import os
from pathlib import Path

import psycopg
from dotenv import load_dotenv
from datetime import datetime

from aparcamientos.modelo import Lectura

FICHERO_ESQUEMA = Path(__file__).parent.parent / "sql" / "esquema.sql"


def conectar() -> psycopg.Connection:
    """Abre la conexión indicada en DATABASE_URL, que puede estar en el fichero .env."""
    load_dotenv()
    return psycopg.connect(os.environ["DATABASE_URL"])


class RepositorioAparcamientos:
    """Guarda aparcamientos y lecturas en PostgreSQL."""

    def __init__(self, conexion: psycopg.Connection):
        self.conexion = conexion

    def crear_tablas(self) -> None:
        self.conexion.execute(FICHERO_ESQUEMA.read_text(encoding="utf-8"))

    def guardar_aparcamientos(self, filas: list[dict[str, str]]) -> None:
        """Inserta las filas del catálogo y actualiza las que ya existen."""
        with self.conexion.cursor() as cursor:
            cursor.executemany(
                """
                INSERT INTO aparcamiento (id, nombre, direccion, latitud, longitud)
                VALUES (%(id)s, %(nombre)s, %(direccion)s, %(latitude)s, %(longitude)s)
                ON CONFLICT (id) DO UPDATE SET
                    nombre = EXCLUDED.nombre,
                    direccion = EXCLUDED.direccion,
                    latitud = EXCLUDED.latitud,
                    longitud = EXCLUDED.longitud
                """,
                filas,
            )
            
    def guardar_lecturas(self, lecturas: list[Lectura]) -> int:
        """Inserta las lecturas sin duplicar las que ya existen."""
        with self.conexion.cursor() as cursor:
            cursor.executemany(
                """
                INSERT INTO aparcamiento (id)
                VALUES (%(aparcamiento)s)
                ON CONFLICT (id) DO NOTHING
                """,
                [{"aparcamiento": lectura.aparcamiento_id} for lectura in lecturas],
            )
            cursor.executemany(
                """
                INSERT INTO lectura (id_aparcamiento, hora_captura, plazas_libres)
                VALUES (%(id_aparcamiento)s, %(hora_captura)s, %(plazas_libres)s)
                ON CONFLICT (id_aparcamiento, hora_captura) DO NOTHING
                """,
                [
                    {
                        "id_aparcamiento": lectura.aparcamiento_id,
                        "hora_captura": lectura.capturada_en,
                        "plazas_libres": lectura.libres,
                    }
                    for lectura in lecturas
                ]
            )
            return cursor.rowcount  # Devuelve el número de filas insertadas
 
    def registrar_ejecucion(self, iniciada_en: datetime, lecturas_nuevas: int, error: str | None) -> None:
        """Registra la ejecución del programa en la tabla ejecucion."""
        with self.conexion.cursor() as cursor:
            cursor.execute(
                """
                INSERT INTO ejecucion (iniciada_en, lecturas_nuevas, error)
                VALUES (%s, %s, %s)
                """,
                (iniciada_en, lecturas_nuevas, error),
            )
