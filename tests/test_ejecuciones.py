from datetime import datetime, timezone

import pytest

from aparcamientos.lecturas import comprobar_lecturas
from aparcamientos.modelo import Lectura

HORA = datetime(2026, 12, 28, 17, tzinfo=timezone.utc)
LECTURAS = [
    Lectura(aparcamiento_id="PA", libres=86, capturada_en=HORA),
    Lectura(aparcamiento_id="SA", libres=149, capturada_en=HORA),
]


# Tarea 1
def test_sin_lecturas_es_un_error():
    with pytest.raises(RuntimeError):
        comprobar_lecturas([])


def test_con_lecturas_no_hay_error():
    comprobar_lecturas(LECTURAS)


# Tarea 2
def test_guardar_lecturas_devuelve_cuantas_son_nuevas(repositorio):
    assert repositorio.guardar_lecturas(LECTURAS) == 2
    assert repositorio.guardar_lecturas(LECTURAS) == 0


def test_registra_una_ejecucion_correcta(conexion, repositorio):
    repositorio.registrar_ejecucion(HORA, 12, None)

    filas = conexion.execute(
        "SELECT iniciada_en, lecturas_nuevas, error FROM ejecucion"
    ).fetchall()
    assert filas == [(HORA, 12, None)]


def test_registra_una_ejecucion_con_error(conexion, repositorio):
    repositorio.registrar_ejecucion(HORA, 0, "La web no responde")

    filas = conexion.execute(
        "SELECT iniciada_en, lecturas_nuevas, error FROM ejecucion"
    ).fetchall()
    assert filas == [(HORA, 0, "La web no responde")]
