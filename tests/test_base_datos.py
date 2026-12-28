from datetime import datetime, timezone

from aparcamientos.modelo import Lectura

HORA = datetime(2026, 12, 27, 18, tzinfo=timezone.utc)


def test_guarda_una_lectura(conexion, repositorio):
    repositorio.guardar_lecturas([Lectura(aparcamiento_id="PA", libres=86, capturada_en=HORA)])

    filas = conexion.execute(
        "SELECT id_aparcamiento, hora_captura, plazas_libres FROM lectura"
    ).fetchall()
    assert filas == [("PA", HORA, 86)]


def test_guarda_misma_lectura(conexion, repositorio):
    repositorio.guardar_lecturas([Lectura(aparcamiento_id="PA", libres=86, capturada_en=HORA)])
    repositorio.guardar_lecturas([Lectura(aparcamiento_id="PA", libres=86, capturada_en=HORA)])

    filas = conexion.execute(
        "SELECT id_aparcamiento, hora_captura, plazas_libres FROM lectura"
    ).fetchall()
    assert filas == [("PA", HORA, 86)]
    
def test_codigo_no_catalogado(conexion, repositorio):
    repositorio.guardar_lecturas([Lectura(aparcamiento_id="SA", libres=86, capturada_en=HORA)])

    lectura = conexion.execute(
        "SELECT id_aparcamiento, hora_captura, plazas_libres FROM lectura"
    ).fetchall()
    assert lectura == [("SA", HORA, 86)]

    aparcamiento = conexion.execute(
        "SELECT id, nombre FROM aparcamiento"
    ).fetchall()
    assert aparcamiento == [("SA", None)]

def test_catalogo_posterior_pone_nombre(conexion, repositorio):
    repositorio.guardar_lecturas([Lectura(aparcamiento_id="SA", libres=86, capturada_en=HORA)])
    repositorio.guardar_aparcamientos([
        {
            "id": "SA",
            "nombre": "San Andrés",
            "direccion": "Calle San Andrés",
            "latitude": 36.72,
            "longitude": -4.42,
        }
    ])

    aparcamiento = conexion.execute(
        "SELECT id, nombre FROM aparcamiento"
    ).fetchall()
    assert aparcamiento == [("SA", "San Andrés")]

