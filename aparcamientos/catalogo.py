
class Catalogo:
    
    def __init__(self, filas: list[dict[str,str]]):
        self.nombres = {}
        for fila in filas:
            self.nombres[fila["id"]] = fila["nombre"]

    def nombre(self, codigo: str) -> str:
        return self.nombres.get(codigo, codigo)