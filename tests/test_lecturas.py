from datetime import datetime, timezone

import pytest

from aparcamientos.lecturas import crear_lecturas
from aparcamientos.modelo import Lectura

HORA = datetime(2026, 12, 27, 18, tzinfo=timezone.utc)


def test_fila_correcta():
    filas = [{"dato": "OCUPACION", "id": "PA", "libres": "86"}]

    lecturas = crear_lecturas(filas, HORA)

    assert lecturas == [Lectura(aparcamiento_id="PA", libres=86, capturada_en=HORA)]


@pytest.mark.parametrize("libres", ["-1", "texto", None])
def test_fila_con_libres_incorrectos(libres):
    filas = [{"dato": "OCUPACION", "id": "PA", "libres": libres}]

    lecturas = crear_lecturas(filas, HORA)

    assert lecturas == []

def test_fila_con_plazas_llenas_se_conserva():
    filas = [{"dato": "OCUPACION", "id": "PA", "libres": "0"}]

    lecturas = crear_lecturas(filas, HORA)

    assert lecturas == [Lectura(aparcamiento_id="PA", libres=0, capturada_en=HORA)]

def test_lista_vacia():
    filas = []

    lecturas = crear_lecturas(filas, HORA)

    assert lecturas == []
    
def test_id_vacio():
    filas = [{"dato": "OCUPACION", "id": "", "libres": "86"}]

    lecturas = crear_lecturas(filas, HORA)

    assert lecturas == []

def test_filas_con_una_fila_incorrecta():
    filas = [
        {"dato": "OCUPACION", "id": "PA", "libres": "86"},
        {"dato": "OCUPACION", "id": "PB", "libres": "-1"},
        {"dato": "OCUPACION", "id": "PC", "libres": "1000"},
        {"dato": "OCUPACION", "id": "PD", "libres": None},
        {"dato": "OCUPACION", "id": "PE", "libres": "texto"},
        {"dato": "OCUPACION", "id": "PF", "libres": "0"},
    ]

    lecturas = crear_lecturas(filas, HORA)

    assert lecturas == [
        Lectura(aparcamiento_id="PA", libres=86, capturada_en=HORA),
        Lectura(aparcamiento_id="PC", libres=1000, capturada_en=HORA),
        Lectura(aparcamiento_id="PF", libres=0, capturada_en=HORA),
    ]