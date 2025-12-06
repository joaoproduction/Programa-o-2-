from conversao import Conversao

class massas(Conversao):
    def __init__(self, categoria, origem, destino, valor):
        super().__init__(categoria, origem, destino, valor)

    def conveter(self):
        unidades = {
          "t": 1_000_000,
          "kg":  1000,
          "g": 1,
          "mg": 0.001
        }

        gramas = self.valor * unidades[self.origem]
        return gramas / unidades[self.destino]