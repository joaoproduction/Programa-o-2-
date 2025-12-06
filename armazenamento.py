from conversao import Conversao

class armazenamento(Conversao):
    def conveter(self):

        unidades = {
            "b": 1/8,            # bit → bytes
            "B": 1,              # byte
            "kB": 1e3,           # kilobyte
            "MB": 1e6,
            "GB": 1e9,
            "TB": 1e12,
            "PB": 1e15
        }

        # Converte tudo para bytes
        bytes_ = self.valor * unidades[self.origem]

        # Converte bytes → destino
        return bytes_ / unidades[self.destino]