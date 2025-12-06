from conversao import Conversao

class tempo(Conversao):
    def __init__(self, categoria, origem, destino, valor):
        super().__init__(categoria, origem, destino, valor)

    def conveter(self):
        unidades = {
          "h": 3600,
          "min":  60,
          "s": 1,
          "ms": 0.001
        }

        segundos = self.valor * unidades[self.origem]
        return segundos / unidades[self.destino]