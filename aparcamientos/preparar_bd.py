from aparcamientos.base_datos import RepositorioAparcamientos, conectar
from aparcamientos.descarga import Descargador


def main() -> None:
    filas = Descargador().catalogo()
    with conectar() as conexion:
        repositorio = RepositorioAparcamientos(conexion)
        repositorio.crear_tablas()
        repositorio.guardar_aparcamientos(filas)
    print(f"Base de datos preparada con {len(filas)} aparcamientos del catálogo")


if __name__ == "__main__":
    main()
