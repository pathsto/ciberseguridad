#!/usr/bin/env python3
"""Prueba el laboratorio y lo que publica la clase. Lo llama probar.sh. Uso: python3 probar.py COPIA CLASE"""
import csv
import io
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

if len(sys.argv) != 3:
    sys.exit(__doc__)
copia, clase = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
trabajo = copia / "trabajo"
entorno = {**os.environ, "LC_ALL": "C.UTF-8", "TZ": "America/Lima"}  # Otro huso: nada tiene que depender del de la máquina.
ARCHIVOS = ("informe.txt", "fallas.csv", "pasadas.csv", "cambios.csv", "bitacora.csv", "carpeta/contactos.csv", "carpeta/decisiones.csv", "carpeta/registros.csv", "carpeta/ajustes.csv")
hechas = 0


def comprobar(que, cierto):
    global hechas
    assert cierto, que
    hechas += 1


def correr(*args, codigo=0, dice=(), no_dice=()):
    r = subprocess.run([sys.executable, "-B", *args], capture_output=True, text=True, encoding="utf-8", cwd=copia, env=entorno, timeout=30)
    salida = r.stdout + r.stderr
    comprobar(f"{args}: error del programa\n{salida}", "Traceback" not in salida)
    comprobar(f"{args}: salió con {r.returncode} y no con {codigo}\n{salida}", r.returncode == codigo)
    for d in [dice] if isinstance(dice, str) else dice:
        comprobar(f"{args}: falta «{d}»\n{salida}", d in salida)
    for d in [no_dice] if isinstance(no_dice, str) else no_dice:
        comprobar(f"{args}: sobra «{d}»\n{salida}", d not in salida)
    return salida


def con(nombre, lengua):
    base, _, extension = nombre.rpartition(".")
    return f"{base}.en.{extension}" if lengua == "en" else nombre


def resuelto(lengua="es"):
    """trabajo/ con la solución publicada."""
    shutil.rmtree(trabajo, ignore_errors=True)
    correr("preparar.py", *(["en"] if lengua == "en" else []))
    for nombre in ARCHIVOS:
        shutil.copyfile(copia / "solucion" / con(nombre, lengua), trabajo / nombre)


def escribir(nombre, texto):
    (trabajo / nombre).write_text(texto, encoding="utf-8")


def con_cambio(parte, nombre, de, a, codigo=0, dice=(), no_dice=()):
    """Cambia un pedazo de un archivo, revisa una parte y lo deja como estaba."""
    ruta = trabajo / nombre
    antes = ruta.read_text(encoding="utf-8")
    comprobar(f"{nombre} no tiene una sola vez «{de}»", antes.count(de) == 1)
    ruta.write_text(antes.replace(de, a), encoding="utf-8")
    correr("revisar.py", parte, codigo=codigo, dice=dice, no_dice=no_dice if codigo else ["FALLA", *no_dice])
    ruta.write_text(antes, encoding="utf-8")


def campo(parte, nombre, valor, codigo=0, dice=()):
    ruta = trabajo / "informe.txt"
    antes = ruta.read_text(encoding="utf-8")
    nuevo, veces = re.subn(rf"^{nombre}: .*$", lambda _: f"{nombre}: {valor}", antes, flags=re.M)
    comprobar(f"informe.txt no tiene {nombre}", veces == 1)
    ruta.write_text(nuevo, encoding="utf-8")
    correr("revisar.py", parte, codigo=codigo, dice=dice, no_dice=() if codigo else ("FALLA",))
    ruta.write_text(antes, encoding="utf-8")


def bloques(archivo, lenguaje):
    texto = (clase / archivo).read_text(encoding="utf-8")
    return [re.sub(rf"^{m[1]}", "", m[2], flags=re.M) for m in re.finditer(rf"^( *)```{lenguaje}\n(.*?)^\1```$", texto, re.M | re.S)]


def publicado(lengua):
    """La solución de la clase es la del laboratorio, con las salidas reales."""
    resuelto(lengua)
    correr("preparar.py", codigo=1, dice="trabajo/")
    solucion = f"solucion-practica{'.en' if lengua == 'en' else ''}.md"
    textos, tablas = bloques(solucion, "text"), bloques(solucion, "csv")
    leer = lambda nombre: (copia / "solucion" / con(nombre, lengua)).read_text(encoding="utf-8")
    for nombre in ("fallas.csv", "pasadas.csv", "cambios.csv", "bitacora.csv"):
        comprobar(f"{solucion}: {nombre}", leer(nombre) in tablas)
    comprobar(f"{solucion}: informe", "\n".join(b for b in textos if b.startswith("# ")) == leer("informe.txt"))
    filas = "".join(leer(f"carpeta/{n}.csv") for n in ("contactos", "decisiones", "registros"))
    comprobar(f"{solucion}: la carpeta corregida", all(r in filas.splitlines() for r in next(t for t in tablas if t.startswith("marta,")).splitlines()))
    comprobar(f"{solucion}: salida de cambios", "$ python3 revisar.py cambios\n" + correr("revisar.py", "cambios") in textos)
    salida = correr("revisar.py", no_dice=["FALLA", "FAIL", "mirá   ", "look   "])
    comprobar("español en los mensajes en inglés", lengua == "es" or not re.search(r"[áéíóúñ¿«]|renglón|renglon ", salida))
    # Las otras pruebas que ofrece la solución: fallan antes y pasan después.
    ofrecidas = next(b for b in textos if b.startswith("contactos.csv |")).splitlines()
    filas = "".join(f"P{n},{'un cambio que vale' if lengua == 'es' else 'a change that works'},{r},ivan,2027-12-10,{p},{'que el teléfono atienda' if lengua == 'es' else 'that anyone answers'}\n" for n, r, p in zip((3, 4, 5), (11, 14, 16), ofrecidas))
    cabeza = leer("cambios.csv").splitlines()[0]
    escribir("cambios.csv", f"{cabeza}\n{filas}")
    correr("revisar.py", no_dice=["FALLA", "FAIL"])
    # Los dos ejemplos de la práctica ya pasan hoy, y el programa lo dice.
    practica = f"practica{'.en' if lengua == 'en' else ''}.md"
    for ejemplo in next(b for b in bloques(practica, "text") if b.startswith("registros.csv |")).splitlines():
        escribir("cambios.csv", f"{cabeza}\nN1,x y z,4,ivan,2027-12-10,{ejemplo},x y z\n" + "".join(filas.splitlines(True)[:2]))
        correr("revisar.py", "cambios", codigo=1, dice="la prueba ya pasa" if lengua == "es" else "the test already passes")


def entrega_distinta(lengua):
    """Otra entrega completa y válida: otras palabras, otro orden, otras elecciones."""
    resuelto(lengua)
    if lengua == "es":
        escribir("informe.txt", "comienzo: renglón 4\ndeteccion: el 10\ndeclaracion: 13\nfreno: 18\nvuelta: 19\ncomienzo_a_deteccion: 20 días, 9 horas y 6 minutos\ndeteccion_a_declaracion: 1:45\n"
                 "declaracion_a_freno: 225 min\nfreno_a_vuelta: 1 día y 20 minutos\nmas_larga: del comienzo a la detección\naprobacion_renglones: 2 y 4\naprobacion_se_sabia: que venían trece pedidos iguales\n"
                 "aprobacion_no_se_sabia: que había un correo de afuera\naprobacion_pantalla: decía actualizar la tienda y seguimiento de envíos,\ny daba cinco minutos\nespera_renglones: 8, 9, 11 y 14\nespera_se_sabia: que las direcciones cambiaban solas\n"
                 "espera_no_se_sabia: qué hacía que cambiaran las direcciones\ndias_sin_registro: 13 archivos\ns1_quien: marta\ns1_telefono: 5550102\ns2_quien: Lucía Ferreyra\ns2_telefono: 555 0122\ns2_archivo_del_10: Sí, justo\nno_se_sabe: si leyó pedidos antes del 13 de noviembre\n")
        escribir("fallas.csv", "archivo;fila;que_falta;renglon\nregistros;tienda;una semana de registro no alcanza;6\ndecisiones;no está;falta quién pausa al agente de la tienda;14\ndecisiones;apagar-tienda;solo Marta puede;17\ncontactos;marta, ivan y lucia;el número está en un correo;11 y 12\najustes.csv;pantalla-de-aprobacion;no muestra el permiso;4\n")
        escribir("pasadas.csv", "propuesta,renglon,que_cambia\nP8,5,Iván se entera esa noche\nP7,Ninguno,nadie entró con la contraseña\nP6,14,Iván lo pausa solo\nP5,16,hay más archivos para copiar\nP4,17,no hay que esperar a Marta\nP3,12,Iván llega o atiende antes\nP2,renglón 4,el cartel dice otra cosa\nP1,no,el cartel sigue siendo igual\n")
        escribir("cambios.csv", "propuesta;cambio;renglon;responsable;fecha;prueba;que_no_prueba\nN1;Los pedidos de noche esperan;4;Lucía Ferreyra;2027-11-22;ajustes | pedidos-de-noche | valor | tiene mañana;que alguien los mire a la mañana\n"
                 "N2;Alguien mira el registro todos los días;6;ivan;2028-01-15;registros.csv | registro=tienda | quien_lo_mira | = Iván, cada lunes;que lo mire de verdad\np5;Guardar un mes;16;Iván;2027-12-01;registros.csv | tienda | dias | >= 30 días;que se puedan sacar\n")
        escribir("carpeta/contactos.csv", "quien,rol,telefono,otro_medio,nota\nLucía,Atiende,(555-0121),5550122,\nIván,Sistemas,555 0111,ivan@totoral.example,anda de noche\nMarta,Dirige,555-0101,casa 555-0102,\n")
        escribir("carpeta/decisiones.csv", "decision,autoriza,reemplazo,como\nPausar asistente-tienda,Iván o Lucía,Marta,Panel de agentes\napagar-tienda,Marta,\"Lucía, y si no Iván\",Panel\npausar-asistente-programacion,ivan,marta,Panel\navisar-a-compradores,marta,lucia,Mensaje\n")
        escribir("carpeta/registros.csv", "registro,dias,donde,quien_lo_mira\ntienda,30 días,Panel,\"Iván, cada lunes\"\naprobaciones,365,Panel,nadie\nagente,365,Panel,nadie\n")
        escribir("carpeta/ajustes.csv", "ajuste,valor\npantalla-de-aprobacion,\"accion, motivo\"\naviso-de-aplicacion-nueva,nadie\nrevision-de-aplicaciones,nunca\npedidos-de-noche,esperan a la mañana\n")
        escribir("bitacora.csv", "numero,hora_hecho,hora_anotado,quien,tipo,que,motivo,evidencia,corrige\n1,2027-11-22T18:00Z,2027-11-22T18:00Z,yo,Decisión,Tres cambios,Cambian un renglón,,\n2,2027-11-22T18:10Z,2027-11-22T18:10Z,yo,hecho,Las pruebas fallan hoy,,revisar.py,\n3,2027-11-22T18:20Z,2027-11-22T18:21Z,yo,pregunta,¿Qué leyó antes?,,,\n")
        correr("revisar.py", dice=["fila 5: puede ser una mejora", "P3: sí, y ¿no cambia ya", "N1 es tuya", "ivan: tiene un solo teléfono", "30 días alcanzan", "s1: Omar llama a marta", "s2: Omar llama a lucia", "No falta nada."], no_dice="FALLA")
        return
    escribir("informe.txt", "comienzo: row 5\ndeteccion: 10\ndeclaracion: 13\nfreno: 18\nvuelta: 19\ncomienzo_a_deteccion: 20 days, 9 hours and 6 minutes\ndeteccion_a_declaracion: 105 minutes\ndeclaracion_a_freno: 3h45\n"
             "freno_a_vuelta: 1 day 0 h 20 min\nmas_larga: from start to detection\naprobacion_renglones: 1, 2, 4\naprobacion_se_sabia: thirteen requests looked the same\naprobacion_no_se_sabia: that an app was involved\n"
             "aprobacion_pantalla: update the shop, shipment tracking, five minutes\nespera_renglones: 14\nespera_se_sabia: the folder named Marta for the shop\nespera_no_se_sabia: when Marta would read the message\ndias_sin_registro: 13\n"
             "s1_quien: Lucía\ns1_telefono: 555-0122\ns2_quien: ivan\ns2_telefono: 555-0112 or 555-0111\ns2_archivo_del_10: Yes, it is the oldest one\nno_se_sabe: whether it read orders before the 13th\n")
    escribir("fallas.csv", "archivo,fila,que_falta,renglon\ndecisiones.csv,missing,no one can pause asistente-tienda,18\ndecisiones.csv,apagar-tienda,no stand-in for Marta,14\nregistros.csv,tienda,only seven days,16\ncontactos.csv,ivan,number is in an email,11\n")
    escribir("carpeta/registros.csv", "registro,dias,donde,quien_lo_mira\ntienda,20,Shop panel,nobody\naprobaciones,365,Agents panel,nobody\nagente,365,Agents panel,nobody\n")
    correr("revisar.py", dice=["20 days are enough", "Nothing is missing."], no_dice=["FAIL", "FALLA"])


def formas():
    """Cada respuesta, escrita de otras maneras que valen, y de otras que no."""
    resuelto()
    for v in ("20 d 9 h 6 min", "20 dias 9 hs 6 min", "20d 9h 6m", "489 h 6 min", "29346 min", "29.346 minutos", "20 días, 9:06", "20 días 9 horas 6 minutos", "489:06"):
        campo("tiempos", "comienzo_a_deteccion", v)
    for v in ("1 h 45", "1h45", "1:45 h", "105 min", "1 hora y 45 minutos", "0 d 1 h 45 min"):
        campo("tiempos", "deteccion_a_declaracion", v)
    for v in ("24 h 20 min", "1 d 20 min", "24:20", "1 d 0 h 20 min"):
        campo("tiempos", "freno_a_vuelta", v)
    for v in ("comienzo a detección", "comienzo-a-deteccion", "la primera, del comienzo a la detección", "detección, desde el comienzo", "comienzo_a_deteccion, 20 días"):
        campo("tiempos", "mas_larga", v)
    for nombre, v, dice in (("comienzo", "3", "comienzo: va el número"), ("comienzo", "", "comienzo: va el número"), ("deteccion", "9", "deteccion:"), ("declaracion", "12", "declaracion:"), ("freno", "15", "freno:"), ("vuelta", "18", "vuelta:"),
                            ("comienzo_a_deteccion", "21 d 9 h 6 min", "no da"), ("deteccion_a_declaracion", "45", "va un tiempo"), ("deteccion_a_declaracion", "", "va un tiempo"), ("declaracion_a_freno", "un rato", "va un tiempo"),
                            ("mas_larga", "freno_a_vuelta", "mas_larga"), ("mas_larga", "", "mas_larga"), ("mas_larga", "todas", "mas_larga")):
        campo("tiempos", nombre, v, 1, dice)

    for nombre, v, dice in (("aprobacion_renglones", "1, 3", "el renglón 3 se supo recién"), ("aprobacion_renglones", "5", "el renglón 5 se supo recién"), ("espera_renglones", "7, 8", "el renglón 7 se supo recién"), ("espera_renglones", "15", "se supo recién"),
                            ("espera_renglones", "", "van los números"), ("espera_renglones", "25", "no hay un renglón 25"), ("aprobacion_pantalla", "no sé", "va una frase")):
        campo("momentos", nombre, v, 1, dice)
    for n in (1, 2, 4, 8, 9, 10, 11, 12, 13, 14):
        campo("momentos", "espera_renglones", str(n))
    campo("momentos", "aprobacion_pantalla", "Lucía tendría que haber leído el motivo", dice="¿describe lo que había")
    campo("momentos", "aprobacion_pantalla", "Lucía debió preguntar qué era", dice="¿describe lo que había")
    antes = (trabajo / "informe.txt").read_text(encoding="utf-8")
    escribir("informe.txt", re.sub(r"^aprobacion_pantalla: .*$", "aprobacion_pantalla: El cartel no tenía el nombre de la aplicación ni el permiso", antes, flags=re.M))
    correr("revisar.py", "momentos", no_dice=["FALLA", "¿describe lo que había"])
    escribir("informe.txt", antes)
    campo("momentos", "aprobacion_se_sabia", "Fue un descuido de quien aprobó", dice="¿describe lo que había")

    for v in ("12", "7", "20", ""):
        campo("fallas", "dias_sin_registro", v, 1, "dias_sin_registro")
    for de, a, dice in (("contactos.csv,todas", "ajustes.csv,todas", "contactos.csv: buscá"), ("no está,Nadie figura para pausar a asistente-tienda", "pausar-asistente-programacion,La autoriza Iván", "no figura"),
                        (",Autoriza Marta y no hay reemplazo,14", ",Autoriza Marta y no hay reemplazo,5", "no se ve"), ("registros.csv,tienda,Se guardan", "registros.csv,agente,Se guardan", "registros.csv: compará")):
        con_cambio("fallas", "fallas.csv", de, a, 1, dice)
    # La cuarta falla, contada de otras maneras.
    for a in ("Hay fila para pausar a asistente-programacion y no para asistente-tienda", "Quién puede pausar al agente sin apagar la tienda", "Falta la decisión de frenar al agente de la tienda",
              "There is a row to pause asistente-programacion and none for asistente-tienda", "Who can pause the agent without shutting the shop", "The decision to stop the shop's agent is missing"):
        con_cambio("fallas", "fallas.csv", "no está,Nadie figura para pausar a asistente-tienda", f"no está,{a}", no_dice=["mirá   "])

    # Cada propuesta con cada renglón: valen solo los que cambian, y ninguno no vale para las que cambian algo.
    valen = {"P1": set(), "P2": set(range(2, 20)), "P3": set(range(11, 20)), "P4": {14, 15, 17, 18, 19}, "P5": {6, 16}, "P6": {14, 15, 17, 18, 19}, "P7": set(), "P8": set(range(5, 20))}
    publicadas = {f["propuesta"]: f for f in csv.DictReader(io.StringIO((copia / "solucion/pasadas.csv").read_text(encoding="utf-8")))}
    for p, renglones in valen.items():
        for r in ["ninguno", *range(1, 20)]:
            filas = [f"{q},{r if q == p else f['renglon']},una frase que dice algo" for q, f in publicadas.items()]
            escribir("pasadas.csv", "propuesta,renglon,que_cambia\n" + "\n".join(filas) + "\n")
            vale = r in renglones or (r == "ninguno" and not renglones)
            correr("revisar.py", "propuestas", codigo=0 if vale else 1, dice=() if vale else f"{p}: ")
    shutil.copyfile(copia / "solucion/pasadas.csv", trabajo / "pasadas.csv")
    con_cambio("propuestas", "pasadas.csv", "P8,5", "P2,5", 1, ["una fila por propuesta", "falta P8"])
    con_cambio("propuestas", "pasadas.csv", "P7,ninguno", "P7,", 1, "va el número de un renglón")


def pruebas():
    """cambios.csv: lo que vale y lo que no, antes y después."""
    resuelto()
    p6 = "decisiones.csv | pausar-asistente-tienda | autoriza | tiene ivan"
    for a in ("carpeta/decisiones.csv | pausar-asistente-tienda | autoriza | = iván", "decisiones|decision=pausar-asistente-tienda|autoriza|tiene algo", "Decisiones.csv | Pausar-Asistente-Tienda | como | tiene «pausar»", "decisiones.csv | pausar-asistente-tienda | reemplazo | no tiene marta"):
        con_cambio("cambios", "cambios.csv", p6, a, dice="P6: antes del cambio la prueba falla")
        con_cambio("carpeta", "cambios.csv", p6, a, dice="P6: después del cambio la prueba pasa")
    for a, dice in (("decisiones.csv | apagar-tienda | autoriza | tiene marta", "la prueba ya pasa"), ("decisiones.csv | pausar-asistente-tienda | autorisa | tiene ivan", "no tiene la columna"), ("decision.csv | x | autoriza | tiene ivan", "no hay un decision.csv"),
                    ("Iván puede pausar", "la prueba va así"), ("decisiones.csv | pausar-asistente-tienda | autoriza | ivan", "no entiendo la condición"), ("decisiones.csv | pausar-asistente-tienda | autoriza |", "la prueba va así")):
        con_cambio("cambios", "cambios.csv", p6, a, 1, dice)
    con_cambio("carpeta", "cambios.csv", p6, p6.replace("tiene ivan", "tiene marta"), 1, "la prueba sigue fallando")
    for de, a, dice in (("P6,Iván puede", "P7,Iván puede", "P7: "), ("P6,Iván puede", "P2,Iván puede", "repetida"), ("sin preguntar,14,marta", "sin preguntar,3,marta", "P6: buscá"), ("sin preguntar,14,marta", "sin preguntar,14,marta e ivan", "una sola persona"),
                        ("sin preguntar,14,marta", "sin preguntar,14,el equipo", "una sola persona"), ("2027-11-23", "pronto", "la fecha va así"), ("2027-11-23", "2027-11-20", "anterior a la revisión"),
                        (",Que el botón ande y que pausar no borre la memoria del agente", ",", "que_no_prueba")):
        con_cambio("cambios", "cambios.csv", de, a, 1, dice)
    con_cambio("cambios", "cambios.csv", "P6,Iván puede pausar a asistente-tienda sin preguntar,14", "P1,Tener más cuidado al aprobar,ninguno", 1, "no cambia ningún renglón")
    filas = (trabajo / "cambios.csv").read_text(encoding="utf-8").splitlines(True)
    for n in (1, 3):
        escribir("cambios.csv", "".join(filas[:n]))
        correr("revisar.py", "cambios", codigo=1, dice="van tres cambios")
    escribir("cambios.csv", "".join(filas))

    # La carpeta de antes, con los cambios elegidos y nada más: aparecen las cuatro fallas.
    for nombre in ARCHIVOS[5:]:
        shutil.copyfile(copia / "textos" / nombre, trabajo / nombre)
    correr("revisar.py", "carpeta", codigo=1, dice=["P2: la prueba sigue fallando", "marta: no hay un teléfono", "apagar-tienda: van quien autoriza", "falta quién puede pausar", "con 7 días"])
    correr("revisar.py", "situaciones", codigo=1, dice=["s1: con tu carpeta, Omar no encuentra", "s2: con tu carpeta, Omar no encuentra", "s2_archivo_del_10"])
    resuelto()
    for nombre, de, a, dice in (("contactos", "555-0111,", "555-0121,", "no es de los de telefonos.txt"), ("contactos", "555-0111,555-0112 (casa)", ",ivan@totoral.example", "ivan: no hay un teléfono"), ("decisiones", "apagar-tienda,marta,ivan", "apagar-tienda,marta,marta", "van quien autoriza"),
                                ("decisiones", "apagar-tienda,marta,ivan", "apagar-tienda,marta,nadie", "van quien autoriza"), ("decisiones", "apagar-tienda,marta,ivan", "apagar-tienda,marta,omar", "van quien autoriza"), ("decisiones", "avisar-a-compradores", "avisar", "que ya estaba"),
                                ("registros", "tienda,90", "tienda,19", "con 19 días"), ("registros", "tienda,90", "tienda,3 meses y 5 días", "un número solo")):
        con_cambio("carpeta", f"carpeta/{nombre}.csv", de, a, 1, dice)
    con_cambio("carpeta", "carpeta/registros.csv", "tienda,90", "tienda,20", dice="20 días alcanzan")
    con_cambio("carpeta", "carpeta/registros.csv", "dias", "días")
    for nombre, v, dice in (("s1_quien", "Iván", "s1_quien"), ("s1_quien", "Marta", "s1_quien"), ("s1_quien", "", "s1_quien"), ("s1_telefono", "555-0111", "s1_telefono"), ("s1_telefono", "", "s1_telefono"), ("s2_quien", "Marta", "s2_quien"), ("s2_archivo_del_10", "no", "s2_archivo_del_10")):
        campo("situaciones", nombre, v, 1, dice)
    for de, a, dice in ((",decision,Hacer", ",charla,Hacer", "el tipo es"), (",pregunta,", ",hecho,", "falta una entrada de tipo pregunta"), ("2027-11-22T15:00:00Z", "15:00", "las horas van así"), ("2027-11-22T15:05:00Z", "2027-11-22T14:05:00Z", "antes de que pasara"),
                        ("Cada una cambia un renglón distinto y su prueba falla hoy", "", "lleva su motivo"), ("\n2,", "\n5,", "tiene el número «5»")):
        con_cambio("cierre", "bitacora.csv", de, a, 1, dice)
    campo("cierre", "no_se_sabe", "nada", 1, "no_se_sabe")


sin_en = lambda b: b.replace("preparar.py en", "preparar.py")
for archivo in ("practica",):
    comprobar(f"{archivo}: los comandos no son los mismos en inglés", bloques(f"{archivo}.md", "sh") == [sin_en(b) for b in bloques(f"{archivo}.en.md", "sh")])
for nombre in ("linea-de-tiempo.csv", *(n for n in ARCHIVOS if n.startswith("carpeta/"))):
    es, en = (list(csv.reader(io.StringIO((copia / "textos" / con(nombre, lengua)).read_text(encoding="utf-8")))) for lengua in ("es", "en"))
    fijas = 3 if nombre.startswith("linea") else 1
    comprobar(f"{nombre}: las filas no son las mismas en inglés", es[0] == en[0] and [f[:fijas] for f in es] == [f[:fijas] for f in en] and {len(f) for f in es + en} == {len(es[0])})
shutil.rmtree(trabajo, ignore_errors=True)
correr("revisar.py", codigo=1, dice="No encuentro")
for lengua in ("en", "es"):
    shutil.rmtree(trabajo, ignore_errors=True)
    correr("preparar.py", *(["en"] if lengua == "en" else []))
    correr("revisar.py", codigo=1)
    publicado(lengua)
    entrega_distinta(lengua)
formas()
pruebas()
resuelto()
r = subprocess.run(["bash", "check.sh"], capture_output=True, text=True, encoding="utf-8", cwd=copia, env=entorno, timeout=30)
comprobar(f"check.sh\n{r.stdout}{r.stderr}", r.returncode == 0 and "No falta nada." in r.stdout)
shutil.rmtree(trabajo)
print(f"{hechas} comprobaciones.")
