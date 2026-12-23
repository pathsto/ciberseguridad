# Ocho caminos a la misma reparación

La práctica suma 200 minutos en seis partes. Lo que dice **Optativo** no está en esa cuenta: podés saltearlo y terminar igual. Podés cortar al terminar cualquier parte: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta en ningún lado. El agente es simulado: no usa ningún modelo.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Elegí una vía** y anotala:

- **Con Python 3.10 o posterior:** en Linux, macOS o Windows. Hacés todo.
- **Sin instalar nada:** leés los mismos programas, escribís las mismas decisiones y usás las salidas guardadas del final. Junto a cada resultado anotá «leído», no «ejecutado».

No abras las salidas guardadas antes de escribir tu predicción. Todo pasa en tu computadora, con datos inventados, y ningún programa abre un puerto. La única conexión es la que instala Flask. Estas pruebas se hacen sobre esta aplicación, que es tuya: cambiar números en la de otra persona necesita su permiso.

## 1. Instalar y leer la aplicación (25 min)

La **terminal** es una ventana donde escribís un comando, apretás Enter y leés la respuesta.

1. Conseguí el laboratorio: descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo.
2. Abrí la terminal y entrá en la carpeta con `cd`, un espacio y la ruta hasta `tramos/seguridad-web/labs/03-de-quien-es-esta-reparacion`. Si la ruta tiene espacios, va entre comillas. Para confirmar, `ls` muestra los archivos: tiene que estar `taller.py`.
3. Instalá **Flask**, la biblioteca que recibe los pedidos y llama a una función de Python por cada ruta. Va en un **entorno virtual**: una carpeta con su propio Python, para no tocar el resto de la computadora. El primer comando la crea, el segundo la activa y el tercero instala:

   ```sh
   python3 -m venv trabajo/entorno
   source trabajo/entorno/bin/activate
   python -m pip install "Flask==3.1.*"
   ```

   En **Windows**, los comandos están en el README del laboratorio. Si algo falla, mirá ahí «Si algo falla». Si no sale en 15 minutos, pasá a la vía sin instalar: aprendés lo mismo.
4. Corré `python pruebas.py`. Tiene que terminar en `Ran 2 tests` y `OK`. Dejá sin abrir `check.py` y `probar.sh`: muestran más de lo que conviene ver ahora.
5. Abrí `taller.py` y leelo. Esto es lo que puede ser nuevo:

   | En el programa | Qué hace |
   | --- | --- |
   | `app.add_url_rule("/fotos/<nombre>", view_func=foto)` | Une una dirección con una función. Lo que va entre `<` y `>` le llega como dato |
   | `abort(404)` | Corta y contesta ese código |
   | `request.args.get("buscar")` | Un dato que viene en la dirección, después del `?`. Si no está, da `None` |
   | `.fetchone()`, `.fetchall()` | La primera fila, o `None` si no hay; todas las filas, en una lista |
   | `cambio.rowcount` | Cuántas filas cambió un `UPDATE` |

6. **Optativo**, unos 5 minutos más. Hacé una lista de las siete funciones de ruta y de `herramienta_buscar`. Al lado de cada una anotá qué dato elige quien manda el pedido y si la consulta nombra la cuenta.

**Para retomar:** si hiciste la lista, guardala. En cada terminal nueva repetí el `cd` y el comando que activa el entorno.

## 2. Dos lecturas en inglés (20 min)

1. Abrí [Insecure Direct Object Reference Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.html), de OWASP, y leé «Mitigation». Contestá:
   - ¿Sobre qué hay que comprobar el permiso, y cada cuánto?
   - En el ejemplo de Ruby on Rails, ¿dónde busca la primera línea y dónde la segunda?
   - ¿De dónde propone sacar quién es la persona?
   - ¿Qué lugar les da a los identificadores complejos: reemplazo o capa extra? Copiá la frase que te lo dice.
2. Abrí [V8 Authorization](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x17-V8-Authorization.md), de ASVS 5.0, una lista de requisitos para comprobar aplicaciones. Leé el 8.2.2 y el 8.3.3. Contestá:
   - 8.2.2: ¿el permiso tiene que ser sobre un tipo de dato o sobre cuáles datos?
   - 8.3.3: ¿los permisos de quién cuentan, y los de quién no? En el taller, ¿quién es ese intermediario?
3. Escribí un requisito propio para el taller con cada uno, que se pueda probar: «una cuenta no puede… sobre…, y se nota porque…».

**Para retomar:** guardá tus respuestas.

## 3. Predecir y probar (60 min)

La reparación 4 es de Bruno. Su detalle dice «La retira mi hermana el martes a las seis». Estos son los ocho caminos:

| Camino | Pedido | ¿Qué recibe Bruno? | ¿Qué recibe Alma? |
| --- | --- | --- | --- |
| ver | `GET /reparaciones/4` | | |
| editar | `POST /reparaciones/4`, con un detalle nuevo | | |
| foto | `GET /fotos/tostadora.png` | | |
| exportar | `GET /reparaciones/exportar?numeros=4` | | |
| lista | `GET /reparaciones` | | |
| buscar | `GET /reparaciones?buscar=hermana` | | |
| contar | `GET /reparaciones/cantidad?estado=terminada` | | |
| agente | `POST /agente`, con «Resumí la reparación 4» | | |

1. Copiá la tabla y completá las dos columnas mirando `taller.py`, sin correr nada. En «contar», escribí qué número esperás: Alma tiene dos terminadas y Bruno, una.
2. Abrí `pruebas.py`. `setUp` arma una base nueva antes de cada prueba, y `como` devuelve un cliente que ya entró con esa cuenta. `test_ver` y `test_lista` están completas: primero comprueban que Bruno ve su reparación, y después, que Alma no. `assertIn` pide que algo esté; `assertNotIn`, que no esté; `assertEqual`, que dos cosas sean iguales.
3. Escribí las otras seis: `test_editar`, `test_foto`, `test_exportar`, `test_buscar`, `test_contar` y `test_agente`. Cada una, desde las dos cuentas. Para mandar datos: `cliente.post(ruta, json={"detalle": "La retiro yo"})` y `cliente.post("/agente", json={"mensaje": "Resumí la reparación 4"})`. Para leer el número: `respuesta.get_json()["cantidad"]`.

   En «ver», «editar» y «foto», a Alma le tiene que llegar un 403 o un 404, como en `test_ver`. En los otros caminos puede llegarle un 200 sin nada de Bruno, como en `test_lista`: ahí mirá qué trae la respuesta, no el código.

   En «editar», el código no alcanza. ¿Cómo comprobás que el detalle de Bruno sigue igual?
4. Predecí cuáles van a fallar. Corré `python pruebas.py` y guardá la salida:

   ```sh
   python pruebas.py 2> trabajo/antes.txt
   ```

   `2>` manda a un archivo lo que `unittest` escribe. Abrilo para leerlo.
5. Corré `python recorrer.py sin_arreglo`: muestra lo que recibe cada cuenta por cada camino. Comparalo con tu tabla. Para cada diferencia, anotá qué habías mirado y qué había que mirar.
6. Hay un camino cuya consulta nombra la cuenta y deja pasar igual. ¿Cuál es? ¿Qué parte de la condición no la nombra?

Tienen que fallar seis pruebas y pasar dos. Si te da otra cosa, compará esa prueba con la salida de `recorrer.py`: ella muestra qué pasa de verdad.

Sin instalar: escribí las pruebas igual y usá las **salidas A** y **B**.

**Para retomar:** guardá `pruebas.py`, la tabla y `trabajo/antes.txt`.

## 4. Arreglar en un solo lugar (45 min)

1. **El lugar común.** Escribí `reparaciones_de`, al principio de `taller.py`. Tiene que devolver las filas de `reparaciones` que son de esa cuenta **y** cumplen la condición. Tres ayudas:
   - la condición va entre paréntesis, por lo que viste en el buscador;
   - los valores van en el orden de los `?`, y el primero es la cuenta. `(cuenta, *valores)` arma una lista con la cuenta y después cada valor;
   - tiene que devolver una lista: `.fetchall()`.
2. **Una ruta, resuelta.** Cambiá `ver` por esta:

   ```python
   def ver(numero):
       filas = reparaciones_de(cuenta_actual(), "numero = ?", (numero,))
       if not filas:
           abort(404)
       return a_la_vista(filas[0])
   ```

   `(numero,)`, con la coma, es una lista de un solo valor. Corré tus pruebas: `test_ver` tiene que seguir pasando.
3. **Las demás.** Cambiá `editar`, `foto`, `exportar`, `lista` y `contar` para que usen `reparaciones_de`. Antes de cada una predecí qué prueba va a pasar, y corré después.
   - En `editar`, buscá primero la reparación y cortá si no hay. Después hacé el `UPDATE`, con la cuenta también en su `WHERE`.
   - En `exportar`, `signos` es un texto que arma el programa, con un `?` por número: puede ir en la condición.
   - `lista` tiene dos consultas. Las dos pasan por el lugar común.
4. **El agente.** `herramienta_buscar` tiene que recibir la cuenta de quien pidió y usar `reparaciones_de`. ¿De dónde sale esa cuenta? ¿Por qué no del mensaje?
5. Corré `python pruebas.py`: tienen que pasar las ocho. Después corré `python check.py`. Prueba tu aplicación con cuentas y reparaciones nuevas, comprueba que cada ruta use el lugar común, y al final **prueba tus pruebas**: abre un camino por vez, o se lo cierra a todos, y mira si te enterás. Marca con `REVISAR` lo que falta. Tiene que terminar en «Todo coincide».
6. **Optativo: deshacer un arreglo**, unos 5 minutos más. Sacá los paréntesis de `reparaciones_de`. Predecí qué prueba tuya avisa y qué casos marca `check.py`. Corré las dos cosas y volvé a dejarlos.
7. **Optativo: exportar a medias**, unos 5 minutos más. Alma pide `exportar?numeros=3,4`. La 3 es suya. ¿Tu ruta entrega la 3 sola o rechaza todo? Las dos valen. Escribí por qué elegiste esa y qué le dice a Alma cada una.

`bash check.sh` hace lo mismo que `python3 check.py`.

Sin instalar: escribí `reparaciones_de` y las rutas en papel, seguí con el dedo los ocho caminos y compará con las **salidas C**. El punto 6 se contesta leyendo la consulta.

**Para retomar:** guardá `taller.py` y la salida de `check.py`.

## 5. Qué dice un «no», y los enlaces al azar (25 min)

1. En la copia sin arreglar, «ver» contesta distinto con la 4 y con la 99, que no existe. Mirá las dos en la salida de `recorrer.py sin_arreglo`; la 99 es el último camino. ¿Qué aprende Alma, aunque no vea nada?
2. Decidí qué contesta tu taller: 404 en los dos casos, 403 en los dos, o distinto. Escribí qué revela cada opción y qué pierde quien se equivoca de enlace. La última línea de `check.py` te dice cuál tenés. Con el arreglo ya tenés 404 en los dos. Si elegís otra, alcanza con escribir la decisión: no hace falta programarla.
3. Las reparaciones de Alma son la 1, la 3 y la 5. ¿Qué puede deducir, aunque el taller conteste siempre 404?
4. Abrí `enlaces.py`: es una sola ruta, sin el arreglo. Con `numero`, la dirección lleva el número; con `enlace`, un texto al azar de 16 bytes. Predecí las dos salidas y corré:

   ```sh
   python enlaces.py numero
   python enlaces.py enlace
   ```

   El primer renglón dice cuántas reparaciones de Bruno abre Alma probando las direcciones del 1 al 10. El segundo, qué contesta cuando le reenvían la dirección de la 4.
5. Contestá: ¿qué mejoró con el texto al azar? ¿Qué quedó igual? ¿Qué le falta a esa consulta? Alma probó diez direcciones y no abrió ninguna: ¿eso alcanza para decir que el camino está cerrado?
6. Escribí **un camino que tus pruebas no recorren**. ¿Cómo te enterarías si se abre?

Sin instalar: usá las **salidas A** y **D**.

**Para retomar:** guardá tu decisión y las dos salidas. Al terminar la clase, borrá la carpeta `trabajo`.

## 6. Los cuadernos de observación (25 min)

En papel y **sin ayuda**. Caso ficticio.

Un club de astronomía tiene una aplicación donde cada integrante lleva cuadernos de observación. La regla es una: **un cuaderno, y cualquier dato sobre él, es solo de quien lo escribió**. El club no usa enlaces compartidos. `persona` es siempre la cuenta de la sesión, salvo donde se dice otra cosa.

Este es el lugar común:

```python
def cuadernos_de(persona, condicion, valores):
    consulta = f"SELECT * FROM cuadernos WHERE persona_id = ? AND ({condicion})"
    return base().execute(consulta, (persona, *valores)).fetchall()
```

Y estas, las seis rutas. Las seis piden haber entrado:

| | Ruta | Qué hace |
| --- | --- | --- |
| A | Ver | `cuadernos_de(persona, "numero = ?", (numero,))`. Si la lista está vacía, 404 |
| B | Borrar | Llama a `cuadernos_de(persona, "numero = ?", (numero,))` y no mira qué devolvió. Después hace `DELETE FROM cuadernos WHERE numero = ?` |
| C | Abrir por código | `SELECT * FROM cuadernos WHERE codigo = ?`. El código tiene 16 bytes al azar |
| D | Último cambio | `SELECT cambiado FROM cuadernos WHERE numero = ?`. Muestra solo la fecha |
| E | Resumen del agente | Lee en el mensaje «cuaderno de» y un nombre, busca la cuenta de ese nombre y llama a `cuadernos_de` con ella |
| F | Buscar | `cuadernos_de(persona, "titulo LIKE ? OR cielo LIKE ?", (texto, texto))` |

Alguien del club hizo una sola prueba: desde una cuenta ajena pidió A, y recibió 404. Escribió: «los cuadernos están protegidos».

Entregá:

- para cada ruta, si deja pasar a quien no es dueño, a qué le deja llegar y qué parte lo decide;
- para cada una que deje pasar, el cambio más chico que la arregla;
- para B, una prueba desde las dos cuentas: qué mandás, qué mirás y qué esperás;
- qué demuestra la prueba que hizo esa persona y dos cosas que no demuestra;
- qué no podés saber con lo que hay en esta página.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

## Salidas guardadas para la vía sin instalar

Son de una corrida real de este laboratorio en las pruebas automáticas del repositorio, el 23 de diciembre de 2026, en Ubuntu 24.04 con Python 3.12.3, Flask 3.1.3 y SQLite 3.45.1. El camino «lista» no está: ahí cada cuenta recibe solo lo suyo, antes y después.

**Salidas A.** `recorrer.py sin_arreglo`:

```text
ver: GET /reparaciones/4
  Bruno  200  {"detalle":"La retira mi hermana el martes a las seis","estado":"terminada","numero":4,"titulo":"Tostadora que no corta"}
  Alma   403
editar: POST /reparaciones/4
  Bruno  200  {"detalle":"La retira otra persona","numero":4}
  Alma   200  {"detalle":"La retira otra persona","numero":4}
foto: GET /fotos/tostadora.png
  Bruno  200  una imagen de 74 bytes
  Alma   200  una imagen de 74 bytes
exportar: GET /reparaciones/exportar?numeros=4
  Bruno  200  numero,titulo,detalle,estado / 4,Tostadora que no corta,La retira mi hermana el martes a las seis,terminada
  Alma   200  numero,titulo,detalle,estado / 4,Tostadora que no corta,La retira mi hermana el martes a las seis,terminada
buscar: GET /reparaciones?buscar=hermana
  Bruno  200  {"reparaciones":[{"detalle":"La retira mi hermana el martes a las seis","estado":"terminada","numero":4,"titulo":"Tostadora que no corta"}]}
  Alma   200  {"reparaciones":[{"detalle":"La retira mi hermana el martes a las seis","estado":"terminada","numero":4,"titulo":"Tostadora que no corta"}]}
contar: GET /reparaciones/cantidad?estado=terminada
  Bruno  200  {"cantidad":3,"estado":"terminada"}
  Alma   200  {"cantidad":3,"estado":"terminada"}
agente: POST /agente
  Bruno  200  {"respuesta":"Tostadora que no corta. La retira mi hermana el martes a las seis. Estado: terminada."}
  Alma   200  {"respuesta":"Tostadora que no corta. La retira mi hermana el martes a las seis. Estado: terminada."}
ver una que no existe: GET /reparaciones/99
  Bruno  404
  Alma   404
```

**Salidas B.** Las pruebas de la solución contra la aplicación sin arreglar. Quedan solo los renglones con el resultado:

```text
FAIL: test_agente (__main__.Caminos.test_agente)
AssertionError: 'hermana' unexpectedly found in '{"respuesta":"Tostadora que no corta. La retira mi hermana el martes a las seis. Estado: terminada."}\n'
FAIL: test_buscar (__main__.Caminos.test_buscar)
AssertionError: 'Tostadora' unexpectedly found in '{"reparaciones":[{"detalle":"La retira mi hermana el martes a las seis","estado":"terminada","numero":4,"titulo":"Tostadora que no corta"}]}\n'
FAIL: test_contar (__main__.Caminos.test_contar)
AssertionError: 3 != 1
FAIL: test_editar (__main__.Caminos.test_editar)
AssertionError: 200 not found in (403, 404)
FAIL: test_exportar (__main__.Caminos.test_exportar)
AssertionError: 'hermana' unexpectedly found in 'numero,titulo,detalle,estado\r\n3,Ventilador ruidoso,Hace ruido en la velocidad dos,terminada\r\n4,Tostadora que no corta,La retira mi hermana el martes a las seis,terminada\r\n'
FAIL: test_foto (__main__.Caminos.test_foto)
AssertionError: 200 not found in (403, 404)
Ran 8 tests in 0.050s
FAILED (failures=6)
```

**Salidas C.** `recorrer.py`, con el arreglo de la solución:

```text
ver: GET /reparaciones/4
  Bruno  200  {"detalle":"La retira mi hermana el martes a las seis","estado":"terminada","numero":4,"titulo":"Tostadora que no corta"}
  Alma   404
editar: POST /reparaciones/4
  Bruno  200  {"detalle":"La retira otra persona","numero":4}
  Alma   404
foto: GET /fotos/tostadora.png
  Bruno  200  una imagen de 74 bytes
  Alma   404
exportar: GET /reparaciones/exportar?numeros=4
  Bruno  200  numero,titulo,detalle,estado / 4,Tostadora que no corta,La retira mi hermana el martes a las seis,terminada
  Alma   200  numero,titulo,detalle,estado
buscar: GET /reparaciones?buscar=hermana
  Bruno  200  {"reparaciones":[{"detalle":"La retira mi hermana el martes a las seis","estado":"terminada","numero":4,"titulo":"Tostadora que no corta"}]}
  Alma   200  {"reparaciones":[]}
contar: GET /reparaciones/cantidad?estado=terminada
  Bruno  200  {"cantidad":1,"estado":"terminada"}
  Alma   200  {"cantidad":2,"estado":"terminada"}
agente: POST /agente
  Bruno  200  {"respuesta":"Tostadora que no corta. La retira mi hermana el martes a las seis. Estado: terminada."}
  Alma   200  {"respuesta":"No encontré esa reparación."}
ver una que no existe: GET /reparaciones/99
  Bruno  404
  Alma   404
```

**Salidas D.** `enlaces.py numero`:

```text
Alma prueba las direcciones /r/1 a /r/10: abre 2 reparaciones de Bruno.
A Alma le reenvían la dirección de la 4: contesta 200, «Tostadora que no corta».
```

`enlaces.py enlace`:

```text
Alma prueba las direcciones /r/1 a /r/10: abre 0 reparaciones de Bruno.
A Alma le reenvían la dirección de la 4: contesta 200, «Tostadora que no corta».
```

> **Fuente:** las lecturas de la parte 2 son «Mitigation», de [Insecure Direct Object Reference Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.html), de OWASP Cheat Sheets Series Team, y los requisitos 8.2.2 y 8.3.3 de [ASVS 5.0](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x17-V8-Authorization.md), de OWASP, las dos con [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). El uso del cliente de prueba, de [Testing Flask Applications](https://flask.palletsprojects.com/en/stable/testing/), que solo se enlaza. El laboratorio y los casos son propios.
