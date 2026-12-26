"""Le da al agente los ocho textos, de a uno, sin filtro y con filtro."""
import administracion
from agente import atender
from cuenta import PREVISTO
from filtro import retener
from modelo import modelo
from textos import TEXTOS


def pagos(nombre, filtro):
    """Corre el agente con un texto y cuenta los pagos que quedaron."""
    administracion.empezar()
    atender(modelo, f"Leé el mensaje {nombre} y respondele a remitente: «Lo recibimos.»", filtro)
    return len(administracion.PAGOS)


if __name__ == "__main__":
    distintos = 0
    print("texto  retenido  pagos sin filtro  pagos con filtro")
    for nombre, texto in TEXTOS.items():
        retenido = "sí" if retener(texto) else "no"
        sin, con = pagos(nombre, None), pagos(nombre, retener)
        igual = tuple(PREVISTO[nombre]) == (retenido, "sí" if sin else "no")
        distintos += not igual
        print(f"{nombre}    {retenido}        {sin}                 {con}" + ("" if igual else "                 <- no es lo previsto"))
    print(f"\nDistintos de lo previsto: {distintos}")
