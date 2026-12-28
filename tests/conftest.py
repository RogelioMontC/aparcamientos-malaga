import os

import psycopg
import pytest
from dotenv import load_dotenv

from aparcamientos.base_datos import RepositorioAparcamientos


@pytest.fixture
def conexion():
    """Conexión a la base de datos de pruebas. Al terminar cada prueba se deshacen los cambios."""
    load_dotenv()
    conexion = psycopg.connect(os.environ["DATABASE_URL_PRUEBAS"])
    try:
        yield conexion
    finally:
        conexion.rollback()
        conexion.close()


@pytest.fixture
def repositorio(conexion):
    """Repositorio con las tablas creadas y vacías."""
    repositorio = RepositorioAparcamientos(conexion)
    repositorio.crear_tablas()
    return repositorio
