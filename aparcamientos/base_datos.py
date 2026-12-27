import os
from pathlib import Path

import psycopg
from dotenv import load_dotenv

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

    def guardar_lecturas(self, lecturas: list[Lectura]) -> None:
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
        
