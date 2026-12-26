from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class Lectura:
    """Plazas libres de un aparcamiento en un momento concreto."""

    aparcamiento_id: str
    libres: int
    capturada_en: datetime
