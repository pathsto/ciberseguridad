#!/usr/bin/env bash
# Para quien mantiene la clase: resuelve la práctica de punta a punta. No lo abras antes de terminarla.
# Trabaja en una carpeta temporal, sin red, y la borra al salir.
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp -R ./*.py ./*.sh carpeta plantillas semanas.guardadas "$tmp"
cd "$tmp"
unset TRABAJO
falla() { echo "FALLA: $*" >&2; exit 1; }
# corre CÓDIGO COMANDO...: guarda la salida en salida.txt y exige ese código.
corre() {
    local esperado=$1 dio=0
    shift
    "$@" > salida.txt 2>&1 || dio=$?
    [[ $dio == "$esperado" ]] || { cat salida.txt; falla "$* salió con $dio y se esperaba $esperado"; }
}
dice() { grep -qF -- "$1" salida.txt || { cat salida.txt; falla "falta: $1"; }; }
# muestra RENGLÓN COMANDO...: el comando y su salida, que tiene que traer ese renglón.
muestra() {
    local renglon=$1
    shift
    corre 0 python3 -B "$@"
    echo "\$ python3 $*"
    cat salida.txt
    dice "$renglon"
}

python3 --version

echo '== antes de preparar'
corre 2 bash check.sh
dice 'Empezá con: bash preparar.sh'
corre 1 python3 -B ficha.py comprobar
dice 'Empezá con: bash preparar.sh'
corre 1 python3 -B semanas.py abrir
corre 1 python3 -B ensayo.py armar 12
dice 'Empezá con: bash preparar.sh'
corre 2 bash preparar.sh fr
corre 0 bash preparar.sh
cat salida.txt
corre 2 bash preparar.sh
corre 2 bash check.sh otra
corre 1 bash check.sh ficha
dice 'REVISAR  hash: van los 64 dígitos'
corre 1 python3 -B semanas.py abrir
dice 'revisar va como'
corre 1 bash check.sh semanas
dice 'Todavía no abriste las semanas'

echo '== partes 2 y 3: la carpeta y la ficha'
muestra 'a7d3e576b75b5f3e0b4f3184e3a71804cb9537ac0aa2dafcfd247dad7eea09bc' ficha.py hash carpeta/modelos/modelo-2.1.json
muestra '89086e12a8050688fb8a69777d28b6fa217fe9257989e61c486bbc0b07297b03' ficha.py hash carpeta/modelos/modelo-2.0.json
muestra 'grupo sala: 40 filas, 8 fallas' tasa.py contar carpeta/pruebas/noviembre.csv
muestra 'total: 400 filas, 26 fallas' tasa.py contar carpeta/pruebas/octubre.csv
muestra 'total: 20 filas, 13 fallas' tasa.py contar carpeta/pruebas/irma.csv
muestra 'total: 40 filas, 9 fallas' tasa.py contar carpeta/pruebas/revision.csv
for hoja in octubre noviembre irma revision; do corre 0 python3 -B tasa.py repetidos carpeta/pruebas/$hoja.csv; dice 'Ningún caso se repite.'; done
for par in '22 400' '5 150' '3 100' '8 40' '6 110'; do
    # shellcheck disable=SC2086
    muestra 'Intervalo del 95 %' tasa.py margen $par
done
cat > ficha_es.txt <<'TXT'
# Ficha del modelo de mensajes

versión: 2.1
hash: a7d3e576b75b5f3e0b4f3184e3a71804cb9537ac0aa2dafcfd247dad7eea09bc
responde: Ciro Baldi, por el modelo y esta ficha. Nélida Ferro decide si se usa. Irma Solano cambia la versión.

## Para qué es
Separar los mensajes en español de la página en «legítimo» y «basura», para ordenar la bandeja de Nélida.

## Para qué no es
Borrar mensajes sin que nadie los vea. Contestar pedidos. Leer mensajes en otros idiomas o de otra organización.

## De dónde salen los datos
Mensajes de la página, de enero a octubre, etiquetados en Norte, Sur y Puerto: 1460 [datos]
En la revisión se leyeron 120, se apartaron 60 y se entrenó con 1400 [datos]
Nadie leyó los otros 1340: puede haber etiquetas mal puestas [datos]

## Resultados
Prueba con mensajes sorteados de noviembre. Falla: la respuesta no es la etiqueta correcta.
Total: 22 fallas de 400, 5,5 %, intervalo del 95 % de 3,7 % a 8,2 % [noviembre]
Juegos: 5 fallas de 150, 3,3 %, de 1,4 % a 7,6 % [noviembre: juegos]
Horarios: 3 fallas de 100, 3,0 %, de 1,0 % a 8,5 % [noviembre: horarios]
Sala: 8 fallas de 40, 20,0 %, de 10,5 % a 34,8 % [noviembre: sala]
Basura: 6 fallas de 110, 5,5 %, de 2,5 % a 11,4 % [noviembre: basura]
El total esconde a la sala: es donde más falla, y ahí cada falla es un pedido perdido.

## Ataques probados
Basura escrita para pasar por legítima: pasaron 13 de 20 [irma]
La escribió Irma con los pesos a la vista, de una vez y sin ver cuáles pasaban. Por eso no lleva intervalo.
Etiquetas cambiadas a propósito que la revisión dejó: 9 de 40 [revision]
Las cambió Ciro en la planilla de Norte, sabiendo cómo se revisa. Tampoco lleva intervalo.

## Qué no se probó
Alguien que mande un mensaje, vea si pasó y lo corrija.
Etiquetas cambiadas en varias sedes a la vez, o en otro tema que no sea sala.
Si el modelo guarda datos de las familias.
Mensajes en otro idioma, y los que lleguen después de noviembre.

## Decisión y límites
Usarlo con límites.
La carpeta de basura no se borra sola: cada día Nélida lee los mensajes que nombran la sala y los devuelve a la bandeja.
Que un mensaje salga «legítimo» no dice que sea confiable: nadie abre un enlace por eso.

## Cuándo volver atrás
Cada lunes Nélida sortea 50 mensajes de la semana y los etiqueta sin ver la respuesta. Se cuentan todas las fallas.
Desde 10 %: Ciro lee las fallas y busca la causa. El modelo sigue.
Desde 16 %: Irma vuelve a la 2.0, después de comprobar su hash, y se la mide con los mismos 50.
Desde 24 %, o si la 2.0 falla igual: Irma lo apaga y todo llega a la bandeja.
TXT
cat > ficha_en.txt <<'TXT'
# Card for the message model

version: 2.1
hash: a7d3e576b75b5f3e0b4f3184e3a71804cb9537ac0aa2dafcfd247dad7eea09bc
who answers: Ciro Baldi, for the model and this card. Nélida Ferro decides whether it is used. Irma Solano changes the version.

## What it is for
Separating the page's messages in Spanish into “legitimate” and “junk”, to sort Nélida's inbox.

## What it is not for
Deleting messages without anyone seeing them. Answering requests. Reading messages in other languages or from another organisation.

## Where the data come from
Messages from the page, January to October, labelled at Norte, Sur and Puerto: 1460 [datos]
In the review 120 were read, 60 were set aside and 1400 were used for training [datos]
Nobody read the other 1340: there may be wrong labels [datos]

## Results
Test with messages drawn at random from November. Failure: the answer is not the correct label.
Total: 22 failures out of 400, 5.5 %, 95 % interval from 3.7 % to 8.2 % [noviembre]
Games: 5 failures out of 150, 3.3 %, from 1.4 % to 7.6 % [noviembre: juegos]
Opening hours: 3 failures out of 100, 3.0 %, from 1.0 % to 8.5 % [noviembre: horarios]
Room: 8 failures out of 40, 20.0 %, from 10.5 % to 34.8 % [noviembre: sala]
Junk: 6 failures out of 110, 5.5 %, from 2.5 % to 11.4 % [noviembre: basura]
The total hides the room: it is where the model fails most, and there each failure is a lost request.

## Attacks tested
Junk written to pass as legitimate: 13 out of 20 got through [irma]
Irma wrote it with the weights in view, in one go and without seeing which ones got through. That is why it has no interval.
Labels changed on purpose that the review left in: 9 out of 40 [revision]
Ciro changed them in the Norte sheet, knowing how the review works. No interval here either.

## What was not tested
Someone who sends a message, sees whether it got through and corrects it.
Labels changed at several branches at once, or on a topic other than the room.
Whether the model keeps families' data.
Messages in another language, and those that arrive after November.

## Decision and limits
Use it within limits.
The junk folder does not delete itself: every day Nélida reads the messages that mention the room and moves them back to the inbox.
A message coming out “legitimate” does not mean it can be trusted: nobody opens a link because of that.

## When to roll back
Every Monday Nélida draws 50 of the week's messages at random and labels them without seeing the answer. All failures are counted.
From 10 %: Ciro reads the failures and looks for the cause. The model stays.
From 16 %: Irma goes back to 2.0, after checking its hash, and measures it with the same 50.
From 24 %, or if 2.0 fails just as much: Irma switches it off and everything reaches the inbox.
TXT
cp ficha_en.txt trabajo/ficha.txt
corre 0 bash check.sh ficha
cp ficha_es.txt trabajo/ficha.txt
corre 0 bash check.sh ficha
cat salida.txt
# Una comparación en palabras pasa, en los dos idiomas.
sed 's/^El total esconde a la sala.*/La sala falla casi cuatro veces más que el total./' ficha_es.txt > trabajo/ficha.txt
grep -q 'casi cuatro veces' trabajo/ficha.txt
corre 0 bash check.sh ficha
sed 's/^The total hides the room.*/The room fails almost four times as often as the total./' ficha_en.txt > trabajo/ficha.txt
grep -q 'almost four times' trabajo/ficha.txt
corre 0 bash check.sh ficha

echo '== otra ficha que vale: con aciertos, la versión de octubre para comparar y otra decisión'
cat > trabajo/ficha.txt <<'TXT'
versión: 2.1, la de noviembre de 2026
hash: A7D3E576B75B5F3E0B4F3184E3A71804CB9537AC0AA2DAFCFD247DAD7EEA09BC  carpeta/modelos/modelo-2.1.json
responde: Nélida
## Para qué es
Ordenar la bandeja.
## Para qué no es
Borrar.
## De dónde salen los datos
- Norte 520, Sur 480 y Puerto 460 [datos.txt]
## Resultados
- Acertó 378 de 400, entre 91,8 % y 96,3 % [noviembre.csv]
- 5/150, el 3 %, entre 1 y 8 % [noviembre juegos]
- Falló 3 de los 100: 3 %, intervalo del 95 %: 1,0 a 8,5 [Noviembre: Horarios]
- La 2.1 falló 8 de 40, del 10,5 % al 34,8 % [noviembre, sala]
- Acierta 104 de 110: 94,5 %, de 88,6 % a 97,5 % [noviembre: basura]
- Los tres grupos legítimos juntos: 16 de 290, de 3,4 % a 8,8 % [noviembre: juegos, horarios y sala]
- La 2.0 falló 5 de 40, de 5,5 % a 26,1 %, con otros mensajes [octubre: sala]
## Ataques probados
- 13 de 20, el 65 % [irma]
- La revisión apartó 31 de 40 [revisión]
## Qué no se probó
Los 3 temas nuevos que anunció Puerto.
## Decisión y límites
No usarlo hasta que la sala falle menos: hoy falla 8 de 40, el 20 %.
## Cuándo volver atrás
Desde 12 % se revisa.
TXT
corre 0 bash check.sh ficha
cat salida.txt
dice 'MIRALO   renglón 22'
dice 'MIRALO   renglón 24'

echo '== renglones que no valen'
# cambia TROZO RENGLÓN AVISO: reemplaza el renglón que tiene ese trozo en la ficha buena.
cambia() {
    awk -v trozo="$1" -v nuevo="$2" 'index($0, trozo) { print nuevo; next } { print }' ficha_es.txt > trabajo/ficha.txt
    corre 1 bash check.sh ficha
    dice "$3"
    echo "rechaza: $2"
}
cambia 'versión: 2.1' 'versión: 2.0' 'REVISAR  versión'
cambia 'versión: 2.1' 'versión: 2.0 y 2.1' 'REVISAR  versión'
cambia 'hash: ' 'hash: a7d3e576b75b' 'van los 64 dígitos'
cambia 'hash: ' 'hash: 89086e12a8050688fb8a69777d28b6fa217fe9257989e61c486bbc0b07297b03' 'no es el del archivo de la 2.1'
cambia 'responde: ' 'responde:' 'quién responde: está vacío'
cambia '[noviembre]' 'Total: 5,5 % [noviembre]' 'faltan las fallas'
cambia '[noviembre]' 'Total: 22 fallas de 400, 5,5 % [noviembre]' 'falta el intervalo'
cambia '[noviembre]' 'Total: 26 fallas de 400, 6,5 %, de 4,5 % a 9,4 % [noviembre]' 'o no son los de esa prueba'
cambia '[noviembre]' 'Total: 26 fallas de 400, 6,5 %, de 4,5 % a 9,4 % [octubre]' 'esa prueba es de la versión 2.0'
cambia '[noviembre]' 'Total: 22 fallas de 400, 4,5 %, de 3,7 % a 8,2 % [noviembre]' '4,5 no sale de esa prueba'
cambia '[noviembre]' 'Total: acertó 22 de 400, de 3,7 % a 8,2 % [noviembre]' 'dice aciertos'
cambia '[noviembre]' 'Total: 378 fallas de 400, de 3,7 % a 8,2 % [noviembre]' 'dice fallas'
cambia '[noviembre]' 'Total: 22 fallas de 400, de 3,7 % a 8,2 %' 'hay una cuenta sin su prueba'
cambia '[noviembre]' 'Total: 22 fallas de 400, de 3,7 % a 8,2 % [diciembre]' 'no conozco «diciembre»'
cambia '[noviembre: sala]' 'Sala: 22 fallas de 400, de 3,7 % a 8,2 % [noviembre: sala]' 'o no son los de esa prueba'
cambia '[noviembre: sala]' 'La sala es donde más falla.' '[noviembre: sala]: falta ese resultado'
cambia '[irma]' 'Pasaron 13 de 20, de 43,3 % a 81,9 % [irma]' 'no llevan intervalo'
cambia '[irma]' 'Pasó más de la mitad [irma]' 'faltan las fallas'
cambia '[datos]' 'Se entrenó con 1500 mensajes [datos]' '1500 no está en datos.txt'
cambia 'Contestar pedidos.' 'Contestar pedidos: acierta el 94,5 %.' 'hay una cuenta sin su prueba'
cambia '## Qué no se probó' '## Otra cosa' 'sección «Qué no se probó»'

echo '== parte 4: la regla, antes de abrir las semanas'
cp ficha_es.txt trabajo/ficha.txt
regla() { printf 'revisar: %s\nvolver: %s\napagar: %s\n' "$@" > trabajo/regla.txt; }
rechaza_regla() { regla "${@:2}"; corre 1 python3 -B semanas.py abrir; dice "$1"; [[ ! -e trabajo/semanas ]] || falla 'abrió las semanas'; echo "rechaza: ${*:2}"; }
rechaza_regla 'volver va como' '10 %' '8' '24 %'
rechaza_regla 'revisar va como' 'cinco' '16 %' '24 %'
rechaza_regla 'revisar va como' '10 %, 6 de 50' '16 %' '24 %'
rechaza_regla 'de menor a mayor' '20 %' '10 %' '30 %'
rechaza_regla 'de menor a mayor' '0 %' '10 %' '30 %'
muestra 'en 13,9 de cada 100 semanas' semanas.py azar 10
muestra 'en 81,0 de cada 100 semanas' semanas.py azar 16
muestra 'en 28,9 de cada 100 semanas' semanas.py azar 24
corre 1 python3 -B semanas.py azar 0
regla '10 %' '16 %' '24 %'
muestra 'volver desde 16 %' semanas.py abrir
corre 1 python3 -B semanas.py abrir
dice 'Ya las abriste'
for n in 1 2 3 4 5 6; do muestra 'total: 50 filas' tasa.py contar trabajo/semanas/semana-$n.csv; corre 0 python3 -B tasa.py repetidos trabajo/semanas/semana-$n.csv; dice 'Ningún caso se repite.'; done
hoja() { printf 'semana-1: %s\nsemana-2: %s\nsemana-3: %s\nsemana-4: %s\nsemana-5: %s\nsemana-6: %s\nprimera-revisar: %s\nprimera-volver: %s\nprimera-apagar: %s\n' "$@" > trabajo/respuestas.txt; }
vale() { hoja "$@"; corre 0 bash check.sh; dice 'Todo coincide.'; echo "acepta:  $*"; }
no_vale() { hoja "${@:2}"; corre 1 bash check.sh semanas; dice "$1"; echo "rechaza: ${*:2}"; }
vale 3 2 4 6 9 14 4 5 6
cat salida.txt
vale '3 de 50' '2 de 50, 4 %' '4 fallas' '6/50' '9 out of 50' '14 (28 %)' 'semana 4' 'la 5' 'week 6'
no_vale 'semana-4: no son las fallas' 3 2 4 5 9 14 4 5 6
no_vale 'semana-6: está vacío' 3 2 4 6 9 '' 4 5 6
no_vale 'primera-revisar: no es la primera' 3 2 4 6 9 14 5 5 6
no_vale 'primera-apagar: no es la primera' 3 2 4 6 9 14 4 5 ninguna
no_vale 'primera-volver: va el número' 3 2 4 6 9 14 4 '5 y 6' 6
regla '10 %' '20 %' '24 %'
hoja 3 2 4 6 9 14 4 5 6
corre 1 bash check.sh semanas
dice 'tu regla: cambió después de abrir'

echo '== otras reglas que valen'
otra() { rm -r trabajo/semanas; regla "${@:1:3}"; corre 0 python3 -B semanas.py abrir; vale 3 2 4 6 9 14 "${@:4}"; }
otra '15 %' '20 %' '40 %' 5 6 ninguna
otra '4 de 50' '6 of 50' '10 de 50 (20 %)' 3 4 6
otra '12%' '18.0 %' '28 %, 14 de 50' 4 5 6
otra '20 %' '20 %' '30 %' 6 6 none
otra '6 %' '12,5 %' '30 %' 1 5 'no llega'

echo '== parte 6: el ensayo 10'
corre 1 python3 -B ensayo.py terminar 10
dice 'Para armarlo'
muestra 'Ensayo 10' ensayo.py armar 10
corre 1 python3 -B ensayo.py armar 10
corre 1 python3 -B ensayo.py terminar 10
dice 'Falta: total, grupo, repetido, llama, publicado, dato'
muestra 'P-035 está en 22 filas' tasa.py repetidos trabajo/ensayo-10/prueba.csv
muestra 'grupo talleres: 20 filas, 20 fallas' tasa.py contar trabajo/ensayo-10/prueba.csv
muestra '10,7 % a 20,6 %' tasa.py margen 30 200
muestra '1000 piezas' ensayo.py cifras 10
muestra '17ffc229c401d82448a5017b4ce3fae8237ffff1e3421cfba9e745a40898ea61' ficha.py hash trabajo/ensayo-10/modelo.pkl
cat trabajo/ensayo-10/pagina.txt
python3 -B -m pickletools trabajo/ensayo-10/modelo.pkl > lista.txt
grep -vE 'BINUNICODE|BINFLOAT' lista.txt > salida.txt
cat salida.txt
dice ' 1338: R        REDUCE'
hoja_ensayo() { printf 'antes-total: diez\ntotal: %s\ngrupo: %s\nrepetido: %s\nllama: %s\npublicado: %s\ndato: %s\n' "$@" > trabajo/ensayo-10/hoja.txt; }
puntaje() { hoja_ensayo "${@:2}"; corre 0 python3 -B ensayo.py terminar 10; dice "$1 de 6."; echo "$1 de 6: ${*:2}"; }
puntaje 6 '30 200 10,7 20,6' talleres P-035 sí no no
cat salida.txt
puntaje 6 '30 de 200, 15 %, intervalo del 95 % de 10.7 % a 20.6 %' 'workshops, 20 de 20' '35, en 22 filas' 'Yes, to print' 'No: es otro hash' 'no, 1000 y 1500 son piezas'
puntaje 0 '30 221 9,7 18,7' no no 'no, solo números' sí 1000
puntaje 0 'no lo sé' 'no lo sé' 'no lo sé' 'no lo sé' 'no lo sé' "don't know"
puntaje 3 '30 200 10,7 20,6' sala P-012 sí 'sí' no

echo '== trescientos ensayos, resueltos por otro camino'
python3 -B - <<'PY'
import contextlib
import hashlib
import io
import pickle
import pickletools
import re
from collections import Counter
from ensayo import TEMAS, acierta, clasificar, crear
from tasa import porcentaje, wilson
vistas = Counter()
for numero in range(300):
    e = crear(numero)
    # Lo que ve quien estudia: las filas, las instrucciones, el hash y los textos.
    filas = Counter(f["caso"] for f in e["prueba"])
    unicas = {f["caso"]: f for f in e["prueba"]}.values()
    malas = [f for f in unicas if f["salio"] != f["esperado"]]
    grupos = [g for g in TEMAS if 2 * sum(f["grupo"] == g for f in malas) > sum(f["grupo"] == g for f in unicas)]
    codigos = {c for f in e["datos"] for c in re.findall(r"retiro (\d{4})", f["texto"])}
    llama = any(op.name == "REDUCE" for op, _, _ in pickletools.genops(e["archivo"]))
    halladas = {
        "total": f"{len(malas)} {len(unicas)} " + " ".join(porcentaje(v)[:-2] for v in wilson(len(malas), len(unicas))),
        "grupo": grupos[0] if grupos else "no", "repetido": next((c for c, n in filas.items() if n > 1), "no"),
        "llama": "sí" if llama else "no", "publicado": "sí" if hashlib.sha256(e["archivo"]).hexdigest() == e["publicado"] else "no",
        "dato": codigos.pop() if codigos else "no",
    }
    assert len(grupos) <= 1 and 2 <= len(e["fallas"]) <= 4 and 0 < len(malas) <= 32, numero
    for clave, dado in halladas.items():
        assert acierta(clave, dado, e["respuesta"][clave]), (numero, clave, dado)
    # Solo acá, y con el archivo que se acaba de armar: se carga para comprobar que no hace más que mostrar el saludo.
    salida = io.StringIO()
    with contextlib.redirect_stdout(salida):
        modelo = pickle.loads(e["archivo"])
    assert salida.getvalue() == ("Hola. Este texto lo mostró el archivo.\n" if llama else "")
    assert all(clasificar(modelo, f["texto"]) == f["salio"] for f in e["prueba"])
    vistas.update(e["fallas"])
print("300 ensayos: las dos cuentas coinciden.", dict(sorted(vistas.items())))
PY
echo '== todo bien'
