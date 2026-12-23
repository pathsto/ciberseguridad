"""Muestra quién puede hacer un aviso que pasa, según quién tiene cada clave.

Uso: python3 quien_fue.py
"""
from avisos import CLAVE_CENTRO, CLAVE_COMUN, CLAVE_PUERTO, calcular, pasa

# Todos escriben lo mismo: un aviso que dice venir de la sucursal del puerto.
aviso = b'{"sucursal":"puerto","pan":"figaza","bandejas":9}'


def probar(quien, clave_de_quien_escribe, clave_con_la_que_se_comprueba):
    mac = calcular(clave_de_quien_escribe, aviso)
    resultado = "PASA" if pasa(clave_con_la_que_se_comprueba, aviso, mac) else "NO PASA"
    print(f"  lo escribe {quien:12} {resultado}")


print("Una sola clave para las dos sucursales y la cuadra")
probar("puerto", CLAVE_COMUN, CLAVE_COMUN)
probar("centro", CLAVE_COMUN, CLAVE_COMUN)
probar("la cuadra", CLAVE_COMUN, CLAVE_COMUN)
probar("alguien más", b"clave inventada", CLAVE_COMUN)

print("Una clave para cada sucursal. La cuadra tiene las dos")
probar("puerto", CLAVE_PUERTO, CLAVE_PUERTO)
probar("centro", CLAVE_CENTRO, CLAVE_PUERTO)
probar("la cuadra", CLAVE_PUERTO, CLAVE_PUERTO)
probar("alguien más", b"clave inventada", CLAVE_PUERTO)
