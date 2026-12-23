"""Arma los seis casos de la parte 5. Todo es inventado. Uso: python3 ronda.py NÚMERO"""
import random
import sys

SERVIDOR = "10.17.4.9"


def caso(azar, tipo):
    """Los renglones de un caso. tipo es el paso que falla, o una de las formas de que esté todo bien."""
    red = azar.choice([1, 2, 3])
    origen = f"10.17.{red}.{azar.randrange(11, 60)}"
    hora = f"{azar.randrange(9, 18):02}:{azar.randrange(60):02}:{azar.randrange(5, 50):02}"
    prueba = f"/prueba-del-sensor?ronda={azar.randrange(20, 99)}"
    ruta, sid = azar.choice([(prueba, 1001700), ("/nomina", 1001704), ("/llaves", 1001708)])
    pasa, avisa = True, True
    if tipo == "bien, callado":
        ruta, avisa = azar.choice(["/horarios", "/fotos/4"]), False
    if tipo in ("bien, cortado", "filtro, pasa de más"):
        pasa, avisa, ruta = False, False, azar.choice(["/turnos", "/cierre"])
    paso = pasa if not tipo.startswith("filtro") else not pasa
    pedido = f"{origen}  GET {ruta}"
    responde = "200" if paso else "sin respuesta"
    ve = tipo != "sensor"
    a_mano = avisa and paso and ve and tipo != "regla"
    guarda = a_mano and tipo != "registro"
    sale = guarda and tipo != "aviso"
    perdidos = azar.choice([0, 0, 3, 11])
    espera = ("que conteste" if pasa else "que el filtro lo corte") + (f" y que salga un aviso de {sid}" if avisa else " y ningún aviso")
    ayer = f"2026-12-14T{azar.randrange(18, 23)}:{azar.randrange(10, 60)}"
    return [
        f"se espera    {espera}",
        f"cliente      {hora}  {pedido}  {responde}",
        "filtro       " + ("lo dejó pasar" if paso else "lo descartó"),
        "servidor     " + (f"{hora}  {pedido}  200" if paso else "nada de ese origen a esa hora"),
        "captura      " + (f"{hora}  {origen} -> {SERVIDOR}:80  " + (f"GET {ruta}  200" if paso else "sin respuesta") if ve
                           else "nada de ese origen a esa hora") + f"  (perdidos por el kernel: {perdidos})",
        "a mano       Suricata otra vez sobre esa captura: " + (f"una alerta de {sid}" if a_mano else "ninguna alerta de ese pedido"),
        "eve.json     " + (f"último renglón: {ayer}" if tipo == "registro" else
                           f"último renglón: 2026-12-15T{hora[:5]}, " + (f"con la alerta de {sid}" if guarda else "sin alertas de ese pedido")),
        "avisos.txt   " + (f"tiene el renglón de {sid}" if sale else "nada sobre ese pedido"),
    ]


def ronda(numero):
    """Letra -> (paso, renglones). Sale siempre igual para el mismo número."""
    azar = random.Random(numero)
    cortes = azar.sample(["filtro", "filtro, pasa de más", "sensor", "regla", "registro", "aviso"], azar.choice([4, 5]))
    buenos = azar.sample(["bien, callado", "bien, cortado", "bien, avisado"], 6 - len(cortes))
    tipos = cortes + buenos
    azar.shuffle(tipos)
    return {letra: (tipo.split(",")[0], caso(azar, tipo)) for letra, tipo in zip("abcdef", tipos)}


def texto(numero):
    bloques = [f"== caso {letra}\n" + "\n".join(renglones) for letra, (_, renglones) in ronda(numero).items()]
    return "\n\n".join(bloques) + "\n"


if __name__ == "__main__":
    if len(sys.argv) != 2 or not sys.argv[1].isdigit():
        sys.exit(__doc__)
    print(texto(int(sys.argv[1])), end="")
