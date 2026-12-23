import base64

parte = "Bajamar 06:40. Sale la lancha 2."
codificado = base64.b64encode(parte.encode())
print("codificado:", codificado.decode())

recuperado = base64.b64decode(codificado)
print("recuperado:", recuperado.decode())
