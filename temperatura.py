from conversao import Conversao

# - Ideia: primeiro converte qualquer unidade(unidade de origem) para graus Celsius, depois para a unidade de destino.

class temperatura(Conversao):
    def __init__(self, categoria, origem, destino, valor):
        super().__init__(categoria, origem, destino, valor)


    def conveter(self):
        c = None

        if self.origem == "c":
          c = self.valor

        elif self.origem == "f":
          c = (self.valor - 32) * 5/9

        elif self.origem == "k":
          c = self.valor - 273.15
#

        if self.destino == "c":
          return c

        elif self.destino == "f":
          return c * 9/5 + 32

        elif self.destino == "k":
          return c + 273.15

