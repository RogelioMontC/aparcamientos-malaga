from datetime import datetime, timezone

from aparcamientos.descarga import Descargador
from aparcamientos.lecturas import crear_lecturas, comprobar_lecturas
from aparcamientos.catalogo import Catalogo
from aparcamientos.base_datos import conectar, RepositorioAparcamientos

def registrar(iniciada_en: datetime, lecturas_nuevas: int, error: str | None) -> None:
    """Registra la ejecución del programa en la base de datos."""
    with conectar() as conexion:
        repositorio = RepositorioAparcamientos(conexion)
        repositorio.crear_tablas()
        repositorio.registrar_ejecucion(iniciada_en, lecturas_nuevas, error)
        
def recoger() -> int:
    descargador = Descargador()
    filas = descargador.catalogo()
    
    catalogo = Catalogo(filas)
    # El fichero no trae la hora, así que guardamos la de la descarga, en UTC.
    capturada_en = datetime.now(timezone.utc).replace(minute=0, second=0, microsecond=0)
    lecturas = crear_lecturas(descargador.plazas_libres(), capturada_en)
    comprobar_lecturas(lecturas)
    
    # Guardamos los aparcamientos y las lecturas en la base de datos.
    with conectar() as conexion:
        repositorio = RepositorioAparcamientos(conexion)
        repositorio.crear_tablas()
        repositorio.guardar_aparcamientos(filas)
        lecturas_nuevas = repositorio.guardar_lecturas(lecturas)

    print(f"Plazas libres a las {capturada_en.astimezone():%H:%M del %d/%m/%Y}")
    for lectura in lecturas:
        print(f"{catalogo.nombre(lectura.aparcamiento_id):<25} {lectura.libres:>5}")
    return lecturas_nuevas

def main() -> None:
    iniciada_en = datetime.now(timezone.utc)
    try:
        lecturas_nuevas = recoger()
    except Exception as error:
        registrar(iniciada_en, 0, str(error))
        raise
    registrar(iniciada_en, lecturas_nuevas, None)

if __name__ == "__main__":
    main()
