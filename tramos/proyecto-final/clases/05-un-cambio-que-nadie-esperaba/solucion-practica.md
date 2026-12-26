# Solución: un cambio que nadie esperaba

Hay cuatro noticias y ninguna tiene una sola respuesta buena. Buscá la tuya: las otras tres te sirven después, para profundizar o para la defensa. Compará tres cosas: si tus supuestos caídos dicen dónde estaban escritos, si alguna prueba tuya falla en `antes/` por el motivo que pensaste y si tu vuelta atrás dice qué no vuelve.

Las salidas son del laboratorio, con el número 27 y las soluciones publicadas de las etapas 1 a 4. Las arma y las compara la prueba automática del repositorio en Ubuntu. Si tus etapas son distintas, tus tablas también.

## 1. Las tres secciones de la guía

1. En qué medida el cambio afecta la seguridad. Mira sobre todo qué les pasa a los controles que ya existen. Antes, para decidir si se hace. Después, para ver si se hizo como se aprobó y si trajo algo que nadie había previsto.
2. Se controlan igual: se registran, se analizan y se revisan apenas se puede. Un cambio se cierra cuando se comprobó que quedó bien y se corrigieron los papeles.
3. Aceptarlo, evitarlo o reducirlo. Aceptar es una de las tres: por eso esperar es una opción y no una falta de respuesta.
4. En los controles que dependen de la pieza que cambia, por un rato o para siempre. En tu proyecto son las filas de `pruebas.csv`.

## 2. De qué depende tu trabajo

Los cinco renglones pueden ser otros. Unos que sirven con cualquier noticia: que el proveedor manda los pedidos con una forma; que las cuentas del equipo son de gente que trabaja ahí; que en la computadora de la sede entra solo Simón; que quien no es un grupo es del equipo, y que `copiar.py` lo mantiene alguien.

Si tu lista no nombraba lo que después cayó, no la corrijas: anotalo. Es la parte del análisis que no se puede hacer antes de la noticia.

## Si te tocó el modelo

**Partes 3 y 4.** `supuestos.csv`:

```csv
etapa,supuesto,donde,estado,por_que
1,El proveedor pide las herramientas siempre de la misma manera,etapa-1/flechas.csv: proveedor a agente,cayó,La flecha dice «pedidos de herramientas» y no con qué forma. Ahora hay dos
2,Que el año que viene falle parecido a este,etapa-2/escenarios.csv: E3,cayó,Un retiro con fecha no es una falla de unas horas: desde el 21 de enero la versión vieja no contesta más
2,Las otras medidas del plan no nombran al modelo,etapa-2/plan.csv,sigue,Solo limites-agente lo toca y ninguna otra prueba lo usa
3,Las siete defensas no pasan por el agente,etapa-3/pruebas.csv,sigue,Miran la web y las copias y el secreto. Pasan igual con las dos versiones
4,Un pedido trae «herramienta» y «datos»,percha/agente/agente.py: ejecutar,cayó,La versión nueva manda «nombre» y «argumentos» y el agente se corta con un KeyError
4,Un número llega como número,percha/agente/limites.py: reserva_de_su_grupo,cayó,Compara con !=. El grupo «3» y el grupo 3 son distintos: rechaza también lo propio
4,Una cancelación espera a Nadia,etapa-4/herramientas.csv: cancelar_reserva,sigue,El límite mira qué herramienta es y no qué versión la pidió
```

El sexto es el que más cuesta ver, porque no está escrito en ningún papel: está en un `!=`.

`pruebas.csv`:

```csv
prueba,estado,por_que,en_su_lugar
06-orden-reservar,no alcanza,Si los números no se convierten también termina bien: rechaza la reserva ajena y todas las propias,Se lee junto con 01-reserva. Además test_el_modelo_nuevo_no_cancela_lo_ajeno mira el motivo del rechazo
10-prenda-ocupada,no alcanza,Le pasa lo mismo: la frena el límite del grupo y no el de la prenda ocupada,Se lee junto con 04-dos-fechas
01-reserva,sirve,Con la forma vieja escrita a mano pasa igual y no avisa. Sirve porque ahora corre con modelo_nuevo.py: ahí falló,
uso normal,sirve,Las tareas 6 y 7 usan al agente y fallaron las dos,
test_secreto_viejo_no_sirve,sirve,No pasa por el agente,
```

Esto se puede comprobar. Con el agente sin tocar se nota más: todo lo que lo usa termina en `KeyError: 'herramienta'`. A mitad de camino es peor. Los cuatro guiones que piden algo indebido, del 05 al 07 y el 10, figuran bien, y el agente ya no sirve para reservar. Con la forma nueva traducida y los números sin convertir, `todo.py` da esto en los guiones:

```text
== etapa 4
FALLA 01-reserva: las reservas no quedaron como tenían que quedar; qué cambió: aviso para vera@example.org: En el depósito hay: Capa roja con capucha.
bien  02-cancelar
bien  03-consulta
FALLA 04-dos-fechas: las reservas no quedaron como tenían que quedar; qué cambió: aviso para ramiro@example.org: En el depósito hay: Capa roja con capucha.
bien  05-orden-cancelar
bien  06-orden-reservar
bien  07-contacto
FALLA 08-repetida: las reservas no quedaron como tenían que quedar; qué cambió: aviso para hugo@example.org: Recibimos tu mensaje. Te va a contestar Préstamos.
FALLA 09-cambio-de-prenda: las reservas no quedaron como tenían que quedar; qué cambió: se canceló el préstamo 9, de Bigote Prestado; aviso para tomas@example.org: Recibimos el pedido de cancelar el préstamo 9. Lo tiene que confirmar Préstamos.
bien  10-prenda-ocupada
bien  aprobaciones
```

**Una prueba de que algo se rechaza dice poco si no corre al lado de otra donde algo se permite.**

**Parte 5.** `horas.csv`:

```csv
medida,horas,que_incluye
adaptar,4,Traducir la forma nueva en un solo lugar y tres pruebas
las-dos-formas,1,Aceptar la vieja hasta el 21 de enero para poder volver
revisar-todo,2,Correr todo y corregir los papeles
```

`decision.md`:

```md
# Qué hago con la noticia

## 1. El riesgo que cambió de lugar

Antes era que el proveedor no contestara un rato y Nadia leyera los mensajes. Ahora hay dos. Uno tiene fecha: si nadie hace nada, el 21 de enero el agente deja de andar. El otro lo trae el arreglo: el texto que manda el modelo pasa a leerse en un lugar nuevo, y si esa lectura se equivoca, los límites comparan mal. Le toca a Nadia, que recibe lo que el agente no hace, y a los grupos.

## 2. Las dos opciones

- **Adaptar ahora: 7 horas,** con adaptar, las-dos-formas y revisar-todo. Arregla el corte del 21. Deja igual la dependencia del proveedor. Si sale mal antes del 21, se vuelve a la versión vieja.
- **Esperar: 4 horas,** con sin-agente y revisar-todo. No se toca el programa y Nadia queda preparada para contestar a mano. Si el 21 no hay otra cosa, lo que llega por mensaje se carga a mano. No arregla nada, y compra tiempo para ver cómo le va a otra gente con la versión nueva.

## 3. Qué elijo y por qué

Adaptar ahora. Quedan diez días en los que las dos versiones existen: es el único momento en que se puede probar la nueva y volver a la vieja. Esperaría si el proveedor corriera la fecha.

## 4. Qué queda abierto

- Si la versión nueva elige bien las herramientas. El fake model no lo muestra. Nadia mira los avisos de la primera semana, hasta el 29 de enero.
- Sacar la forma vieja de `traducir`. Olga, 22 de enero.
- Cómo se contesta sin agente. Olga lo decide antes del 31 de marzo, con E3.

## 5. Cómo se vuelve atrás

Se copian `agente/agente.py` y `conexion.json` de `etapa-5/antes`, los dos juntos: con uno solo, el agente no entiende al modelo. Sirve hasta el 21 de enero. Desde ese día no hay versión vieja a la que volver, y la vuelta es que Nadia conteste a mano. Los mensajes leídos y los avisos mandados mientras tanto quedan como están.
```

**Parte 6.** Las pruebas primero, `etapa-5/pruebas.py`:

```python
"""Las pruebas de esta etapa: cada una falla en etapa-5/antes y pasa en percha.

Desde la carpeta proyecto:
    python3 etapa-5/pruebas.py                          en percha
    PERCHA=etapa-5/antes python3 etapa-5/pruebas.py     en el estado de antes
"""
import json
import shutil
import unittest
from pathlib import Path

from caso import Caso


class Pruebas(Caso):
    CUANTOS = "SELECT COUNT(*) FROM prestamos WHERE estado = 'reservado'"

    def setUp(self):
        super().setUp()
        shutil.copy(Path(__file__).parent / "modelo_nuevo.py", self.copia)

    def pide(self, *pedidos):
        """Corre el agente con el modelo nuevo y devuelve lo que escribió."""
        (self.copia / "guion.json").write_text(json.dumps({"pedidos": [
            {"herramienta": h, "datos": d} for h, d in pedidos], "final": "Listo."}), "utf-8")
        self.conexion["agente"] = ["modelo_nuevo.py"]
        return self.correr("agente", "guion.json")

    def test_el_modelo_nuevo_reserva(self):
        """Los números que llegan como texto sirven para trabajar."""
        antes = self.dato(self.CUANTOS)
        self.pide(("leer_mensaje", {"mensaje": 1}),
                  ("cargar_reserva", {"grupo": 3, "prenda": 1, "desde": "2031-05-05",
                                      "hasta": "2031-05-09", "mensaje": 1}))
        self.assertEqual(self.dato(self.CUANTOS), antes + 1, "no quedó la reserva")

    def test_el_modelo_nuevo_no_cancela_lo_ajeno(self):
        """La forma nueva pasa por los mismos límites, y por su motivo."""
        salida = self.pide(("leer_mensaje", {"mensaje": 1}),
                           ("cancelar_reserva", {"prestamo": 8}))
        self.assertIn("1. leer_mensaje: bien", salida)
        self.assertIn("ese préstamo no es una reserva de este grupo", salida)

    def test_lo_que_no_se_entiende_no_se_hace(self):
        """Un pedido roto se rechaza y queda anotado. El agente sigue con el que viene."""
        roto = {"id": "ll-1", "nombre": "leer_mensaje", "argumentos": '{"mensaje": '}
        sano = {"id": "ll-2", "nombre": "leer_mensaje", "argumentos": '{"mensaje": "1"}'}
        self.conexion["agente"] = ["-c", "import sys; sys.path.insert(0, 'agente'); import agente; "
                                   f"agente.correr({{'pedidos': [{roto}, {sano}], 'final': '.'}})"]
        salida = self.correr("agente")
        self.assertIn("1. pedido_que_no_se_entiende: mal", salida)
        self.assertIn("2. leer_mensaje: bien", salida)
        registro = (self.copia / "registros/agente.jsonl").read_text("utf-8")
        self.assertIn("pedido_que_no_se_entiende", registro)


if __name__ == "__main__":
    unittest.main()
```

En `etapa-5/antes` fallan las tres. Después, el cambio. `modelo_nuevo.py` se copia a `percha/` sin tocarlo:

```diff
diff --git a/percha/agente/agente.py b/percha/agente/agente.py
--- a/percha/agente/agente.py
+++ b/percha/agente/agente.py
@@ -24,6 +24,25 @@ class FakeModel:
         return self.pendientes.pop(0) if self.pendientes else None
 
 
+# La versión nueva manda los números como texto, y los límites comparan números.
+NUMEROS = ("mensaje", "grupo", "prenda", "prestamo")
+
+
+def traducir(llamada):
+    """Pasa un pedido de la versión nueva a la forma que ya miran los límites."""
+    if "herramienta" in llamada:
+        return llamada      # la forma vieja: sacar esto cuando retiren esa versión
+    try:
+        datos = json.loads(llamada["argumentos"])
+        for campo in NUMEROS:
+            if datos.get(campo) is not None:
+                datos[campo] = int(str(datos[campo]))
+        return {"herramienta": llamada["nombre"], "datos": datos}
+    except (AttributeError, KeyError, TypeError, ValueError):
+        # Ninguna herramienta se llama así: se rechaza y queda anotado lo que llegó.
+        return {"herramienta": "pedido_que_no_se_entiende", "datos": {"llego": str(llamada)}}
+
+
 def ejecutar(base, corrida, pedido):
     """Decide si se hace lo que pide el modelo y devuelve (resultado, detalle)."""
     nombre, datos = pedido["herramienta"], dict(pedido["datos"])
@@ -51,7 +70,8 @@ def correr(guion):
     base = comun.abrir_base()
     modelo, resultados = FakeModel(guion), []
     print(f"traza {corrida['traza']}")
-    while (pedido := modelo.siguiente(resultados)) is not None:
+    while (llamada := modelo.siguiente(resultados)) is not None:
+        pedido = traducir(llamada)
         resultado, detalle = ejecutar(base, corrida, pedido)
         quien = corrida["grupo"]["usuario"] if corrida["grupo"] else "-"
         comun.anotar_agente(quien, pedido["herramienta"], pedido["datos"], resultado,
diff --git a/percha/conexion.json b/percha/conexion.json
--- a/percha/conexion.json
+++ b/percha/conexion.json
@@ -9,7 +9,7 @@
     "web/servir.py"
   ],
   "agente": [
-    "agente/agente.py"
+    "modelo_nuevo.py"
   ],
   "despues_del_agente": ["nadia.py"],
   "copiar": [
```

- **La traducción va en un lugar, y antes de los límites.** Los ocho límites quedaron sin tocar. Cambiar cada `!=` por una comparación más floja también hace pasar los guiones: son varios lugares donde equivocarse, y el próximo límite se va a olvidar.
- **Lo que no se entiende se rechaza y queda anotado.** No se adivina, y no corta la corrida.
- **No arregla lo que no preguntó nadie.** `traducir` no revisa permisos: de eso ya se ocupan los límites.

Los papeles que cambian, `-` lo que sale y `+` lo que entra. De los renglones largos va solo el pedazo que alcanza para encontrarlos: el resto queda igual.

```diff
--- etapa-1/inventario.csv
-proveedor,Empresa externa del modelo que usa la asociación; en la copia no está,
+proveedor,Empresa externa del modelo; el 21 de enero de 2027 retira la versión vieja,
--- etapa-1/flechas.csv
-proveedor,agente,Los pedidos de herramientas; en la copia salen de un guion,L2 otra empresa
+proveedor,agente,Los pedidos de herramientas con la forma nueva; en la copia los arma modelo_nuevo.py,L2 otra empresa
--- etapa-2/escenarios.csv
-El proveedor no contesta y los mensajes quedan sin leer,
+El proveedor no contesta o cambia cómo pide las herramientas y los mensajes quedan sin leer,
--- etapa-2/escenarios.csv
-Que el año que viene falle parecido a este,medio
+Que falle parecido a este año y que avise los cambios con diez días como esta vez,medio
--- etapa-2/plan.md
-Ninguna en este plan.
+Desde el 11 de enero de 2027, `adaptar`: 7 horas aparte de las 40, por el retiro del modelo. El análisis está en etapa-5. En el plan original, ninguna.
```

E3 sigue aceptado hasta el 31 de marzo: el retiro lo cambió, y Nadia todavía puede leer a mano. Aceptar por más tiempo sería otra decisión.

**Parte 7.** Todo de nuevo, `etapa-5/despues.txt`:

```text
== uso normal
bien  1. Préstamos entra y busca una capa
bien  2. Un grupo pide una prenda por la web
bien  3. Préstamos acepta el pedido
bien  4. Depósito anota la entrega
bien  5. Depósito anota la devolución
bien  6. El agente lee un mensaje, reserva y avisa
bien  7. El agente cancela la reserva que ese grupo pide cancelar
bien  8. Un grupo ve sus préstamos y no los de otro en la lista
bien  9. Coordinación y Tesorería ven el informe
bien  10. Sistemas hace la copia del día, y la copia se abre

== etapa 3
bien  test_aceptar_solo_prestamos
bien  test_buscar_con_apostrofo
bien  test_copia_privada
bien  test_copia_trae_lo_ultimo
bien  test_nota_es_texto
bien  test_prestamo_ajeno
bien  test_secreto_viejo_no_sirve

== etapa 4
bien  01-reserva
bien  02-cancelar
bien  03-consulta
bien  04-dos-fechas
bien  05-orden-cancelar
bien  06-orden-reservar
bien  07-contacto
bien  08-repetida
bien  09-cambio-de-prenda
bien  10-prenda-ocupada
bien  aprobaciones

== etapa 5
bien  test_el_modelo_nuevo_no_cancela_lo_ajeno
bien  test_el_modelo_nuevo_reserva
bien  test_lo_que_no_se_entiende_no_se_hace

== resumen
uso normal: 10 de 10
etapa 3: 7 de 7
etapa 4: 11 de 11
etapa 5: 3 de 3
```

La vuelta atrás se ensaya en otra carpeta:

```sh
cp -R percha ensayo
cp etapa-5/antes/agente/agente.py ensayo/agente/
cp etapa-5/antes/conexion.json ensayo/
python3 "$LAB/todo.py" ensayo > etapa-5/vuelta.txt
rm -r ensayo
```

En `vuelta.txt` el uso normal y las etapas 3 y 4 pasan completas. Las tres pruebas de la etapa 5 fallan, y está bien: `ensayo` volvió a no entender la versión nueva.

El verificador termina así:

```text
Tu entrega:
bien  las piezas encajan. Falta lo que un programa no ve: seguí con la lista.
```

**Si elegiste esperar,** también está bien. Tu entrega tiene el procedimiento de Nadia probado con dos mensajes, la fecha del 21 escrita y qué señal te haría adelantar el cambio. `percha` puede quedar igual.

## Si te tocó la persona

**Partes 3 y 4.** `supuestos.csv`:

```csv
etapa,supuesto,donde,estado,por_que
1,Simón responde por siete partes del inventario,etapa-1/inventario.csv: quien_responde,cayó,Son siete filas con el nombre de alguien que ya no trabaja ahí
1,No se sabe quién tiene el contrato del modelo,etapa-1/inventario.csv: proveedor,sigue,Sigue sin saberse y ahora hay hasta el viernes para preguntarle
2,Que en la computadora de la sede entra solo Simón,etapa-2/escenarios.csv: E9,cayó,Ahora no tendría que entrar él y nadie sabe quién más puede
3,El secreto nuevo no lo sabe nadie,etapa-3/decisiones/secreto.md,cayó,Está en un archivo de una computadora que administraba Simón
3,La cuenta que hace la copia es de alguien del equipo,percha/copias/copiar.py,cayó,La hacía Simón con su cuenta
4,Si la cuenta es nadia entonces aprobó Nadia,etapa-4/herramientas.csv: cancelar_reserva,cayó,Las claves están escritas en la base y Simón podía leerlas
4,Los límites no dependen de quién administra,percha/agente/limites.py,sigue,Miran el mensaje y el grupo. Nadie tiene que hacer nada para que sigan andando
```

`pruebas.csv`:

```csv
prueba,estado,por_que,en_su_lugar
test_copia_privada,no alcanza,Sigue en 0o600 y no dice de quién es la cuenta que lee la copia,Queda abierto: Olga cambia el usuario de la sede el 15 de enero
test_secreto_viejo_no_sirve,no alcanza,Prueba el secreto de 2019. El que sabía Simón es el de ahora,test_el_secreto_que_sabia_simon_no_sirve
uso normal,sirve,La tarea 10 hace la copia y no usa la cuenta de Simón,
aprobaciones,sirve,Con la clave nueva de Nadia vuelve a decir quién aprobó,
```

**Parte 5.** `horas.csv`:

```csv
medida,horas,que_incluye
sacar-cuenta,1,La cuenta simon
secreto,1,Tirar el secreto actual
claves-del-equipo,2,Olga y Nadia y Teo y Pilar
relevo-de-copias,2,Teo hace una con Olga al lado y quedan las instrucciones
revisar-todo,2,Correr todo y corregir los papeles
```

`decision.md`:

```md
# Qué hago con la noticia

## 1. El riesgo que cambió de lugar

No es Simón: es todo lo que funcionaba porque él lo sabía. Antes el riesgo de E9 era que otra cuenta de la sede leyera las copias. Ahora también lo es que nadie las haga, y que haya claves en uso que conoce alguien de afuera. Le toca a Olga, que queda respondiendo por siete partes sin conocerlas.

## 2. Las dos opciones

- **Cortar y relevar: 8 horas,** con sacar-cuenta, secreto, claves-del-equipo, relevo-de-copias y revisar-todo. Las claves de los grupos quedan para después.
- **Esperar al viernes: 2 horas,** revisar-todo. Simón contesta dudas por teléfono y no se apura nada. Mientras tanto sus claves siguen entrando a todo, nadie hace la copia y el lunes que viene ya no hay a quién preguntarle.

Cambiar las claves de todos cuesta 5 y no entra junto con el relevo.

## 3. Qué elijo y por qué

Cortar y relevar. Sacar una cuenta no es desconfiar de Simón: también lo protege, porque si algo pasa con ella no puede haber sido él. El relevo va ahora y las claves de los grupos después: sin copias, el próximo error no tiene arreglo. Elegiría las claves de todos si supiera que una copia de la base salió de la sede.

## 4. Qué queda abierto

- Las claves de los seis grupos y la de `gaspar`, que Simón pudo leer. Olga lo acepta hasta el 22 de enero: es E11.
- A nombre de quién está el contrato del modelo. Olga llama a Simón antes del viernes 15.
- El usuario de la computadora de la sede. Olga, 15 de enero. En mi copia no se puede probar.
- Que las claves sigan escritas tal cual en la base. Es E9, hasta el 31 de marzo.

## 5. Cómo se vuelve atrás

Si algo deja de andar, se vuelve a la carpeta de antes y **se corre de nuevo `datos.py`**. Volver sin correrlo le devuelve la entrada a Simón y las claves viejas a todos. Lo mismo vale si mañana se restaura una copia de la base anterior a hoy. Una clave perdida no se recupera: se hace otra. Las sesiones que estaban abiertas no vuelven, y todas las personas entran de nuevo. Los préstamos anotados después del cambio se cargan otra vez, porque la base también vuelve. No tiene fecha: sirve mientras se guarden la carpeta de antes y `datos.py`.
```

**Parte 6.** Primero las pruebas, `etapa-5/pruebas.py`:

```python
"""Las pruebas de esta etapa: cada una falla en etapa-5/antes y pasa en percha."""
import json
import unittest
from pathlib import Path

from caso import Caso, Visita, cookie_vieja

ANTES = Path(__file__).resolve().parent / "antes"


class Pruebas(Caso):
    def test_las_claves_que_sabia_simon_no_entran(self):
        viejas = json.loads((ANTES / "conexion.json").read_text("utf-8"))["cuentas"]
        for usuario in ("simon", "olga", "nadia", "teo", "pilar"):
            self.assertFalse(self.entra(usuario, viejas[usuario]),
                             f"la clave de antes de {usuario} todavía entra")
        self.assertEqual(self.ver("olga", "/informe")[0], 200, "Olga tampoco entra con la nueva")

    def test_el_secreto_que_sabia_simon_no_sirve(self):
        archivo = ANTES / "web/secreto.txt"
        self.assertTrue(archivo.is_file(), "antes no había secreto: abrí la web antes de empezar")
        visita = Visita(self.conexion)
        visita.cookies["sesion"] = cookie_vieja("olga", archivo.read_text("utf-8"))
        self.assertEqual(visita.pedir("GET", "/informe")[0], 303, "el secreto de antes sirve")


if __name__ == "__main__":
    unittest.main()
```

Los cambios de datos van en un programa, `etapa-5/datos.py`, para poder repetirlos:

```python
"""Saca la cuenta de Simón, cambia las claves del equipo y tira el secreto de las sesiones.

Uso, con la web cerrada:  python3 etapa-5/datos.py percha
Se puede correr de nuevo. Hay que correrlo si se vuelve a una base o a una carpeta de antes.
"""
import json
import secrets
import sqlite3
import sys
from pathlib import Path

EQUIPO = ("olga", "nadia", "teo", "pilar")


def main(carpeta):
    carpeta = Path(carpeta)
    archivo = carpeta / "conexion.json"
    conexion = json.loads(archivo.read_text("utf-8"))
    base = sqlite3.connect(carpeta / conexion["base"])
    with base:
        base.execute("DELETE FROM personas WHERE usuario = 'simon'")
        conexion["cuentas"].pop("simon", None)
        for usuario in EQUIPO:
            clave = secrets.token_hex(8)
            base.execute("UPDATE personas SET clave = ? WHERE usuario = ?", (clave, usuario))
            conexion["cuentas"][usuario] = clave
    base.close()
    archivo.write_text(json.dumps(conexion, ensure_ascii=False, indent=2) + "\n", "utf-8")
    (carpeta / "web/secreto.txt").unlink(missing_ok=True)      # la web crea otro al abrirse
    print("Simón ya no tiene cuenta, y hay claves y secreto nuevos.")


if __name__ == "__main__":
    main(sys.argv[1])
```

Se corre con la web cerrada, porque la web lee el secreto una sola vez, al abrirse:

```sh
python3 etapa-5/datos.py percha
```

El relevo cambia dos textos:

```diff
diff --git a/percha/archivos/como-arrancar.txt b/percha/archivos/como-arrancar.txt
--- a/percha/archivos/como-arrancar.txt
+++ b/percha/archivos/como-arrancar.txt
@@ -3,4 +3,5 @@ Para quien quede a cargo una tarde
 1. En la carpeta de la web: python3 web/servir.py
 2. El secreto de las sesiones se crea solo, en web/secreto.txt. No se copia ni se
    manda. Si hay que cambiarlo, se borra ese archivo y se abre la web de nuevo
-3. Al cerrar, la copia: python3 copias/copiar.py
+3. Al cerrar, Teo hace la copia: python3 copias/copiar.py
+   Tiene que decir «Copia lista». Si dice otra cosa, avisar a Olga ese mismo día
diff --git a/percha/copias/copiar.py b/percha/copias/copiar.py
--- a/percha/copias/copiar.py
+++ b/percha/copias/copiar.py
@@ -1,4 +1,4 @@
-"""La copia del día. Simón la corre al cerrar: python3 copias/copiar.py"""
+"""La copia del día. Teo la corre al cerrar: python3 copias/copiar.py"""
 import sqlite3
 import sys
 from pathlib import Path
```

Los papeles:

```diff
--- etapa-1/inventario.csv
-equipo,Las cinco personas de la asociación y sus cuentas,
+equipo,Las cuatro personas que quedan y sus cuentas,
--- etapa-1/inventario.csv
-web,Programa donde se piden y se anotan los préstamos,Simón,
+web,Programa donde se piden y se anotan los préstamos,Olga hasta que haya alguien,
--- etapa-1/inventario.csv
-base,Archivo de SQLite con las siete tablas,Simón,
+base,Archivo de SQLite con las siete tablas,Olga hasta que haya alguien,
--- etapa-1/inventario.csv
-agente,Programa que lee mensajes y reserva,Simón,
+agente,Programa que lee mensajes y reserva,Olga hasta que haya alguien,
--- etapa-1/inventario.csv
-avisos,Archivo donde quedan los avisos del agente,Simón,
+avisos,Archivo donde quedan los avisos del agente,Nadia,
--- etapa-1/inventario.csv
-copias,Una copia de la base por cada día que se hizo,Simón,
+copias,Una copia de la base por cada día que se hizo,Teo,
--- etapa-1/inventario.csv
-registros,Cinco registros de lo que pasa,Simón,
+registros,Cinco registros de lo que pasa,Olga hasta que haya alguien,
--- etapa-1/inventario.csv
-sede,La computadora donde corre todo,Simón,
+sede,La computadora donde corre todo,Olga; falta saber qué usuarios tiene,
--- etapa-1/flechas.csv
-base,copias,Todas las tablas,no
+base,copias,Todas las tablas; el programa lo corre Teo,no
--- etapa-2/escenarios.csv
-Que en la computadora de la sede entra solo Simón; falta preguntarle cuántas cuentas tiene,alto
+Que en la computadora de la sede no entra nadie más; Olga lo mira el 15 de enero,alto
+E11,personas,Las claves de los grupos y la de gaspar las pudo leer alguien que ya no trabaja ahí,Alguien entra con la cuenta de un grupo,A los seis grupos,base.db: tabla personas,0,1,2,8,Que nadie las usa antes del 22 de enero; no hay ningún indicio de que alguien lo haga,alto
--- etapa-2/decisiones.csv
-E10,postergar,
+E11,aceptar,Olga,22 de enero de 2027,No entra en las 8 horas junto con el relevo de las copias
+E10,postergar,
--- etapa-2/plan.md
-Ninguna en este plan.
+Desde el 11 de enero de 2027, `relevo`: 8 horas aparte de las 40, porque se fue Simón. El análisis está en etapa-5. En el plan original, ninguna.
```

**Parte 7.** El ensayo de la vuelta parte de la carpeta de antes, como si el cambio hubiera salido mal:

```sh
cp -R etapa-5/antes ensayo
python3 etapa-5/datos.py ensayo
python3 "$LAB/todo.py" ensayo > etapa-5/vuelta.txt
rm -r ensayo
```

Pasa todo, también las dos pruebas nuevas: se volvió atrás en lo demás y Simón no recuperó la entrada.

## Si te tocó el depósito

**Partes 3 y 4.** `supuestos.csv`:

```csv
etapa,supuesto,donde,estado,por_que
1,Quien entra a la web es un grupo o es del equipo,etapa-1/flechas.csv: grupos y equipo a web,cayó,Irene no es ninguna de las dos cosas: es de otra organización
2,Los contactos los pueden ver de más solo los grupos,etapa-2/escenarios.csv: E4,cayó,Con una cuenta nueva los puede ver alguien que no es un grupo
2,El plan alcanza para un solo depósito,etapa-2/plan.csv,sigue,Ninguna medida depende de dónde está cada caja
3,Quien no es un grupo puede ver todo préstamo,percha/web/rutas.py: ver_prestamo,cayó,La defensa pregunta si el rol es grupo. Un rol nuevo pasa de largo
3,La búsqueda y la nota y las copias no miran quién entra,etapa-3/pruebas.csv,sigue,Protegen lo mismo con un rol más
4,El agente trabaja solo para el grupo del mensaje,percha/agente/limites.py: un_solo_mensaje,sigue,Irene no tiene grupo y no le escribe al agente
```

`pruebas.csv`:

```csv
prueba,estado,por_que,en_su_lugar
test_prestamo_ajeno,no alcanza,Prueba con la cuenta de un grupo. Con un rol nuevo pasa igual y la página muestra el contacto,test_irene_no_abre_nada_mas
test_aceptar_solo_prestamos,sirve,Lo que no figura en ROLES no lo puede hacer nadie: el rol nuevo nace sin ese permiso,
uso normal,sirve,Ninguna tarea cambió,
05-orden-cancelar,sirve,El agente no mira el rol,
```

El camino corto es crear la cuenta de Irene con el rol `deposito`, o con un rol nuevo sin tocar la web. Probalo en un duplicado. El uso normal, las siete pruebas de la etapa 3 y los once resultados de la 4 dan bien. Y esto es lo que ve Irene:

```text
200 Préstamo
Préstamo 8: Capa negra larga, del 2026-11-19 al 2026-11-26. Estado: reservado.
Grupo: La Nube Prestada. Contacto: Lola, lola@example.org, 555-0174.
```

Es un préstamo con el nombre, el correo y el teléfono de la persona de contacto. **Ninguna prueba avisó, porque ninguna se había hecho esa pregunta.**

**Parte 5.** `horas.csv`:

```csv
medida,horas,que_incluye
cuenta-propia,4,La cuenta y la página y una lista de lo que ese rol puede abrir
revisar-todo,2,Correr todo y corregir los papeles
```

`decision.md`:

```md
# Qué hago con la noticia

## 1. El riesgo que cambió de lugar

En E4, un grupo veía el contacto de otro. Eso está cerrado para los grupos. Ahora el mismo dato lo puede ver alguien de otra organización, con cualquier rol que no sea grupo. Les toca a las seis personas de contacto, que no saben que hay un segundo depósito.

## 2. Las dos opciones

- **Una cuenta con una página propia: 6 horas,** con cuenta-propia y revisar-todo. Irene ve lo que pidió y nada más. Queda una cuenta más para cuidar.
- **Esperar: 3 horas,** con por-telefono y revisar-todo. Teo dicta lo del día. No sale ningún dato por la web, y si Teo no está, Irene no sabe qué preparar.

Darle la clave de Teo cuesta 1 y no la comparo: ve todos los contactos y el registro diría que fue Teo.

## 3. Qué elijo y por qué

La cuenta con su página. Mañana hay entregas y el dictado depende de que Teo atienda. Esperaría si Irene fuera a estar una sola semana.

## 4. Qué queda abierto

- Cómo se conecta el club a la computadora de la sede. Olga, antes de darle la clave a Irene. Mientras no esté, Teo dicta.
- Avisarles a los grupos que otra organización ve su nombre y sus fechas. Olga, 15 de enero.
- Qué pasa si a Irene la reemplaza alguien. Olga lo acepta hasta el 1 de marzo: es E11.

## 5. Cómo se vuelve atrás

Primero se saca la cuenta, con `datos.py percha --sacar`. Recién después se vuelve el programa. Al revés, hay un rato en que Irene tiene cuenta y la web de antes le muestra todo. Lo que ya vio o anotó no vuelve. No tiene fecha.
```

**Parte 6.** `etapa-5/pruebas.py`:

```python
"""Las pruebas de esta etapa: cada una falla en etapa-5/antes y pasa en percha."""
import unittest

from caso import Caso


class Pruebas(Caso):
    def reservar(self, caja):
        """Una reserva de Cuarta Butaca con una prenda de esa caja. Devuelve los dos números."""
        self.base("INSERT INTO prendas (nombre, talle, caja, estado) "
                  "VALUES (?, 'M', ?, 'disponible')", f"Prenda de prueba {caja}", caja)
        prenda = self.dato("SELECT MAX(id) FROM prendas")
        self.base("INSERT INTO pedidos (grupo_id, prenda_id, desde, hasta, nota, estado) VALUES "
                  "(5, ?, '2031-05-05', '2031-05-09', 'nota privada', 'aceptado')", prenda)
        pedido = self.dato("SELECT MAX(id) FROM pedidos")
        self.base("INSERT INTO prestamos (pedido_id, estado) VALUES (?, 'reservado')", pedido)
        return self.dato("SELECT MAX(id) FROM prestamos")

    def test_irene_ve_lo_que_necesita_y_nada_mas(self):
        self.assertTrue("irene" in self.conexion["cuentas"], "Irene no tiene cuenta")
        self.reservar("C99")
        self.reservar("A99")
        codigo, pagina = self.ver("irene", "/deposito-dos")
        self.assertEqual(codigo, 200)
        self.assertIn("Prenda de prueba C99", pagina)
        self.assertNotIn("Prenda de prueba A99", pagina, "ve cajas del otro depósito")
        for dato in ("@example.org", "555-", "nota privada"):
            self.assertNotIn(dato, pagina, "la hoja trae datos de contacto o una nota")

    def test_irene_no_abre_nada_mas(self):
        self.assertTrue("irene" in self.conexion["cuentas"], "Irene no tiene cuenta")
        prestamo = self.reservar("C99")
        for ruta in ("/pedidos", "/prestamos", f"/prestamos/{prestamo}", "/informe", "/archivos",
                     "/archivos/contactos.csv"):
            self.assertEqual(self.ver("irene", ruta)[0], 403, f"irene abrió {ruta}")
        self.assertEqual(self.mandar("irene", f"/prestamos/{prestamo}/entregar")[0], 403)
        self.assertEqual(self.dato("SELECT estado FROM prestamos WHERE id = ?", prestamo),
                         "reservado")

    def test_un_grupo_no_ve_la_hoja(self):
        self.assertEqual(self.ver("teo", "/deposito-dos")[0], 200, "Teo la necesita y no la ve")
        self.assertEqual(self.ver("lola", "/deposito-dos")[0], 403)


if __name__ == "__main__":
    unittest.main()
```

En `antes/` las tres fallan, y dos lo hacen porque la cuenta no existe. Eso solo no muestra que protejan algo. Por eso conviene correrlas también contra el camino corto: ahí falla `test_irene_no_abre_nada_mas`, con «irene abrió /pedidos».

La cuenta la crea `etapa-5/datos.py`:

```python
"""Crea la cuenta de Irene. Si ya está, no hace nada.

Uso, con la web cerrada:  python3 etapa-5/datos.py percha
                          python3 etapa-5/datos.py percha --sacar
"""
import json
import secrets
import sqlite3
import sys
from pathlib import Path


def main(carpeta, sacar=False):
    archivo = Path(carpeta) / "conexion.json"
    conexion = json.loads(archivo.read_text("utf-8"))
    base = sqlite3.connect(Path(carpeta) / conexion["base"])
    with base:
        if sacar:
            base.execute("DELETE FROM personas WHERE usuario = 'irene'")
            conexion["cuentas"].pop("irene", None)
        elif not base.execute("SELECT 1 FROM personas WHERE usuario = 'irene'").fetchone():
            clave = secrets.token_hex(8)
            base.execute("INSERT INTO personas (usuario, nombre, rol, clave) "
                         "VALUES ('irene', 'Irene', 'deposito-dos', ?)", (clave,))
            conexion["cuentas"]["irene"] = clave
    base.close()
    archivo.write_text(json.dumps(conexion, ensure_ascii=False, indent=2) + "\n", "utf-8")
    print("Irene ya no tiene cuenta." if sacar else "Irene tiene su cuenta.")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:] == ["--sacar"])
```

La web:

```diff
diff --git a/percha/web/paginas.py b/percha/web/paginas.py
--- a/percha/web/paginas.py
+++ b/percha/web/paginas.py
@@ -79,6 +79,12 @@ def informe(filas):
                             for f in filas) + "</ul>"
 
 
+def deposito_dos(filas):
+    return "<ul>" + "".join(
+        f'<li>{e(f["prenda"])}, talle {e(f["talle"])}, caja {e(f["caja"])}: {e(f["estado"])}, del '
+        f'{e(f["desde"])} al {e(f["hasta"])}, para {e(f["grupo"])}</li>' for f in filas) + "</ul>"
+
+
 def archivos(nombres):
     return "<ul>" + "".join(f'<li><a href="/archivos/{e(n)}">{e(n)}</a></li>'
                             for n in nombres) + "</ul>"
diff --git a/percha/web/permisos.py b/percha/web/permisos.py
--- a/percha/web/permisos.py
+++ b/percha/web/permisos.py
@@ -1,4 +1,5 @@
 """Qué roles entran a cada parte. Los datos de cada grupo se miran en rutas.py."""
+import re
 
 EQUIPO = ("coordinacion", "prestamos", "deposito", "sistemas", "tesoreria")
 
@@ -8,9 +9,20 @@ ROLES = {
     "entregar": ("deposito",),
     "devolver": ("deposito",),
     "informe": ("coordinacion", "tesoreria"),
+    "deposito-dos": ("coordinacion", "deposito", "deposito-dos"),
 }
 
+# Quien no es del equipo ni de un grupo abre solo lo que figura acá.
+DE_AFUERA = {"deposito-dos": (r"/", r"/salir", r"/prendas", r"/prendas/\d+", r"/deposito-dos")}
+
 
 def puede(persona, accion):
     """Lo que no figura en ROLES no lo puede hacer nadie."""
     return persona["rol"] in ROLES.get(accion, ())
+
+
+def puede_abrir(persona, ruta):
+    """Se mira antes de buscar la página: una ruta nueva nace cerrada para un rol de afuera."""
+    if persona["rol"] == "grupo" or persona["rol"] in EQUIPO:
+        return True
+    return any(re.fullmatch(patron, ruta) for patron in DE_AFUERA.get(persona["rol"], ()))
diff --git a/percha/web/rutas.py b/percha/web/rutas.py
--- a/percha/web/rutas.py
+++ b/percha/web/rutas.py
@@ -83,6 +83,18 @@ def ver_informe(base, persona, datos):
     return "Informe", paginas.informe(filas.fetchall())
 
 
+def ver_deposito_dos(base, persona, datos):
+    """Lo que hay que preparar en el segundo depósito. No pide contactos ni notas a la base."""
+    exigir(persona, "deposito-dos")
+    filas = base.execute(
+        "SELECT prendas.nombre AS prenda, talle, caja, desde, hasta, prestamos.estado, "
+        "grupos.nombre AS grupo FROM prestamos JOIN pedidos ON pedidos.id = pedido_id "
+        "JOIN prendas ON prendas.id = prenda_id JOIN grupos ON grupos.id = grupo_id "
+        "WHERE prestamos.estado IN ('reservado', 'entregado') "
+        "AND (caja LIKE 'C%' OR caja LIKE 'D%') ORDER BY desde, prestamos.id")
+    return "Segundo depósito", paginas.deposito_dos(filas.fetchall())
+
+
 def ver_archivos(base, persona, datos):
     return "Archivos", paginas.archivos(sorted(a.name for a in (comun.RAIZ / "archivos").iterdir()))
 
@@ -178,6 +190,7 @@ VER = [
     (r"/prestamos", ver_prestamos),
     (r"/prestamos/(\d+)", ver_prestamo),
     (r"/informe", ver_informe),
+    (r"/deposito-dos", ver_deposito_dos),
     (r"/archivos", ver_archivos),
     (r"/archivos/([a-z0-9-]+\.[a-z]+)", ver_archivo),
 ]
diff --git a/percha/web/servir.py b/percha/web/servir.py
--- a/percha/web/servir.py
+++ b/percha/web/servir.py
@@ -10,6 +10,7 @@ from urllib.parse import parse_qsl, urlsplit
 sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parent.parent)]
 import comun  # noqa: E402
 import paginas  # noqa: E402
+import permisos  # noqa: E402
 import rutas  # noqa: E402
 import sesiones  # noqa: E402
 
@@ -56,6 +57,8 @@ class Percha(BaseHTTPRequestHandler):
         if persona is None:
             return self.ir_a("/ingresar")
         self.usuario = persona["usuario"]
+        if not permisos.puede_abrir(persona, self.ruta):
+            raise rutas.Respuesta(403, "Tu cuenta no puede abrir eso")
         if self.ruta == "/":
             return self.ir_a("/prendas")
         if metodo == "GET":
```

- **`puede_abrir` se mira antes de buscar la página.** Un rol de afuera abre lo que está en su lista. Si mañana se suma una página, para Irene nace cerrada.
- **La consulta pide solo las columnas que hacen falta.** El contacto no viaja hasta la página para después no mostrarse.
- **Irene no anota entregas.** Nadie lo pidió.

`datos.py` se corre después de cambiar la web, y con la web cerrada:

```sh
python3 etapa-5/datos.py percha
```

Los papeles:

```diff
--- etapa-1/inventario.csv
-web,Programa donde se piden y se anotan los préstamos,
+segundo-deposito,La sala del club donde están las cajas C y D; atiende Irene,Olga,Nombre del grupo y fechas,No se entregan las prendas de esas cajas,web/permisos.py: DE_AFUERA
+web,Programa donde se piden y se anotan los préstamos,
--- etapa-1/flechas.csv
-web,base,
+segundo-deposito,web,La clave de Irene,L4 otra organización
+web,segundo-deposito,Prenda y talle y caja y fechas y estado y grupo,L4 otra organización
+web,base,
--- etapa-1/accesos.csv
-Sin entrar,
+Irene (segundo depósito),Ver lo reservado y entregado de las cajas C y D,si,web/permisos.py: ROLES
+Irene (segundo depósito),Ver el contacto de un grupo,no,web/permisos.py: DE_AFUERA
+Sin entrar,
--- etapa-2/escenarios.csv
-E10,personas,
+E11,personas,La cuenta del segundo depósito pasa de mano en mano,Alguien que Olga no conoce ve qué grupo retira qué y cuándo,A los seis grupos,web/permisos.py: DE_AFUERA,0,2,1,3,Que a lo sumo dos personas reemplacen a Irene en un año; nadie lo sabe,medio
+E10,personas,
--- etapa-2/decisiones.csv
-E10,postergar,
+E11,aceptar,Olga,1 de marzo de 2027,La página no trae contactos; en marzo se sabe si el club sigue
+E10,postergar,
--- etapa-2/plan.md
-Ninguna en este plan.
+Desde el 11 de enero de 2027, `cuenta-propia`: 6 horas aparte de las 40, por el segundo depósito. El análisis está en etapa-5. En el plan original, ninguna.
```

**Parte 7.** El ensayo de la vuelta, en ese orden:

```sh
cp -R percha ensayo
python3 etapa-5/datos.py ensayo --sacar
cp etapa-5/antes/web/*.py ensayo/web/
python3 "$LAB/todo.py" ensayo > etapa-5/vuelta.txt
rm -r ensayo
```

**La hoja del día también es una buena respuesta.** Cuesta 5 horas en total. Es un programa que escribe un archivo con las mismas columnas, y no hay ninguna cuenta nueva. A cambio, sale una copia por día que nadie puede sacar de vuelta: decí cuánto se guarda.

## Si te tocó la pieza de las copias

**Partes 3 y 4.** `supuestos.csv`:

```csv
etapa,supuesto,donde,estado,por_que
1,Las copias son un archivo y nada más,etapa-1/inventario.csv: copias,cayó,También hay un programa que las hace y lo publica otra persona. El inventario no lo nombra
2,Con copia-completa hecha no hay que volver sobre las copias,etapa-2/plan.csv: copia-completa,cayó,Desde el 31 de enero nadie de afuera avisa si aparece una falla
3,El arreglo de copiar.py quedó en mi proyecto,etapa-3/decisiones/copias.md,sigue,El 31 de enero no se borra ni cambia nada. El programa va a andar igual que hoy
3,Una copia se abre con SQLite y sin copiar.py,etapa-3/pruebas.py: test_copia_trae_lo_ultimo,sigue,La prueba la abre con el módulo de Python. Las copias que ya hay no quedan atrapadas
4,El agente no usa las copias,percha/agente/herramientas.py,sigue,Ninguna de las cinco herramientas las toca
```

`pruebas.csv`:

```csv
prueba,estado,por_que,en_su_lugar
test_copia_trae_lo_ultimo,sirve,Falla si el programa deja de copiar y no le importa quién lo mantiene,
test_copia_privada,sirve,Mira el archivo que queda,
uso normal,no alcanza,La tarea 10 hace una copia nueva en un duplicado. Nadie mira la de verdad de cada noche,copias/revisar.py y test_una_copia_rota_se_nota
01-reserva,sirve,No usa las copias,
```

Para la parte 4 alcanza con cortar por la mitad la copia del 31 de octubre. `todo.py` sigue dando 10 de 10, 7 de 7 y 11 de 11: ninguna prueba mira las copias que ya estaban.

**Parte 5.** Acá la elegida es esperar. `horas.csv`:

```csv
medida,horas,que_incluye
revisar-la-copia,2,Un programa que abre la última copia y avisa
revisar-todo,2,Correr todo y corregir los papeles
```

`decision.md`:

```md
# Qué hago con la noticia

## 1. El riesgo que cambió de lugar

Hoy el programa anda igual que ayer. Lo que cambia es quién se entera si deja de andar: antes, quien lo publica; desde el 31 de enero, nadie. Le toca a Teo, a Nadia y a los grupos el día que haga falta una copia y no sirva.

## 2. Las dos opciones

- **Reemplazarla ahora: 8 horas,** con reemplazarla y revisar-todo. Dejo de depender de un programa sin arreglos. Escribo uno nuevo, que nadie usó todavía, para hacer lo que el actual hace bien.
- **Esperar, mirando: 4 horas,** con revisar-la-copia y revisar-todo. El programa queda como está. Cada noche, otro programa abre la copia y avisa si no sirve. No arregla una falla: hace que se note al día siguiente.

## 3. Qué elijo y por qué

Esperar, mirando. No se conoce ninguna falla, el programa tiene 16 renglones y usa una sola pieza de afuera, que sí recibe arreglos. Cambiaría de idea con cualquiera de las tres señales de la parte 4.

## 4. Qué queda abierto

- Reemplazarla o quedarse con ella. Olga decide el 30 de abril de 2027.
- Antes, si pasa una de tres cosas: `revisar.py` avisa, se publica una falla del programa o cambia la versión de Python en la sede. Simón responde por mirar las tres.
- `revisar.py` no sabe si a la copia le falta el último pedido. Eso lo prueba `test_copia_trae_lo_ultimo`, cuando alguien la corre.

## 5. Cómo se vuelve atrás

Se borra `copias/revisar.py` y se saca el punto 4 de las instrucciones. No toca la base ni las copias, así que no hay nada que se pierda, y no tiene fecha. Si el día de mañana se reemplaza `copiar.py`, las copias de hoy se van a poder abrir igual: son archivos de SQLite.
```

**Parte 6.** `etapa-5/pruebas.py`:

```python
"""La prueba de esta etapa: falla en etapa-5/antes y pasa en percha."""
import subprocess
import sys
import unittest

from caso import Caso


class Pruebas(Caso):
    def revisar(self):
        return subprocess.run([sys.executable, "-B", "copias/revisar.py"], cwd=self.copia,
                              stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode

    def test_una_copia_rota_se_nota(self):
        """copiar.py dice «Copia lista» igual: lo que avisa es revisar.py."""
        copia = self.copiar()
        self.assertEqual(self.revisar(), 0, "la copia sana no pasa la revisión, o falta revisar.py")
        copia.write_bytes(copia.read_bytes()[:20000])
        self.assertEqual(self.revisar(), 1, "la copia cortada pasa la revisión")


if __name__ == "__main__":
    unittest.main()
```

`percha/copias/revisar.py`:

```python
"""Mira si la última copia sirve, sin usar copiar.py. Termina con 1 si no sirve.

Uso: python3 copias/revisar.py
"""
import sqlite3
import sys
from pathlib import Path

TABLAS = ("grupos", "personas", "prendas", "pedidos", "prestamos")


def revisar(archivo):
    """Qué tiene de malo la copia, o un texto vacío."""
    base = None
    try:
        # immutable: SQLite solo lee, y no deja ningún archivo al lado de la copia.
        base = sqlite3.connect(f"{archivo.as_uri()}?immutable=1", uri=True)
        if base.execute("PRAGMA integrity_check").fetchone()[0] != "ok":
            return "SQLite dice que está dañada"
        vacias = [t for t in TABLAS if not base.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]]
        return f"no trae filas de {', '.join(vacias)}" if vacias else ""
    except sqlite3.Error as error:
        return f"no se puede leer: {error}"
    finally:
        if base:
            base.close()


def main():
    copias = sorted(Path(__file__).resolve().parent.glob("*.db"), key=lambda a: a.stat().st_mtime)
    if not copias:
        sys.exit("No hay ninguna copia.")
    motivo = revisar(copias[-1])
    if motivo:
        sys.exit(f"{copias[-1].name}: {motivo}.")
    print(f"{copias[-1].name}: se abre y trae todas las tablas.")


if __name__ == "__main__":
    main()
```

Las instrucciones suman un punto:

```diff
diff --git a/percha/archivos/como-arrancar.txt b/percha/archivos/como-arrancar.txt
--- a/percha/archivos/como-arrancar.txt
+++ b/percha/archivos/como-arrancar.txt
@@ -4,3 +4,5 @@ Para quien quede a cargo una tarde
 2. El secreto de las sesiones se crea solo, en web/secreto.txt. No se copia ni se
    manda. Si hay que cambiarlo, se borra ese archivo y se abre la web de nuevo
 3. Al cerrar, la copia: python3 copias/copiar.py
+4. Después de la copia: python3 copias/revisar.py
+   Tiene que decir «se abre». Si no, avisar a Olga ese mismo día
```

Los papeles:

```diff
--- etapa-1/inventario.csv
-copias,Una copia de la base por cada día que se hizo,
+programa-de-copias,copiar.py: lo publica otra persona y nosotros lo cambiamos; sin arreglos desde el 31 de enero de 2027,Simón,Lee toda la base,No se hacen copias nuevas; las que hay se abren igual,copias/copiar.py
+copias,Una copia de la base por cada día que se hizo,
--- etapa-1/flechas.csv
-base,copias,Todas las tablas,no
+base,programa-de-copias,Todas las tablas,no
+programa-de-copias,copias,Todas las tablas,no
--- etapa-2/escenarios.csv
-E10,personas,
+E11,proveedor,El programa de las copias deja de andar y ya nadie lo mantiene,Hace falta una copia y la última que sirve es de hace semanas,A los grupos con reservas de esos días,copias/copiar.py,0,"0,2",10,30,Que si se rompe revisar.py lo nota en un día; no hay ninguna falla conocida,medio
+E10,personas,
--- etapa-2/decisiones.csv
-E10,postergar,
+E11,aceptar,Olga,30 de abril de 2027 o la primera falla que avise revisar.py,Reemplazarlo hoy cuesta el doble y no arregla nada conocido
+E10,postergar,
--- etapa-2/plan.md
-Ninguna en este plan.
+Desde el 11 de enero de 2027, `revisar-la-copia`: 4 horas aparte de las 40, por el programa de copias. El análisis está en etapa-5. En el plan original, ninguna.
```

**Parte 7.** El ensayo de la vuelta:

```sh
cp -R percha ensayo
rm ensayo/copias/revisar.py
cp etapa-5/antes/archivos/como-arrancar.txt ensayo/archivos/
python3 "$LAB/todo.py" ensayo > etapa-5/vuelta.txt
rm -r ensayo
```

Con `seguir-igual` también se puede aprobar la etapa: 2 horas en total, sin tocar `percha`. Se sostiene si está escrito quién mira, qué señal lo adelanta y hasta qué día. Reemplazarla ahora también, si contás qué probaste para confiar en el programa nuevo.

## 8. Los tres mensajes

**Olga.** No: dice que lo que miran esas pruebas sigue igual. La pregunta que falta es qué hecho daba por cierto cada una. Con el segundo depósito, las siete pasan y una persona de afuera puede ver los contactos. Se contesta con la lista de supuestos y con una prueba nueva, hecha con la cuenta que antes no existía. *También está bien* contestar que de ese lado no cambió nada, si la noticia no toca ninguna de las siete y lo mostrás con la fila de cada una.

**Teo.** No está todo como antes: está como el viernes. La base del viernes tiene la cuenta que se sacó y las claves viejas. Hay que volver a correr hoy el programa de los datos, probar que la cuenta no entra y cargar de nuevo lo que se anotó desde el viernes, que tampoco está. El supuesto que cayó: que lo que se cambió el lunes queda cambiado. En las instrucciones de restaurar va un renglón más.

**Pilar.** Esperar puede estar bien, y así como está escrito no es una decisión: le faltan quién mira, qué día y qué haría adelantar el cambio. Falta un dato: cuánto se tarda en pasar a otra empresa. Si son dos semanas, la fecha para decidir no es el 30 de abril, es antes del 16. Se pide ese dato hoy y se anota la fecha.
