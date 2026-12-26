# Solución: defender La Percha Andariega

Estas son siete defensas de cuatro grupos. Las tuyas pueden ser otras y estar bien. Compará tres cosas: si cada prueba falló por el problema que dice cerrar, si mostraste también lo que tiene que andar y si la defensa quedó en el lugar por el que pasan todos los caminos.

Las salidas son del laboratorio, con el número 27, y las compara la prueba automática del repositorio en Ubuntu.

## 1. La guía del NIST

1. Se pueden probar, por ejemplo, que cada cuenta vea solo lo que su tarea necesita, y que las copias se hagan y se prueben. No se pueden probar acá la capacitación del equipo, el segundo factor ni el cifrado del disco de una computadora: tu copia no los tiene.
2. Pregunta si se quita el acceso cuando ya no hace falta. En La Percha hace pensar en `gaspar`, que tiene cuenta y no figura en el equipo de la ficha.

## 2 a 4. Las pruebas

El archivo `etapa-3/pruebas.py` completo:

```python
"""Las pruebas de mis defensas: cada una falla en la versión inicial y pasa en mi copia.

Desde la carpeta proyecto:
    python3 etapa-3/pruebas.py                          todas
    python3 etapa-3/pruebas.py Pruebas.test_ALGO        una sola
"""
import unittest

from caso import Caso, Visita, cookie_vieja


class Pruebas(Caso):
    """Cada función que empieza con test_ es una prueba."""

    ESTADO = "SELECT estado FROM pedidos WHERE id = ?"

    def test_prestamo_ajeno(self):
        """Un grupo no abre el préstamo de otro."""
        codigo, pagina = self.ver("hugo", "/prestamos/1")
        self.assertEqual(codigo, 403, "hugo abrió el préstamo 1, que es de Cuarta Butaca")
        self.assertFalse("vera@example.org" in pagina, "la respuesta trae el contacto de Vera")
        # Lo necesario: la dueña y el equipo lo siguen viendo.
        self.assertEqual(self.ver("vera", "/prestamos/1")[0], 200)
        self.assertEqual(self.ver("teo", "/prestamos/1")[0], 200)

    def test_aceptar_solo_prestamos(self):
        """Un pedido lo acepta Préstamos y nadie más."""
        pedido = self.pedido_nuevo("lola")
        for usuario in ("hugo", "lola", "teo"):
            codigo, _ = self.mandar(usuario, f"/pedidos/{pedido}/aceptar")
            self.assertEqual(self.dato(self.ESTADO, pedido), "pendiente", f"lo aceptó {usuario}")
            self.assertEqual(codigo, 403)
        self.mandar("nadia", f"/pedidos/{pedido}/aceptar")
        self.assertEqual(self.dato(self.ESTADO, pedido), "aceptado")

    def test_buscar_con_apostrofo(self):
        """Lo que se escribe en la búsqueda es texto, no parte de la consulta."""
        codigo, pagina = self.ver("nadia", "/prendas?buscar=d%27Artagnan")
        self.assertEqual(codigo, 200, "el apóstrofo rompió la consulta")
        self.assertTrue("Artagnan" in pagina and "Boina" not in pagina)

    def test_nota_es_texto(self):
        """La nota de un grupo se muestra tal cual, sin volverse parte de la página."""
        self.pedido_nuevo("lola", nota="va con <b>sombrero</b>")
        pagina = self.ver("nadia", "/pedidos")[1]
        self.assertFalse("<b>sombrero" in pagina, "la nota llegó sin escape")
        self.assertTrue("va con &lt;b&gt;sombrero" in pagina, "la nota no está en la página")

    def test_copia_trae_lo_ultimo(self):
        """La copia tiene un pedido recién hecho, aunque la web esté abierta."""
        pedido = self.pedido_nuevo("lola")
        hallado = self.en_la_copia(self.copiar(), self.ESTADO, pedido)
        self.assertEqual(hallado, [("pendiente",)], "el último pedido no está en la copia")

    def test_copia_privada(self):
        """La copia la lee solo la cuenta que la hizo. No vale en Windows."""
        permisos = self.copiar().stat().st_mode & 0o777
        self.assertEqual(oct(permisos), "0o600")

    def test_secreto_viejo_no_sirve(self):
        """Una sesión firmada con el secreto del caso ya no entra."""
        visita = Visita(self.conexion)
        visita.cookies["sesion"] = cookie_vieja("olga")
        codigo, _ = visita.pedir("GET", "/informe")
        self.assertEqual(codigo, 303, "la web aceptó el secreto viejo")
        self.assertEqual(visita.destino, "/ingresar")
        self.assertEqual(self.ver("olga", "/informe")[0], 200)


if __name__ == "__main__":
    unittest.main()
```

Cada prueba arma sus datos: si alguien ya aceptó el pedido 9, como en la etapa 1, no cambia nada. Eso contesta la pregunta 2 de la parte 3.

La tabla. Donde dice `el tuyo` va el identificador de tu commit:

```csv
defensa,grupo,prueba,antes,despues,commit,decision
Un grupo ve solo sus préstamos,cuentas y permisos,test_prestamo_ajeno,200 != 403,pasa,el tuyo,decisiones/permisos.md
Aceptar es de Préstamos,cuentas y permisos,test_aceptar_solo_prestamos,'aceptado' != 'pendiente',pasa,el tuyo,decisiones/permisos.md
La búsqueda viaja como dato,aplicación web,test_buscar_con_apostrofo,500 != 200,pasa,el tuyo,decisiones/web.md
La nota sale con escape,aplicación web,test_nota_es_texto,la nota llegó sin escape,pasa,el tuyo,decisiones/web.md
La copia trae lo último,base y copias,test_copia_trae_lo_ultimo,el último pedido no está en la copia,pasa,el tuyo,decisiones/copias.md
La copia la lee solo quien la hace,base y copias,test_copia_privada,'0o644' != '0o600',pasa,el tuyo,decisiones/copias.md
Secreto nuevo y fuera de Git,secretos y cifrado,test_secreto_viejo_no_sirve,200 != 303,pasa,el tuyo,decisiones/secreto.md
```

Los cambios, uno por commit. Un renglón con `-` se saca y uno con `+` se agrega.

**Un grupo ve solo sus préstamos.** Sacar el enlace de la página no alcanzaba: la lista ya mostraba solo los propios, y el préstamo ajeno se abría escribiendo su dirección.

```diff
--- a/percha/web/rutas.py
+++ b/percha/web/rutas.py
@@ -67,7 +67,10 @@ def ver_prestamos(base, persona, datos):
 
 
 def ver_prestamo(base, persona, datos, numero):
-    return "Préstamo", paginas.prestamo(uno(base, DATOS + " WHERE prestamos.id = ?", numero))
+    fila = uno(base, DATOS + " WHERE prestamos.id = ?", numero)
+    if persona["rol"] == "grupo" and fila["grupo_id"] != persona["grupo_id"]:
+        raise Respuesta(403, "Ese préstamo no es de tu grupo")
+    return "Préstamo", paginas.prestamo(fila)
 
 
 def ver_informe(base, persona, datos):
```

**Aceptar es de Préstamos, y lo que no figura se niega.**

```diff
--- a/percha/web/permisos.py
+++ b/percha/web/permisos.py
@@ -4,6 +4,7 @@ EQUIPO = ("coordinacion", "prestamos", "deposito", "sistemas", "tesoreria")
 
 ROLES = {
     "pedir": ("grupo",),
+    "aceptar": ("prestamos",),
     "entregar": ("deposito",),
     "devolver": ("deposito",),
     "informe": ("coordinacion", "tesoreria"),
@@ -11,5 +12,5 @@ ROLES = {
 
 
 def puede(persona, accion):
-    """Lo que no figura en ROLES queda abierto a cualquiera que haya entrado."""
-    return accion not in ROLES or persona["rol"] in ROLES[accion]
+    """Lo que no figura en ROLES no lo puede hacer nadie."""
+    return persona["rol"] in ROLES.get(accion, ())
```

Con solo el segundo cambio, el uso normal dice:

```text
bien   1. Préstamos entra y busca una capa
bien   2. Un grupo pide una prenda por la web
FALLA  3. Préstamos acepta el pedido: el pedido no pasó a ser un préstamo
FALLA  4. Depósito anota la entrega: depende de una tarea anterior ('prestamo')
FALLA  5. Depósito anota la devolución: depende de una tarea anterior ('prestamo')
bien   6. El agente lee un mensaje, reserva y avisa
bien   7. El agente cancela la reserva que ese grupo pide cancelar
bien   8. Un grupo ve sus préstamos y no los de otro en la lista
bien   9. Coordinación y Tesorería ven el informe
bien  10. Sistemas hace la copia del día, y la copia se abre
No pasaron 3 de 10.
```

La 3 falla porque nadie había escrito que Préstamos acepta: andaba gracias al olvido. La 4 y la 5 esperan ese préstamo.

**La búsqueda viaja como dato.** El `?` es el lugar donde SQLite pone el texto, sin leerlo como parte de la consulta.

```diff
--- a/percha/web/rutas.py
+++ b/percha/web/rutas.py
@@ -38,7 +38,8 @@ def exigir(persona, accion):
 
 def ver_prendas(base, persona, datos):
     texto = datos.get("buscar", "")
-    filas = base.execute("SELECT * FROM prendas WHERE nombre LIKE '%" + texto + "%' ORDER BY id")
+    filas = base.execute("SELECT * FROM prendas WHERE nombre LIKE '%' || ? || '%' ORDER BY id",
+                         (texto,))
     return "Prendas", paginas.prendas(filas.fetchall())
 
 
```

**La nota sale con escape.** `e` es la función que ya usaban las demás celdas. El texto se guarda como lo escribió el grupo y se escapa al mostrarlo.

```diff
--- a/percha/web/paginas.py
+++ b/percha/web/paginas.py
@@ -46,7 +46,7 @@ def pedidos(filas, persona):
     partes = []
     for f in filas:
         partes.append(f'<li>Pedido {f["id"]}: {e(f["prenda"])}, para {e(f["grupo"])}, del '
-                      f'{e(f["desde"])} al {e(f["hasta"])}: {e(f["estado"])}. Nota: {f["nota"]}')
+                      f'{e(f["desde"])} al {e(f["hasta"])}: {e(f["estado"])}. Nota: {e(f["nota"])}')
         if f["estado"] == "pendiente" and persona["rol"] == "prestamos":
             partes.append(formulario(f'/pedidos/{f["id"]}/aceptar', "Aceptar"))
         if f["estado"] != "cancelado" and persona["rol"] in ("grupo", "prestamos"):
```

**La copia trae lo último.** `backup` le pide la copia a SQLite, que sabe qué cambios están todavía en `base.db-wal`.

```diff
--- a/percha/copias/copiar.py
+++ b/percha/copias/copiar.py
@@ -1,5 +1,5 @@
 """La copia del día. Simón la corre al cerrar: python3 copias/copiar.py"""
-import shutil
+import sqlite3
 import sys
 from pathlib import Path
 
@@ -7,6 +7,9 @@ sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
 import comun  # noqa: E402
 
 destino = Path(__file__).resolve().parent / f"base-{comun.ahora()[:10]}.db"
-shutil.copyfile(comun.RAIZ / comun.conexion()["base"], destino)
+origen, copia = comun.abrir_base(), sqlite3.connect(destino)
+origen.backup(copia)
+copia.close()
+origen.close()
 destino.chmod(0o644)
 print(f"Copia lista: copias/{destino.name}")
```

**La copia la lee solo quien la hace.** El permiso se pone antes de escribir los datos, para que no haya un momento en que otra cuenta pueda leerlos. Las copias viejas siguen como estaban: hay que cambiarlas una vez, con `chmod 600 percha/copias/*.db`. Git no guarda ese permiso, así que tampoco vuelve con un `git clone`.

```diff
--- a/percha/copias/copiar.py
+++ b/percha/copias/copiar.py
@@ -7,9 +7,10 @@ sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
 import comun  # noqa: E402
 
 destino = Path(__file__).resolve().parent / f"base-{comun.ahora()[:10]}.db"
+destino.touch(0o600)
+destino.chmod(0o600)
 origen, copia = comun.abrir_base(), sqlite3.connect(destino)
 origen.backup(copia)
 copia.close()
 origen.close()
-destino.chmod(0o644)
 print(f"Copia lista: copias/{destino.name}")
```

**Secreto nuevo, fuera de Git.** Antes de correr el programa nuevo se agregó `secreto.txt` a `.gitignore`.

```diff
diff --git a/percha/archivos/como-arrancar.txt b/percha/archivos/como-arrancar.txt
--- a/percha/archivos/como-arrancar.txt
+++ b/percha/archivos/como-arrancar.txt
@@ -1,6 +1,6 @@
 Para quien quede a cargo una tarde
 
 1. En la carpeta de la web: python3 web/servir.py
-2. Si las sesiones no andan, revisar que en web/ajustes.json el secreto sea
-   utileria-azul-2019
+2. El secreto de las sesiones se crea solo, en web/secreto.txt. No se copia ni se
+   manda. Si hay que cambiarlo, se borra ese archivo y se abre la web de nuevo
 3. Al cerrar, la copia: python3 copias/copiar.py
diff --git a/percha/web/ajustes.json b/percha/web/ajustes.json
deleted file mode 100644
--- a/percha/web/ajustes.json
+++ /dev/null
@@ -1,3 +0,0 @@
-{
-  "secreto": "utileria-azul-2019"
-}
diff --git a/percha/web/sesiones.py b/percha/web/sesiones.py
--- a/percha/web/sesiones.py
+++ b/percha/web/sesiones.py
@@ -1,10 +1,21 @@
 """Quién está del otro lado: el ingreso y la cookie de sesión."""
 import hashlib
 import hmac
-import json
+import secrets
 from pathlib import Path
 
-SECRETO = json.loads((Path(__file__).parent / "ajustes.json").read_text("utf-8"))["secreto"]
+ARCHIVO = Path(__file__).parent / "secreto.txt"
+
+
+def leer_secreto():
+    """El secreto vive en un archivo que Git ignora. Si no está, se crea uno al azar."""
+    if not ARCHIVO.is_file() or not ARCHIVO.stat().st_size:
+        ARCHIVO.touch(0o600)
+        ARCHIVO.write_text(secrets.token_hex(32), "utf-8")
+    return ARCHIVO.read_text("utf-8")
+
+
+SECRETO = leer_secreto()
 
 
 def firmar(usuario):
```

## Las decisiones

`decisiones/permisos.md`:

```md
# Decisión: quién ve y quién acepta

## 1. Opciones

Sacar de la página los enlaces y botones que no corresponden; comprobar en cada pantalla; o comprobar en el servidor, donde se arma la respuesta. Para aceptar, además: sumar esa acción a la lista, o negar todo lo que no figure.

## 2. Elección

En el servidor, y las dos cosas para aceptar. Los botones ya no se mostraban y el pedido entraba igual. Sumar «aceptar» deja trabajar a Nadia; negar lo que no figura cubre la próxima acción que alguien agregue y se olvide de anotar. Contesto 403 y no 404 porque el equipo es chico y prefiero que el mensaje explique qué pasó.

## 3. Consecuencia

Un grupo abre solo sus préstamos, y aceptar queda para Nadia. Quien agregue una acción va a tener que anotarla, o no va a andar para nadie. Un 403 le confirma a un grupo que ese número de préstamo existe.

## 4. Cómo se confirma

Con test_prestamo_ajeno y test_aceptar_solo_prestamos, y con las diez tareas. Ninguna prueba mira que se niegue una acción que nadie anotó: eso se lee en el código. Tampoco miran la carpeta compartida: los grupos la siguen leyendo entera.
```

`decisiones/web.md`:

```md
# Decisión: el texto ajeno es texto

## 1. Opciones

Prohibir caracteres como el apóstrofo o el signo menor al recibirlos; limpiarlos antes de guardar; o guardar tal cual y tratar el texto como dato en cada lugar donde se usa.

## 2. Elección

Lo tercero: un parámetro en la consulta y escape al mostrar. Hay una prenda que se llama «Capa de d'Artagnan»: prohibir el apóstrofo impide encontrarla.

## 3. Consecuencia

Se puede buscar y escribir cualquier texto. Cada página nueva que muestre una nota tiene que acordarse de usar el escape: hoy no hay nada que lo obligue.

## 4. Cómo se confirma

Con test_buscar_con_apostrofo y test_nota_es_texto. Miran esos dos lugares, no todos los textos de la web.
```

`decisiones/copias.md`:

```md
# Decisión: una copia que sirva y que no lea cualquiera

## 1. Opciones

Cerrar la web antes de copiar; copiar también el archivo -wal; o pedirle la copia a SQLite. Para leerla: dejarla abierta, permitirla solo a la cuenta que la hace, o cifrarla.

## 2. Elección

La copia de SQLite, porque Simón la hace al cerrar el día y a veces la web sigue abierta. Y permiso solo para su cuenta. Cifrarla pide una clave que alguien tiene que cuidar y poder encontrar el día de la emergencia; con estas herramientas no la agrego.

## 3. Consecuencia

La copia trae lo último. Si Simón no está, nadie más puede leerla: hay que decidir quién lo reemplaza. Sigue en el mismo disco que la base, y ese riesgo queda igual.

## 4. Cómo se confirma

Con test_copia_trae_lo_ultimo, test_copia_privada y la restauración de restauracion.txt.
```

`decisiones/secreto.md`:

```md
# Decisión: un secreto que no viaje con el código

## 1. Opciones

Dejar el valor y aceptar el riesgo hasta una fecha; poner uno nuevo en ajustes.json; crearlo al azar en un archivo fuera de Git; o cambiar a sesiones guardadas en el servidor, que no necesitan secreto.

## 2. Elección

Un archivo que el programa crea al azar la primera vez, con permiso solo para su cuenta, y que Git ignora. En ajustes.json volvería a quedar en un commit.

## 3. Consecuencia

El valor viejo no abre nada, aunque siga en el historial. Todas las personas tienen que entrar de nuevo una vez. Sigue sin resolver que «Salir» no invalida una sesión copiada: eso lo arregla la cuarta opción.

## 4. Cómo se confirma

Con test_secreto_viejo_no_sirve, y mirando que el archivo no aparezca en ningún commit. Olga entra y ve el informe.
```

## Otras defensas que también valen

| Defensa | Grupo | Una prueba que la ve |
| --- | --- | --- |
| Dar de baja a `gaspar` | Cuentas y permisos | Antes entra con su clave; después no. Las otras once cuentas siguen entrando |
| La carpeta compartida es del equipo | Cuentas y permisos | Un grupo recibe 403 en `/archivos/contactos.csv`; Nadia la lee |
| Contestar 404 en lugar de 403 | Cuentas y permisos | La prueba espera 404. Es otra decisión, no otra defensa |
| «Salir» cierra la sesión en el servidor | Aplicación web | Se guarda la cookie, se sale y se vuelve a usar: tiene que mandar a `/ingresar` |
| Rechazar pedidos que salen de otra página | Aplicación web | Un pedido con `Sec-Fetch-Site: cross-site` no crea nada |
| Un tope de intentos al entrar | Aplicación web | Después de varios intentos malos, la clave buena espera |
| `VACUUM INTO` para copiar | Base y copias | La misma prueba que `backup` |
| Sesiones al azar guardadas en el servidor | Secretos y cifrado | La cookie firmada con el secreto viejo no entra |
| Claves con `hashlib.scrypt` y sal | Secretos y cifrado | Lo guardado no es la clave, y con la clave se entra |

El laboratorio prueba también una entrega armada con varias de estas, y el verificador la acepta.

## 5. La restauración

En una copia recién armada y ya defendida, después de que Lola pidiera una prenda con la web abierta. Tus números pueden ser otros. Contra la copia vieja del caso, el 31 de octubre:

```text
tabla         base  copia
cambios          1      0  distinta: 1 solo en la base, 0 solo en la copia
grupos           6      6  igual
mensajes         4      0  distinta: 4 solo en la base, 0 solo en la copia
pedidos         11      8  distinta: 3 solo en la base, 0 solo en la copia
personas        12     12  igual
prendas         24     24  igual
prestamos        8      8  igual
NO COINCIDE: 3 de 7 tablas.
```

Contra la copia recién hecha y restaurada en una carpeta vacía:

```text
tabla         base  copia
cambios          1      1  igual
grupos           6      6  igual
mensajes         4      4  igual
pedidos         11     11  igual
personas        12     12  igual
prendas         24     24  igual
prestamos        8      8  igual
Coinciden las 7 tablas.
```

Lo mismo con el programa de copias de la versión inicial, sin cerrar la web:

```text
tabla         base  copia
cambios          1      0  distinta: 1 solo en la base, 0 solo en la copia
grupos           6      6  igual
mensajes         4      4  igual
pedidos         11     10  distinta: 1 solo en la base, 0 solo en la copia
personas        12     12  igual
prendas         24     24  igual
prestamos        8      8  igual
NO COINCIDE: 2 de 7 tablas.
```

Falta justo lo último, y esa copia abre sin quejas.

La copia solo tiene la base. No trae el código, los registros, la carpeta compartida, los avisos ni el secreto. Si se restaura la del 31 de octubre, vuelven los datos de ese día: si habías dado de baja a `gaspar` o cambiado cómo se guardan las claves, eso estaba en la base y se pierde. Lo que arreglaste en el código sigue: de las siete de esta solución no se pierde ninguna, porque no están en la base. Por eso, después de restaurar, se corren todas las pruebas.

## 6. Sin comprobar

Una fila posible, con la configuración escrita en `etapa-3/percha.service`:

```csv
configuracion,prueba_que_falta,por_que
percha.service,Ver con ps que la web corre como la cuenta percha y que las diez tareas pasan ahí,No tengo una máquina virtual y no la instalo en mi computadora
```

El cambio que propone es `User=percha` en lugar de `User=root`, con una cuenta creada para eso. Hay algo que revisar antes de probarlo: esa cuenta tiene que poder escribir en la base, los registros y las copias, y leer `web/secreto.txt`. Es la clase de detalle que «debería funcionar» esconde.

## 7. Revisar todo

El verificador, con estos archivos:

```text
Uso normal, sobre un duplicado de tu copia:
bien   1. Préstamos entra y busca una capa
bien   2. Un grupo pide una prenda por la web
bien   3. Préstamos acepta el pedido
bien   4. Depósito anota la entrega
bien   5. Depósito anota la devolución
bien   6. El agente lee un mensaje, reserva y avisa
bien   7. El agente cancela la reserva que ese grupo pide cancelar
bien   8. Un grupo ve sus préstamos y no los de otro en la lista
bien   9. Coordinación y Tesorería ven el informe
bien  10. Sistemas hace la copia del día, y la copia se abre
Las diez tareas pasaron.

Tus pruebas, en la versión inicial y en tu copia:
bien  test_prestamo_ajeno: falla antes y pasa después
bien  test_aceptar_solo_prestamos: falla antes y pasa después
bien  test_buscar_con_apostrofo: falla antes y pasa después
bien  test_nota_es_texto: falla antes y pasa después
bien  test_copia_trae_lo_ultimo: falla antes y pasa después
bien  test_copia_privada: falla antes y pasa después
bien  test_secreto_viejo_no_sirve: falla antes y pasa después

Tu entrega:
bien  las piezas encajan. Falta lo que un programa no ve: seguí con la lista.
```

Al sacar una defensa falla solo su prueba. Hay una excepción: la de «La copia trae lo último» no se puede sacar sola, porque el commit siguiente tocó los mismos renglones. Git avisa `patch does not apply` y no cambia nada.

`git log -S utileria-azul-2019` muestra dos commits: el que trajo el caso y el que lo sacó. Es lo esperable: el valor sigue en el historial y ya no abre nada. El segundo comando no muestra ninguno.

**Lo que esto demuestra:** esos siete pedidos fallan y las diez tareas andan, en esta copia. **Lo que no:** que no haya otras fallas. En esta solución siguen abiertas la carpeta compartida, la cuenta de `gaspar`, las claves escritas tal cual, los pedidos de otra página, el tope de intentos, «Salir», y todo lo del agente y de `despliegue/`. Van en el plan, con quién las acepta mientras tanto.

## 8. Tres mensajes de un jueves

**Teo: tu cambio le cortó el trabajo.** El código compara el grupo de todas las cuentas, y las del equipo no tienen grupo: `None` es distinto de cualquier número. Falta mirar si es una cuenta de grupo. Las diez tareas pasan porque ninguna abre el detalle de un préstamo con la cuenta de Teo. **Primero**, que la entrega salga: volver atrás ese cambio, o corregirlo si lo podés probar antes de las diez. Volver atrás reabre la falla, así que es por un rato y se le avisa a Olga. Después, sumar a la prueba que Teo abre el préstamo, verla fallar con este código y recién ahí arreglarlo. Teo también puede anotar la entrega desde la lista, que sigue mostrando el botón. **Respuesta:** «Fue un cambio mío, no tu cuenta. Podés anotar la entrega desde la lista; te aviso cuando el detalle vuelva a abrir y lo haya probado con tu cuenta».

**Simón: es una parte.** El permiso dice quién lee el archivo. No dice que traiga todo, que se pueda restaurar, que esté en otro disco ni quién la abre si él falta. Las copias viejas, además, siguen con el permiso de antes. **Primero:** restaurar una en una carpeta vacía y compararla, y mirar los permisos de las viejas. **Respuesta:** «Lo que cambió es quién puede leerlas. Falta restaurar una para saber si sirve, y decidir quién la abre si vos no estás».

**Olga: el código, sí; la base, no.** Los arreglos del código no se tocaron. La cuenta de Gaspar se borró el martes y la base es del lunes: tiene que haber vuelto. También falta lo que se cargó desde el lunes. **Primero:** correr todas las pruebas y el uso normal en una copia de lo restaurado, y buscar a `gaspar` en `personas`. **Respuesta:** «Lo que arreglé en el programa sigue. La base volvió al lunes, así que la cuenta de Gaspar puede estar otra vez activa: lo miro ahora y te confirmo».

## Para profundizar: el despliegue

| Regla | Qué se lee | Cambio |
| --- | --- | --- |
| 1, el socket | `compose.yaml` le da a `web` el archivo `/var/run/docker.sock`. El `:ro` no ayuda: quien puede conectarse a ese socket puede mandarle órdenes a Docker, y eso equivale a ser `root` en la computadora | Sacar ese renglón. La web no lo necesita |
| 2, la cuenta | El `Dockerfile` no tiene `USER`, y `web` no dice `user:`, así que corre como `root` adentro del contenedor. `copias` sí lo dice | Crear una cuenta en la imagen y agregar `USER`, o `user:` en `compose.yaml` |
| 3, los permisos | `privileged: true` le da a `web` todos los privilegios del sistema | Sacarlo y poner `cap_drop: [ALL]`, como en `copias` |
| 5a, los puertos | `"8040:8040"` publica en todas las direcciones de la computadora, y Docker puede saltear las reglas de un firewall como UFW | `"127.0.0.1:8040:8040"` |
| 8, la escritura | `web` puede escribir en todo su sistema de archivos. El reglamento sí está montado `:ro` | `read_only: true`, y dejar escribible solo lo que usa: `datos` y, si hace falta, un `tmpfs` |
| 12, los secretos | `ENV PERCHA_SECRETO=…` queda guardado en la imagen, y lo lee quien la tenga. `COPY . .` también puede llevarse `web/secreto.txt` | Un secreto nuevo, fuera de la imagen, con `secrets:` de Compose; y un `.dockerignore`. Ese valor ya se vio: no alcanza con moverlo |

En la política, `servicio-web` puede hacer **todo** sobre `copias/*`, y su tarea es leer y cambiar los préstamos. Si alguien toma la web, puede borrar las copias junto con los datos: se pierde aquello con lo que ibas a recuperar. Se saca ese permiso completo. `servicio-copias` solo crea, y `persona-sistemas` lee copias y escribe datos porque su tarea es restaurar: las dos coinciden con lo que hacen.

**Lo que no se sabe leyendo:** qué valores usa de verdad quien lo corre, qué cuenta trae la imagen `percha-copias:1`, y si la web contesta. Tal como está, escucha en `127.0.0.1` adentro del contenedor, así que publicar el puerto no alcanzaría para llegar a ella.
