import os
import time

from vales import calcular

salt = os.urandom(16)
inicio = time.perf_counter()
cuantos = 0
while time.perf_counter() - inicio < 2:
    calcular(str(cuantos), salt)
    cuantos = cuantos + 1
print(round(cuantos / (time.perf_counter() - inicio), 1), "por segundo")
