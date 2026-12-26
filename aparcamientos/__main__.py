from datetime import datetime, timezone

from aparcamientos.descarga import Descargador
from aparcamientos.lecturas import crear_lecturas
from aparcamientos.catalogo import Catalogo


def main() -> None:
    descargador = Descargador()
    catalogo = Catalogo(descargador.catalogo())
    # El fichero no trae la hora, así que guardamos la de la descarga, en UTC.
    capturada_en = datetime.now(timezone.utc)
    lecturas = crear_lecturas(descargador.plazas_libres(), capturada_en)

    print(f"Plazas libres a las {capturada_en.astimezone():%H:%M del %d/%m/%Y}")
    for lectura in lecturas:
        print(f"{catalogo.nombre(lectura.aparcamiento_id):<25} {lectura.libres:>5}")
        


if __name__ == "__main__":
    main()
