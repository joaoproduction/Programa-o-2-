from conversao import Conversao

class distancia(Conversao):
    def __init__(self, categoria, origem, destino, valor):
        super().__init__(categoria, origem, destino, valor)

    def conveter(self):
        unidades = {
          "km": 1000,
          "m":  1,
          "cm": 0.01,
          "mm": 0.001,
          "um": 1e-6,   # micrômetro = 0.000001 m
          "nm": 1e-9    # nanômetro = 0.000000001 m
        }

        metros = self.valor * unidades[self.origem]     # converte origem → metros
        return metros / unidades[self.destino]