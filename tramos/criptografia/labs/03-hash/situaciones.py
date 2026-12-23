"""Arma la carpeta del taller y seis situaciones, y comprueba tus respuestas.

  python3 situaciones.py preparar NUMERO CARPETA
  python3 situaciones.py verificar CARPETA

El mismo número da siempre las mismas situaciones. No usa la red.
"""
import hashlib
import os
import re
import sys

PLANTILLAS = {
    "borde.csv": "pieza,color,ancho_mm,alto_mm\n1,verde,30,12\n2,verde,30,12\n3,ambar,24,12\n",
    "escalera.csv": "pieza,color,ancho_mm,alto_mm\n1,azul,55,20\n2,blanco,55,20\n3,azul,40,20\n",
    "roseton.csv": "pieza,color,ancho_mm,alto_mm\n1,rojo,41,18\n2,azul,37,18\n3,ambar,22,22\n",
}

# Cada situación dice qué pasa, en orden:
#   anotar     alguien del taller calcula la lista con los archivos como están en ese momento
#   cambiar    una plantilla queda distinta, por una persona o por una falla
#   rehacer    quien la cambió también escribe la lista que se va a usar
#   tocar      alguien cambia un renglón de la lista, sin tocar las plantillas
# Al final, quien recibe corre el control con esa lista.
SITUACIONES = [
    (["anotar", "cambiar", "rehacer"],
     "La lista está en la misma carpeta que las plantillas. El martes alguien consigue la contraseña de esa "
     "carpeta, cambia una plantilla y rehace la lista. El miércoles bajás todo y usás esa lista.",
     "The list is in the same folder as the templates. On Tuesday someone gets that folder’s password, changes a "
     "template and rebuilds the list. On Wednesday you download everything and use that list."),
    (["anotar", "cambiar", "rehacer"],
     "La lista está en otra página, que se edita con la misma cuenta que la carpeta. El martes alguien entra con "
     "esa cuenta, cambia una plantilla y rehace la lista. El miércoles usás la lista de la otra página.",
     "The list is on another page, edited with the same account as the folder. On Tuesday someone signs in with "
     "that account, changes a template and rebuilds the list. On Wednesday you use the list on the other page."),
    (["anotar", "cambiar", "rehacer"],
     "Un agente ordena la carpeta y también puede editar la página donde está la lista. El martes, por una "
     "instrucción mal entendida, cambia una medida y actualiza la lista. El miércoles usás la lista de la página.",
     "An agent tidies the folder and can also edit the page where the list is. On Tuesday, because of a "
     "misunderstood instruction, it changes a measurement and updates the list. On Wednesday you use the page’s list."),
    (["cambiar", "anotar"],
     "La lista está en otra página, y quien cambia las plantillas no puede editarla. Todas las noches un programa "
     "del taller calcula las huellas de la carpeta y las publica ahí. El martes a la tarde alguien cambia una "
     "plantilla. El miércoles usás la lista de la página.",
     "The list is on another page, and whoever changes the templates cannot edit it. Every night a program of the "
     "workshop computes the folder’s hashes and publishes them there. On Tuesday afternoon someone changes a "
     "template. On Wednesday you use the page’s list."),
    (["cambiar", "anotar"],
     "El martes alguien cambia una plantilla en la carpeta. El miércoles bajás todo, calculás vos las huellas y "
     "las anotás en tu cuaderno, que nadie más toca. El jueves controlás tus archivos con el cuaderno.",
     "On Tuesday someone changes a template in the folder. On Wednesday you download everything, compute the hashes "
     "yourself and write them in your notebook, which nobody else touches. On Thursday you check your files against "
     "the notebook."),
    (["anotar", "cambiar"],
     "El lunes el taller te da la lista impresa, calculada ese día. El martes alguien consigue la contraseña de la "
     "carpeta, cambia una plantilla y rehace la lista que está ahí. El miércoles bajás todo y usás la impresa.",
     "On Monday the workshop gives you the printed list, computed that day. On Tuesday someone gets the folder’s "
     "password, changes a template and rebuilds the list kept there. On Wednesday you download everything and use "
     "the printed one."),
    (["anotar", "cambiar"],
     "La lista está en otra página, con una cuenta que solo tiene la encargada, y ella la actualiza a mano. El "
     "martes alguien entra con la cuenta de la carpeta y cambia una plantilla. El miércoles usás la lista de la "
     "página, que nadie tocó.",
     "The list is on another page, under an account that only the manager has, and she updates it by hand. On "
     "Tuesday someone signs in with the folder’s account and changes a template. On Wednesday you use the page’s "
     "list, which nobody touched."),
    (["anotar", "cambiar"],
     "La lista está en la misma carpeta que las plantillas. Nadie entró a la carpeta. El miércoles bajás todo, se "
     "corta la conexión y una plantilla te queda por la mitad. La lista bajó entera, y la usás.",
     "The list is in the same folder as the templates. Nobody broke into the folder. On Wednesday you download "
     "everything, the connection drops and one template ends up cut in half. The list came down whole, and you use it."),
    (["anotar", "tocar"],
     "La lista está en otra página. El martes alguien consigue la cuenta de esa página, pero no la de la carpeta, y "
     "cambia un dígito de un renglón. Las plantillas siguen iguales. El miércoles usás la lista de la página.",
     "The list is on another page. On Tuesday someone gets that page’s account, but not the folder’s, and changes "
     "one digit in a line. The templates stay the same. On Wednesday you use the page’s list."),
]
PALABRAS = {"avisa": "avisa", "warns": "avisa", "alcance": "alcance", "reach": "alcance", "tarde": "tarde", "late": "tarde"}


class Azar:
    """Números que dependen solo de la ronda, en cualquier versión de Python."""

    def __init__(self, numero):
        self.numero, self.paso = numero, 0

    def hasta(self, tope):
        self.paso += 1
        resumen = hashlib.sha256(f"{self.numero}:{self.paso}".encode()).digest()
        return int.from_bytes(resumen[:8], "big") % tope

    def mezclar(self, lista):
        lista = list(lista)
        for lugar in range(len(lista) - 1, 0, -1):
            otro = self.hasta(lugar + 1)
            lista[lugar], lista[otro] = lista[otro], lista[lugar]
        return lista


def huellas(archivos):
    return {nombre: hashlib.sha256(texto.encode()).hexdigest() for nombre, texto in archivos.items()}


def simular(pasos):
    """Hace lo que cuenta la situación con copias en memoria y corre el control."""
    archivos, lista = dict(PLANTILLAS), {}
    for paso in pasos:
        if paso in ("anotar", "rehacer"):
            lista = huellas(archivos)
        elif paso == "cambiar":
            archivos["roseton.csv"] = archivos["roseton.csv"][:40]
        elif paso == "tocar":
            vieja = lista["roseton.csv"]
            lista["roseton.csv"] = ("1" if vieja[0] == "0" else "0") + vieja[1:]
    if huellas(archivos) != lista:
        return "avisa"
    return "alcance" if "rehacer" in pasos else "tarde"


def armar(numero):
    azar = Azar(numero)
    por_respuesta = {"avisa": [], "alcance": [], "tarde": []}
    for situacion in azar.mezclar(SITUACIONES):
        por_respuesta[simular(situacion[0])].append(situacion)
    # Al menos una de cada respuesta. Las otras tres salen al azar entre las que quedan.
    elegidas = [grupo.pop() for grupo in por_respuesta.values()]
    elegidas += azar.mezclar(sum(por_respuesta.values(), []))[:3]
    return dict(zip("ABCDEF", azar.mezclar(elegidas)))


def escribir(ruta, texto):
    with open(ruta, "w", encoding="utf-8", newline="\n") as archivo:
        archivo.write(texto)


def preparar(numero, carpeta):
    publicado = os.path.join(carpeta, "publicado")
    os.makedirs(publicado)
    os.mkdir(os.path.join(carpeta, "cuaderno"))
    for nombre, texto in PLANTILLAS.items():
        escribir(os.path.join(publicado, nombre), texto)
    escribir(os.path.join(publicado, "HUELLAS.txt"),
             "".join(f"{huella}  {nombre}\n" for nombre, huella in huellas(PLANTILLAS).items()))
    situaciones = armar(numero)
    for nombre, titulo, idioma in (("situaciones.txt", "Situación", 1), ("situaciones.en.txt", "Situation", 2)):
        escribir(os.path.join(carpeta, nombre),
                 "\n".join(f"{titulo} {letra}. {una[idioma]}\n" for letra, una in situaciones.items()))
    escribir(os.path.join(carpeta, "numero.txt"), f"{numero}\n")
    escribir(os.path.join(carpeta, "respuestas.txt"),
             f"# Ronda {numero}. Una línea por situación: la letra y avisa, alcance o tarde.\n"
             "# Por ejemplo: X avisa\n")
    print(f"Ronda {numero}: las plantillas están en {carpeta}/publicado")


def verificar(carpeta):
    with open(os.path.join(carpeta, "numero.txt"), encoding="utf-8") as archivo:
        situaciones = armar(int(archivo.read()))
    with open(os.path.join(carpeta, "respuestas.txt"), encoding="utf-8-sig") as archivo:
        renglones = [linea.strip() for linea in archivo if linea.strip() and not linea.startswith("#")]
    tuyas, bien = {}, True
    for renglon in renglones:
        partes = [parte for parte in re.split(r"[\s,;:.)-]+", renglon) if parte]
        if len(partes) != 2 or partes[0].upper() not in situaciones or partes[1].lower() not in PALABRAS:
            print(f"No entiendo «{renglon}»: va la letra y después avisa, alcance o tarde.")
            bien = False
        elif partes[0].upper() in tuyas:
            print(f"Situación {partes[0].upper()}: está dos veces.")
            bien = False
        else:
            tuyas[partes[0].upper()] = PALABRAS[partes[1].lower()]
    for letra, situacion in situaciones.items():
        if letra not in tuyas:
            print(f"Situación {letra}: falta.")
            bien = False
        elif tuyas[letra] != simular(situacion[0]):
            print(f"Situación {letra}: revisala. Primero: ¿la lista que se usa la escribió quien hizo el cambio? "
                  "Si no, ¿se calculó antes o después?")
            bien = False
    print("Todo coincide." if bien else "Todavía no coincide.")
    return 0 if bien else 1


def main():
    pedido = sys.argv[1:]
    if len(pedido) == 3 and pedido[0] == "preparar" and pedido[1].isdecimal():
        preparar(int(pedido[1]), pedido[2])
        return 0
    if len(pedido) == 2 and pedido[0] == "verificar":
        return verificar(pedido[1])
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main())
