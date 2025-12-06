from distancia import distancia
from massas import massas
from tempo import tempo
from temperatura import temperatura
from armazenamento import armazenamento

print(distancia(1, "m", "um", 1000).conveter())
print(massas(1, "g", "mg", 1).conveter())
print(tempo(1, "h", "ms", 1).conveter())
print(temperatura(1, "c", "f", 2).conveter())
print(armazenamento(1, "MB", "PB", 1000).conveter())