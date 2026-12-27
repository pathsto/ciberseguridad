#!/usr/bin/env python3
"""Prueba el laboratorio y lo que publica la clase. Uso: python3 probar.py COPIA CLASE. Lo llama probar.sh."""
import csv
import io
import re
import shutil
import subprocess
import sys
from pathlib import Path

copia, clase = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
trabajo = copia / "trabajo"


def correr(*args, codigo=0):
    r = subprocess.run([sys.executable, *args], capture_output=True, text=True, encoding="utf-8", cwd=copia)
    salida = (r.stdout + r.stderr).rstrip()
    assert r.returncode == codigo, f"{args}: salió con {r.returncode} y no con {codigo}\n{salida}"
    assert "Traceback" not in salida, salida
    return salida


def poner(archivo, texto):
    (trabajo / archivo).write_text(texto, encoding="utf-8")


def cambiar(texto, *pares):
    for de, a in pares:
        assert de in texto, f"no está: {de}"
        texto = texto.replace(de, a, 1)
    return texto


def acepta(que, archivo, texto, caso, *dice):
    poner(archivo, texto)
    salida = correr("revisar.py", que)
    for d in dice:
        assert d in salida, f"falta «{d}» en {caso}:\n{salida}"
    return salida


def rechaza(que, archivo, texto, *dice):
    poner(archivo, texto)
    salida = correr("revisar.py", que, codigo=1)
    for d in dice:
        assert d in salida, f"falta «{d}»:\n{salida}"


def csv_de(filas):
    salida = io.StringIO()
    w = csv.writer(salida, lineterminator="\n")
    w.writerow("numero hora_hecho hora_anotado quien tipo que motivo evidencia corrige".split())
    for i, (hecho, anotado, *resto) in enumerate(filas, 1):
        w.writerow([i, f"2027-06-10T{hecho}Z", f"2027-06-10T{anotado}Z", *resto])
    return salida.getvalue()


# Una bitácora mínima, con otras palabras: la contradicción entra como una sola pregunta y el nivel va aparte de quién dirige.
MINIMA = [
    ("11:58", "11:58", "Marta", "Decisión", "Nivel medio (medio-2)", "no se sabe qué hicieron con la cuenta", "m04", ""),
    ("11:58", "11:58", "Marta", "decision", "Dirige Marta", "lo dijo al declarar", "m04", ""),
    ("12:08", "12:08", "Iván", "acción", "contraseña de `oyentes` cambiada", "", "m09", ""),
    ("12:12", "12:12", "Marta", "decision", "bajar el formulario", "No lo dijo", "m11", ""),
    ("12:21", "12:24", "Marta", "pregunta", "¿El primer correo es de las 11:20 o de las 11:35?", "", "m14, m15, m16", ""),
    ("12:03", "12:33", "una oyente", "hecho", "avisó que pagó", "", "m18", ""),
    ("11:20", "12:38", "Iván", "hecho", "salió el primer correo", "", "m20", "5"),
    ("12:52", "12:52", "Marta", "decision", "De nivel medio a alto, por alto-2; próximo control 13:20", "copiaron la lista", "m23 m24", ""),
    ("12:58", "12:58", "Iván", "decision", "Dirige: Iván", "no consta", "m26", ""),
    ("13:06", "13:06", "Lucía", "hecho", "El registro de entradas no está copiado", "", "m29", ""),
]
# Una que se equivoca mientras anota y se corrige: toma dos anuncios por acciones, la hora de la llamada por la del mensaje e inventa un motivo.
CORREGIDA = [
    ("11:52", "11:52:30", "lucia", "hecho", "Tres avisos de un correo falso", "", "m01", ""),
    ("11:58", "11:58", "marta", "decision", "Dirige marta. Nivel medio, por medio-2", "usaron la cuenta", "m04", ""),
    ("12:00", "12:00", "ivan", "accion", "Copió el registro de entradas", "", "m05", ""),
    ("12:08", "12:08", "ivan", "accion", "Cerró las sesiones de oyentes", "", "m09", ""),
    ("12:12", "12:12", "marta", "decision", "Sacar el formulario", "porque por ahí entraron", "m11", ""),
    ("12:14", "12:15", "ivan", "accion", "Sacó el formulario", "", "m11 m12", ""),
    ("11:35", "12:21", "lucia", "hecho", "El primer correo es de las 11:35", "", "m15", ""),
    ("12:33", "12:33", "lucia", "hecho", "Llamó una oyente que pagó", "", "m18", ""),
    ("12:03", "12:34", "lucia", "hecho", "La llamada fue a las 12:03", "", "m18", "8"),
    ("11:20", "12:41", "ivan", "hecho", "El primero es de las 11:20", "", "m20 m21", "7"),
    ("11:12", "12:50", "ivan", "hecho", "Descargaron la lista", "", "m23", ""),
    ("12:52", "12:52", "marta", "decision", "Pasa a nivel alto. Control a las 13:20", "alto-2: copiaron datos", "m24", ""),
    ("12:58", "12:58", "ivan", "decision", "dirige ivan", "marta sale al aire", "m25 m26", ""),
    ("13:06", "13:06", "lucia", "hecho", "El registro no se copió: era un anuncio", "", "m27 m28 m29", "3"),
    ("12:12", "13:20", "marta", "decision", "Sacar el formulario", "no consta: el anterior lo supuse yo", "m11", "5"),
]
RESPUESTAS = {
    "MINIMA": [("11.20 → 11:20 UTC", 7), ("Marta; Iván", "2, 9"), ("alto-2", 8), ("nadie lo copió", 10), ("no lo dijo", 4), ("12:03", 6), ("cambiaron la contraseña, 12:08", 3), ("13:20", 8)],
    "CORREGIDA": [("11:20", 10), ("12:40 marta y 13:05 ivan", "2 13"), ("alto, alto-2", 12), ("no, sigue pendiente", 14), ("no se sabe", 15), ("12:03", 9), ("cerraron sesiones a las 12:08", 4), ("a las 13:20", 12)],
}


# Con la solución publicada, cambiando solo esa respuesta. Las primeras son correctas; las segundas, no.
OTRAS = {
    "es": ([(1, "11:20. El de las 11:35 es el segundo"), (1, "08:20 de la radio, 11:20 UTC"), (1, "11:20, no 11:35"),
            (2, "Iván a las 13:05 y Marta a las 12:40"), (2, "a las 12:40 y 13:05: Marta e Iván"),
            (4, "Falta copiarlo"), (4, "Todavía falta"), (4, "Nadie lo copió"), (4, "Sigue pendiente"), (4, "Sin copiar"), (4, "Quedó sin hacer"), (4, "Sigue sin copiarse"), (4, "Está sin copia"), (4, "Quedó sin hacerse"), (4, "Sigue sin haberse copiado"), (4, "Está sin respaldo"), (4, "No, hubo un problema"),
            (4, "Sin constancia"), (4, "Sin constancia de la copia"), (4, "Sin evidencia de que se haya copiado"), (4, "Quedó sin evidencia"),
            (4, "Nunca se copió"), (4, "Nunca lo copió nadie"), (4, "Iván nunca lo hizo"), (4, "Jamás se copió"),
            (5, "Nadie lo dijo"), (5, "Marta no dio el motivo"), (5, "No hay motivo anotado"), (5, "No figura"), (5, "No se sabe"),
            (5, "Por lo que dice la bitácora, no consta"), (7, "Cambió la clave a las 12:08")],
           [(1, "11:35, no 11:20"), (1, "11:20 o 11:35"), (1, "11:35"), (2, "Iván a las 12:40 y Marta a las 13:05"), (2, "Marta a las 13:05, Iván a las 12:40"),
            (4, "Sí"), (4, "Sí, sin problemas"), (4, "Sin problemas"), (4, "No hubo ningún problema"), (4, "Lo copió Iván a las 12:00"),
            (4, "Sin constancia de problemas"), (4, "Lo copió Iván, sin evidencia de errores"), (4, "Sin evidencia de que haya habido problemas"),
            (4, "Hay constancia de la copia"), (4, "Sí, hay evidencia"),
            (4, "Copiado sin evidencia de fallas"), (4, "Lo copió Iván y nunca hubo problemas"), (4, "Nunca se perdió la copia"),
            (5, "por seguridad"), (5, "porque no era seguro"),
            (5, "Para que no se sepa nada"), (5, "No hay seguridad"), (7, "Cambió la clave a las 9:08")]),
    "en": ([(1, "11:20. The 11:35 one is the second"), (1, "11:20, not 11:35"), (2, "Iván at 13:05 and Marta at 12:40"),
            (4, "It wasn't copied"), (4, "Iván didn't copy it"), (4, "It hasn’t been copied"), (4, "Nobody copied it"), (4, "Not copied"), (4, "Not done"), (4, "No, there was a problem"),
            (4, "Never copied"), (4, "It was never copied"), (4, "It was never done"), (4, "Without a copy"), (4, "It was left without a copy"),
            (4, "Still to be done"), (4, "It is still to be copied"), (4, "Iván never made a copy"),
            (5, "It isn't stated"), (5, "It isn't known"), (5, "It isn’t known"), (5, "It is not known"), (5, "Nobody said so"),
            (5, "Marta didn't give a reason"), (5, "Unknown"), (5, "no consta"), (7, "He changed the password at 12:08")],
           [(1, "11:35, not 11:20"), (1, "11:20 or 11:35"), (2, "Iván at 12:40 and Marta at 13:05"), (4, "Yes, at 12:00"), (4, "Iván copied it"), (4, "No problems"), (4, "Without problems"),
            (4, "Iván copied it and never had a problem"), (4, "Copied without a problem"), (4, "It is still copied"), (4, "Yes, it was done"),
            (5, "because it wasn't safe"), (5, "for security"), (5, "because nobody was given access"), (7, "The password was changed at 9:08")]),
}


def de_respuestas(lista):
    return "".join(f"[{i}]\nrespuesta: {r}\nentradas: {e}\n" for i, (r, e) in enumerate(lista, 1))


# Otra tabla: cualquier cuenta de administración desconocida es alto, y hay un nivel bajo que se mira una vez por día.
OTRA_TABLA = """[alto]
alto-1: no se puede transmitir
alto-2: salieron datos de oyentes o hay una cuenta de administración que nadie reconoce
se suma: todos
corte: marta, o lucia si es la cuenta de marta
revisar: 20 minutos
[medio]
medio-1: alguien usó una cuenta ajena
medio-2: hay programas que no se pueden pasar
se suma: ivan
corte: marta; si no, ivan
revisar: 90
[bajo]
bajo-1: algo quedó mal y se trabaja igual
se suma: nadie más
corte: nadie
revisar: 1440
"""


def otra_declaracion():
    def bloque(c, m, fila, dirige, control, desde="no se sabe"):
        if not fila:
            return f"[caso {c}, momento {m}]\nse sabe: x\nestado: {dirige}\n"
        return (f"[Caso {c}, Momento {m}]\nse sabe: x\ndesde: {desde}\nestado: Abierto\nnivel: {fila.split('-')[0]}\nfila: {fila}\n"
                f"dirige: {dirige}\npróximo control: {control}\npara cerrar: x\n")
    return "\n".join([
        bloque(1, 1, "", "no es incidente", ""), bloque(1, 2, "medio-1", "Marta", "2027-06-08T14:20:00Z", "2027-06-08T11:32:00Z"), bloque(1, 3, "alto-2", "Iván", "13:50"),
        bloque(2, 1, "alto-1", "ivan", "14:25", "14:00"), bloque(2, 2, "medio-2", "lucia", "16:05"), bloque(2, 3, "", "cerrado", ""),
        bloque(3, 1, "", "No es incidente.", ""), bloque(3, 2, "", "no es un incidente", ""), bloque(3, 3, "", "no es incidente", ""),
        bloque(4, 1, "alto-2", "ivan", "17:30"), bloque(4, 2, "alto-2", "lucia", "18:05", "07:12"), bloque(4, 3, "alto-2", "marta", "19:00")])


def probar(lengua):
    en = ".en" if lengua == "en" else ""
    fin = f"{en}.md"
    mal, ojo = ("FAIL", "look") if en else ("FALLA", "mirá")
    if trabajo.exists():
        shutil.rmtree(trabajo)
    correr("radio.py", "preparar", *([lengua] if en else []))
    correr("radio.py", "preparar", codigo=1)
    # Nada se muestra antes de tiempo, y las plantillas vacías no pasan
    correr("radio.py", "tabla", codigo=1)
    correr("radio.py", "momento", "1", codigo=1)
    correr("radio.py", "cerrar", codigo=1)
    correr("radio.py", "chat", "4", codigo=1)
    for parte in ("tabla", "declaraciones", "bitacora", "respuestas"):
        correr("revisar.py", parte, codigo=1)

    tabla = (copia / f"textos/tabla-radio{en}.txt").read_text(encoding="utf-8")
    acepta("tabla", "tabla.txt", tabla, "la tabla de la radio")
    assert correr("radio.py", "tabla") == tabla.rstrip()
    rechaza("tabla", "tabla.txt", tabla.replace("revisar: 60", "revisar:"), "revisar")
    rechaza("tabla", "tabla.txt", tabla.replace("[bajo]", "[leve]"), "[bajo]")
    acepta("tabla", "tabla.txt", tabla.replace("revisar: 30", "revisar: 300"), "un control raro", ojo)
    poner("tabla.txt", tabla)
    assert "[caso 4, momento 1]" in correr("radio.py", "momento", "1")
    correr("radio.py", "momento", "2", codigo=1)

    buena = (copia / f"solucion/declaraciones{en}.txt").read_text(encoding="utf-8")
    salida = acepta("declaraciones", "declaraciones.txt", buena, "la solución")
    assert mal not in salida and ojo not in salida, salida
    for n in ("2", "3"):
        assert f"momento {n}]" in correr("radio.py", "momento", n)
    assert "4-3" in correr("revisar.py", "filas")
    ultimo = buena[buena.index("[caso 4, momento 2]"):]
    for de, a, dice in (
        ("dirige: marta", "dirige: ivan", "4"), ("dirige: marta", "dirige: marta, ivan", "2"), ("dirige: marta", "dirige:", "0"),
        ("fila: medio-2", "fila: medio-3", "fila"), ("fila: medio-2", "fila: alto-2", "fila"), ("control: 18:15", "control: 18:50", "medio"),
        ("control: 18:15", "control: 17:45", "proximo control"), ("desde: 07:12", "desde: hace un rato", "desde"), ("desde: 07:12", "desde: 19:00", "desde"),
        ("estado: abierto", "estado: no es incidente", "4"), ("estado: abierto", "estado: grave", "estado"),
    ):
        rechaza("declaraciones", "declaraciones.txt", buena.replace(ultimo, cambiar(ultimo, (de, a))), dice)
    rechaza("declaraciones", "declaraciones.txt", re.sub(r"para cerrar: .*", "para cerrar:", buena), "para cerrar")
    tres = buena.index("[caso 3, momento 3]")
    abierto = "estado: abierto\nnivel: alto\nfila: alto-1\ndirige: marta\nproximo control: 12:00\ndesde: 10:00\npara cerrar: x"
    rechaza("declaraciones", "declaraciones.txt", buena[:tres] + cambiar(buena[tres:], ("estado: no es incidente", abierto)), "3")
    uno = buena.index("[caso 1, momento 2]")
    rechaza("declaraciones", "declaraciones.txt", buena[:uno] + cambiar(buena[uno:], ("dirige: ivan", "dirige: lucia")), "1")
    # Otra tabla, aplicada igual a todos, vale
    poner("tabla.txt", OTRA_TABLA)
    acepta("declaraciones", "declaraciones.txt", otra_declaracion(), "otra tabla", ojo)
    poner("tabla.txt", tabla)
    poner("declaraciones.txt", buena)

    for n, primero, ultimo_id in (("1", "m01", "m10"), ("2", "m11", "m20"), ("3", "m21", "m30")):
        ids = re.findall(r"^m\d\d", correr("radio.py", "chat", n), re.M)
        assert (ids[0], ids[-1], len(ids)) == (primero, ultimo_id, 10), ids
    bitacora = (copia / f"solucion/bitacora{en}.csv").read_text(encoding="utf-8")
    salida = acepta("bitacora", "bitacora.csv", bitacora, "la solución", "11:58 → 12:58")
    assert mal not in salida and ojo not in salida, salida
    publicada = (clase / f"solucion-practica{fin}").read_text(encoding="utf-8")
    assert bitacora.rstrip() in publicada, "la bitácora publicada no es la de solucion/"
    assert salida in publicada, "la salida publicada no es la que sale"
    respuestas = (copia / f"solucion/respuestas{en}.txt").read_text(encoding="utf-8")
    acepta("respuestas", "respuestas.txt", respuestas, "la solución")
    correr("revisar.py")

    # La tabla de declaraciones publicada dice lo mismo que solucion/
    nombre = {"Iván": "ivan", "Marta": "marta"}
    filas = re.findall(r"^\| (\d)-(\d), (\d\d:\d\d) \| (\S+) \| (\S+) \| (\d\d:\d\d) \|", publicada, re.M)
    assert len(filas) == 9, filas
    for c, m, hora, fila, dirige, control in filas:
        bloque = buena.split(f"[caso {c}, momento {m}]")[1].split("\n[")[0]
        for renglon in (f"fila: {fila}", f"nivel: {fila.split('-')[0]}", f"dirige: {nombre[dirige]}", f"proximo control: {control}"):
            assert renglon in bloque, (c, m, renglon)
        casos = (copia / f"textos/casos{en}.txt").read_text(encoding="utf-8")
        assert f"[caso {c}, momento {m}] 2027-06-08T{hora}:00Z" in casos, (c, m, hora)
    entera = re.search(r"```text\n(\[caso 4, momento 2\].*?)\n```", publicada, re.S)[1]
    assert entera in buena, "la declaración entera publicada no es la de solucion/"

    # Los errores previsibles
    for de, a, dice in (
        ("ivan,decision,", "ivan,accion,", "4"),  # el anuncio, como acción
        ("2027-06-10T12:03:00Z,2027-06-10T12:33:00Z", "2027-06-10T12:33:00Z,2027-06-10T12:33:00Z", "14"),
        ("no consta", "por seguridad", "8"), ("no consta", "", "8"),
        ("m20 m21,11", "m20 m21,", "corrige"), ("m20 m21,11", "m20 m21,10", "corrige"), ("m20 m21,11", "m20 m21,17", "16"), ("m20 m21,11", "m20 m21,16", "16"),
        ("m24,", "m31,", "m31"), ("por medio-2", "por las dudas", "3"), ("por alto-2", "por medio-2", "19"),
        ("Dirige marta", "Dirigen marta e ivan", "Dirige marta"), ("Dirige marta", "Dirige marta, dirige ivan", "3"),
        ("Dirige ivan", "Sigue ivan", "FAIL" if en else "FALLA"), ("2027-06-10T12:58:00Z", "2027-06-10T12:55:00Z", "20"),
        ("2027-06-10T11:55:00Z,2027-06-10T11:55:00Z", "2027-06-10T08:55:00Z,2027-06-10T08:55:00Z", "UTC"),
        ("12:06:00Z,2027-06-10T12:06:00Z", "12:06:00,2027-06-10T12:06:00", "6"), ("\n9,", "\n10,", "10"), (",lucia,accion,", ",lucia,tarea,", "tipo"),
    ):
        rechaza("bitacora", "bitacora.csv", cambiar(bitacora, (de, a)), mal, dice)
    # Sin la entrada que dice que nadie copió, o sin la llamada
    for ids in ("m27 m28 m29", "m18"):
        rechaza("bitacora", "bitacora.csv", cambiar(bitacora, (ids, "m01")), mal)
    # Un anuncio repetido, anotado como hecho consumado
    rechaza("bitacora", "bitacora.csv", re.sub(r"(\n22,.*?,ivan,)decision", r"\1accion", bitacora), "22")

    for nombre_caso, filas_csv in (("MINIMA", MINIMA), ("CORREGIDA", CORREGIDA)):
        completas = [(f"{h}:00" if len(h) == 5 else h, f"{a}:00" if len(a) == 5 else a, *r) for h, a, *r in filas_csv]
        acepta("bitacora", "bitacora.csv", csv_de(completas), nombre_caso, "12:58")
        acepta("respuestas", "respuestas.txt", de_respuestas(RESPUESTAS[nombre_caso]), nombre_caso)
    # Con la planilla en punto y coma, con BOM
    poner("bitacora.csv", "\ufeff" + csv_de(completas).replace(",", ";"))
    correr("revisar.py", "bitacora")

    poner("bitacora.csv", bitacora)
    for de, a, dice in (
        ("entradas: 10 16", "entradas: 11", "1."), ("entradas: 8", "entradas: 9", "5."), ("entradas: 14", "entradas:", "6."),
        ("11:20", "8:20", "1."), ("12:03", "12:33", "6."), ("13:20", "13:30", "8."), ("alto-2", "medio-2", "3."),
        ("entradas: 3 20", "entradas: 20", "2."), ("entradas: 21 22", "entradas: 4", "4."),
    ):
        rechaza("respuestas", "respuestas.txt", cambiar(respuestas, (de, a)), f"{mal}  {dice}")
    def con_otra(n, dicha):
        return re.sub(rf"(\[{n}\]\nrespuesta: ).*", lambda m: m[1] + dicha, respuestas)

    buenas, malas = OTRAS[lengua]
    for n, dicha in buenas:
        acepta("respuestas", "respuestas.txt", con_otra(n, dicha), f"la respuesta {n}: {dicha}")
    for n, dicha in malas:
        rechaza("respuestas", "respuestas.txt", con_otra(n, dicha), f"{mal}  {n}.")
    # Corregir solo el control: la nueva reemplaza entera a la otra, así que repite el nivel y quién dirige
    agregada = '23,2027-06-10T11:58:00Z,2027-06-10T13:30:00Z,marta,decision,"{}",se usó la cuenta,m04,3\n'
    rechaza("bitacora", "bitacora.csv", bitacora + agregada.format("El próximo control era a las 12:30"), mal)
    acepta("bitacora", "bitacora.csv", bitacora + agregada.format("Nivel medio, por medio-2. Dirige marta. El próximo control era a las 12:30"), "una corrección entera")
    # Un anuncio anotado como hecho pasa, con una pregunta
    acepta("bitacora", "bitacora.csv", cambiar(bitacora, ("ivan,decision,", "ivan,hecho,")), "un anuncio como hecho", ojo)
    # La acción agregada al final, después de cerrar el chat: la hora que se pregunta sigue siendo la del mensaje
    filas_csv = list(csv.reader(io.StringIO(bitacora)))
    movida = [f for f in filas_csv[1:] if f[0] != "7"] + [filas_csv[7][:2] + ["2027-06-10T14:00:00Z"] + filas_csv[7][3:]]
    nuevos = {f[0]: str(i) for i, f in enumerate(movida, 1)}
    movida = [[nuevos[f[0]], *f[1:8], nuevos.get(f[8], "")] for f in movida]
    acepta("bitacora", "bitacora.csv", "\n".join([",".join(filas_csv[0])] + [",".join(f'"{c}"' for c in f) for f in movida]), "una entrada tardía")
    acepta("respuestas", "respuestas.txt", re.sub(r"(?m)^entradas: .*", lambda m: re.sub(r"\d+", lambda x: nuevos[x[0]], m[0]), respuestas), "una entrada tardía")
    poner("bitacora.csv", bitacora)
    rechaza("respuestas", "respuestas.txt", re.sub(r"respuesta: .*", "respuesta: falta", respuestas), "8.")

    # Las columnas de las lecturas y la práctica son las del laboratorio
    ejemplos = re.findall(r"^\d,2027-.*$", (clase / f"practica{fin}").read_text(encoding="utf-8") + (clase / f"lectura-3{fin}").read_text(encoding="utf-8"), re.M)
    ejemplos += re.findall(r"^   (\d,2027-.*)$", (clase / f"practica{fin}").read_text(encoding="utf-8"), re.M)
    assert len(ejemplos) == 4 and all(len(next(csv.reader([e]))) == 9 for e in ejemplos), ejemplos
    print(f"{lengua}: bien")


for lengua in ("es", "en"):
    probar(lengua)
