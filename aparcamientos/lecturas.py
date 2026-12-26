from datetime import datetime

from aparcamientos.modelo import Lectura


def crear_lecturas(filas: list[dict[str, str]], capturada_en: datetime) -> list[Lectura]:
    """Convierte las filas del CSV en objetos Lectura."""
    # TAREA 2: ahora mismo una fila incorrecta detiene el programa.
    # Decide qué hacer si "libres" no es un número, es negativo o falta el "id".
    lectura = []
    for fila in filas:
        try:
            # Comprobación si es negativo, se descarta
            if(int(fila["libres"]) < 0): 
                print(f"{fila["libres"]} es negativo, se descarta {fila["id"]}")
                continue
            # Comprobación si falta id, se descarta
            if(fila["id"]==""):
                print(f"Falta id, se descarta {fila}")
                continue
            lectura.append(
                Lectura(
                    aparcamiento_id=fila["id"],
                    libres=int(fila["libres"]),
                    capturada_en=capturada_en,
                )
            )
        except (ValueError, TypeError) as error:
            # Excepción si el numero de las plazas libres, no es un número
            print(f"El aparcamiento {fila["id"]} no tiene una plaza libre válida")
            print(error)
    
    return lectura
