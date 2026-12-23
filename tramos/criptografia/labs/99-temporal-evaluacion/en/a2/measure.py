import os
import time

from vouchers import compute

salt = os.urandom(16)
start = time.perf_counter()
count = 0
while time.perf_counter() - start < 2:
    compute(str(count), salt)
    count = count + 1
print(round(count / (time.perf_counter() - start), 1), "per second")
