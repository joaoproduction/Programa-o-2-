class Conversao:
    def __init__(self, categoria, origem, destino, valor):
        self.categoria = categoria
        self.origem = origem
        self.destino = destino
        self.valor = valor
    
    def falar(self):
        print(self.categoria)