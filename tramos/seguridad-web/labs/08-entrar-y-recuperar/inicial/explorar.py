"""Muestra qué ve quien prueba una cuenta que existe, ana, y una que no, nadie."""
from apoyo import CLAVES, NUEVA, Taller, aviso


def mostrar(quien, visto):
    print(f"   {quien:<6} código {visto.codigo}, {visto.hashes} hash, «{aviso(visto)}»")


taller = Taller()
print("1. Entrar con una clave equivocada")
for nombre in ("ana", "nadie"):
    mostrar(nombre, taller.entrar(nombre, "no es esta"))
taller.cerrar()

taller = Taller()
print("2. Ocho claves equivocadas seguidas, y al final la buena")
for nombre in ("ana", "nadie"):
    codigos = [taller.entrar(nombre, "no es esta").codigo for _ in range(8)]
    codigos.append(taller.entrar(nombre, CLAVES.get(nombre, "")).codigo)
    print(f"   {nombre:<6}", *codigos)
taller.cerrar()

taller = Taller()
print("3. Pedir el enlace")
for nombre in ("ana", "nadie"):
    mostrar(nombre, taller.pedir_enlace(nombre))
for mensaje in taller.mensajes():
    print("   mensaje para", mensaje["para"] + ":", mensaje["texto"])

print("4. Usar el enlace de ana, con el nombre de bruno en el campo oculto")
print("   código", taller.restablecer(taller.enlace(), "bruno", NUEVA).codigo)
for nombre in ("ana", "bruno"):
    print(f"   ¿{nombre} entra con la clave nueva?", "sí" if taller.entrar(nombre, NUEVA).codigo == 303 else "no")
taller.cerrar()
