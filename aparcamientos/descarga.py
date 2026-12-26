import csv
import io

import requests

URL_BASE = "https://datosabiertos.malaga.eu/recursos/aparcamientos/ocupappublicosmun"


class Descargador:
    """Descarga los ficheros CSV del portal de datos abiertos de Málaga."""

    def __init__(self, url_base: str = URL_BASE, espera_segundos: float = 15):
        self.url_base = url_base
        self.espera_segundos = espera_segundos

    def plazas_libres(self) -> list[dict[str, str]]:
        """Filas con las columnas dato, id y libres."""
        return self._descargar_csv("ocupappublicosmun.csv")

    def catalogo(self) -> list[dict[str, str]]:
        """Filas con las columnas id, nombre, direccion, latitude, longitude y altitud."""
        return self._descargar_csv("catalogo.csv")

    def _descargar_csv(self, fichero: str) -> list[dict[str, str]]:
        respuesta = requests.get(f"{self.url_base}/{fichero}", timeout=self.espera_segundos)
        respuesta.raise_for_status()
        texto = respuesta.content.decode("utf-8-sig")
        return list(csv.DictReader(io.StringIO(texto)))
