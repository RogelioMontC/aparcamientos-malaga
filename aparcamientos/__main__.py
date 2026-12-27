from datetime import datetime, timezone

from aparcamientos.descarga import Descargador
from aparcamientos.lecturas import crear_lecturas
from aparcamientos.catalogo import Catalogo
from aparcamientos.base_datos import conectar, RepositorioAparcamientos


def main() -> None:
    descargador = Descargador()
    filas = descargador.catalogo()
    
    catalogo = Catalogo(filas)
    # El fichero no trae la hora, así que guardamos la de la descarga, en UTC.
    capturada_en = datetime.now(timezone.utc).replace(minute=0, second=0, microsecond=0)
    lecturas = crear_lecturas(descargador.plazas_libres(), capturada_en)
    
    # Guardamos los aparcamientos y las lecturas en la base de datos.
    with conectar() as conexion:
        repositorio = RepositorioAparcamientos(conexion)
        repositorio.crear_tablas()
        repositorio.guardar_aparcamientos(filas)
        repositorio.guardar_lecturas(lecturas)

    print(f"Plazas libres a las {capturada_en.astimezone():%H:%M del %d/%m/%Y}")
    for lectura in lecturas:
        print(f"{catalogo.nombre(lectura.aparcamiento_id):<25} {lectura.libres:>5}")
        


if __name__ == "__main__":
    main()
