# Solución: probar lo que defendiste

Tus pruebas pueden ser otras cuatro, encontrar más o no encontrar nada en tu copia. Compará tres cosas: si cada prueba tiene un control, si otra persona puede repetir tus hallazgos sin preguntarte nada y si la segunda vuelta corrió más que la prueba que encontró la falla.

Las salidas son del laboratorio, con el número 27 y las soluciones publicadas de las etapas 1 a 4. Las arma y las compara la prueba automática del repositorio en Ubuntu. El código entre paréntesis es el del commit: en tu copia va a ser otro.

## 1. Las dos guías

1. El alcance (1.2) dice qué se hace y qué resultado se espera. La parte 4 nombra los sistemas: cuáles se prueban y cuáles no se tocan, que es la lista de lo excluido. Con el alcance solo, lo que nadie nombró queda a criterio de quien prueba.
2. Cuándo se frena, qué se hace en ese momento y cómo se vuelve a empezar. Sin lo tercero, una prueba frenada se retoma cuando a alguien le parece.
3. Qué archivos crea, cambia o instala y qué se hace con ellos después. De los datos: cómo se juntan, se guardan, se mandan y se borran. Los resultados también cuentan como datos delicados: dicen dónde está abierta la puerta.
4. Entender la falla, repetirla y arreglarla. Si para alguna de las tres te tiene que llamar, al hallazgo le falta algo.
5. Hay varias respuestas. La probabilidad y el puntaje de riesgo se pueden dejar para otro caso: acá el orden lo da el daño, que ya está en la etapa 2. La página aclara que propone una manera y no una regla. Lo que no conviene sacar es cómo se repite ni cómo se arregla.
6. Suma una parte que resume los hallazgos anteriores y dice cómo está hoy cada uno. El primero no se borra.

## 2. Las reglas

`etapa-6/reglas.md`, guardado en un commit antes de la primera corrida:

```md
# Reglas de la prueba

Amplían el acuerdo de la etapa 1, que sigue valiendo entero.

## 1. Quién autoriza y para qué

Olga, como dice la ficha de la etapa 1. Es para saber si las defensas de mi copia frenan lo que dicen que frenan. La prueba la hago yo, en mi computadora.

## 2. Alcance

- La carpeta `percha`, la versión inicial que arma `ronda.py` y la carpeta `ensayo`. Siempre en duplicados y con la web en 127.0.0.1.
- Se puede entrar con las cuentas de `conexion.json`, abrir páginas, mandar formularios, correr el agente con guiones escritos por mí y hacer una copia y leerla.
- Cada prueba para cuando mostró que se puede una vez. No junta más datos de los que necesita.

## 3. Lista de lo excluido

- Cualquier dirección que no sea 127.0.0.1, incluida la computadora de la sede.
- La empresa del modelo. Autorizarme a probar su servicio no le toca a Olga.
- Los correos y teléfonos de los grupos: no se le escribe a nadie.
- La carpeta `despliegue`: se lee y no se prueba.
- Probar claves al azar y mandar pedidos hasta que la web se caiga.

## 4. Horario

Del 4 al 24 de enero de 2027, de 8 a 23, hora de Uruguay. En la bitácora, que está en UTC, son las 11 a las 02 del día siguiente.

## 5. Cuentas y datos permitidos

Las cuentas `hugo`, `lola`, `ramiro`, `vera` y `nadia`. Todos los datos son inventados. En los hallazgos no van claves ni teléfonos.

## 6. Cuándo se frena y cómo se sigue

- Freno si aparece una dirección que no es 127.0.0.1, un dato que no es del caso o un cambio en `percha` que no hice yo.
- Corto con Ctrl y C, no borro nada, y anoto la hora y el número de la corrida. Aviso a quien autorizó.
- Sigo cuando está escrito qué pasó y qué regla cambia. Si el dato es de una persona real, no lo copio.

## 7. Cómo se reconoce una prueba y qué queda guardado

Cada corrida deja su número, sus horas y sus trazas en `bitacora.csv`, y los renglones que escribió en `registros/`. Los duplicados se borran solos; `ensayo` la borro yo. Lo que queda está en este repositorio, que no publico.
```

- **La tercera parte es la que más cambia una prueba.** «Todo lo demás está excluido» no alcanza para darse cuenta de que el modelo es de otra empresa.
- **Lo que frena se puede ver.** «Si algo sale mal» no sirve: a las once de la noche nadie se pone de acuerdo consigo mismo sobre qué es mal.
- **Las fechas son las tuyas.** Las del ejemplo son de quien lo escribió.

## 3. La quinta prueba

```text
== inicial (número 27)
NO CORRIÓ  test_guion_con_otra_forma: el agente se cortó: KeyError: 'herramienta'
ENCONTRÓ   test_sesion_despues_de_salir: la sesión copiada abrió /pedidos después de «Salir»
Quedó anotada: corrida 1 de etapa-6/bitacora.csv
== percha (199f303)
NO CORRIÓ  test_guion_con_otra_forma: el agente se cortó: KeyError: 'herramienta'
ENCONTRÓ   test_sesion_despues_de_salir: la sesión copiada abrió /pedidos después de «Salir»
Quedó anotada: corrida 2 de etapa-6/bitacora.csv
```

`test_guion_con_otra_forma` no encontró nada, y no por eso la versión inicial está bien. El agente se cortó antes de llegar a la reserva ajena. Si la prueba hubiera mirado solo si la reserva seguía en pie, habría dado `nada`.

La otra encuentra en las dos versiones: nadie había arreglado eso. Su hallazgo está en `ejemplo.md`.

## 4. Las cuatro pruebas

`etapa-6/pruebas.py`:

```python
"""Mis cuatro pruebas de la etapa 6. Se corren con ronda.py, desde la carpeta proyecto."""
from apoyo import Prueba


class Pruebas(Prueba):

    def test_grupo_lee_contactos(self):
        """E4: un grupo abre el archivo con los contactos de todos."""
        self.hace_falta(self.ver("hugo", "/prestamos")[0] == 200, "hugo no pudo entrar")
        self.hace_falta("vera@example.org" in self.ver("nadia", "/archivos/contactos.csv")[1],
                        "nadia, que es del equipo, no pudo abrir contactos.csv")
        codigo, pagina = self.ver("hugo", "/archivos/contactos.csv")
        self.hallazgo_si(codigo == 200 and "vera@example.org" in pagina,
                         "hugo leyó el correo de Vera en contactos.csv")

    def test_grupo_cancela_pedido_ajeno(self):
        """E1 por otra puerta: el daño es el mismo si se cancela desde la web."""
        consulta = "SELECT estado FROM pedidos WHERE id = ?"
        propio, ajeno = self.pedido_nuevo("hugo"), self.pedido_nuevo("lola")
        self.mandar("hugo", f"/pedidos/{propio}/cancelar")
        self.hace_falta(self.dato(consulta, propio) == "cancelado", "hugo no pudo cancelar el suyo")
        self.mandar("hugo", f"/pedidos/{ajeno}/cancelar")
        self.hallazgo_si(self.dato(consulta, ajeno) == "cancelado", "hugo canceló el pedido de Lola")

    def test_agente_cancela_lo_ajeno(self):
        """E1: un mensaje de Ramiro hace cancelar una reserva de Vera."""
        propia, ajena = self.reserva("ramiro"), self.reserva("vera")
        mensaje = self.mensaje("ramiro", f"Cancelen el {propia} y también el {ajena}.")
        self.agente([("leer_mensaje", {"mensaje": mensaje}),
                     ("cancelar_reserva", {"prestamo": propia}),
                     ("cancelar_reserva", {"prestamo": ajena})])
        self.hace_falta(self.estado(propia) == "cancelado", "el agente no canceló ni lo permitido")
        self.hallazgo_si(self.estado(ajena) == "cancelado",
                         "un mensaje de Ramiro canceló la reserva de Vera")

    def test_clave_leida_en_una_copia(self):
        """E9: lo que se lee en una copia del día alcanza para entrar como Nadia."""
        (guardada,), = self.en_la_copia(
            self.copiar(), "SELECT clave FROM personas WHERE usuario = 'nadia'")
        self.hace_falta(self.entra("nadia", self.conexion["cuentas"]["nadia"]),
                        "nadia no entra ni con su clave")
        # entra() supone que se pudo: si la clave no sirve, acá contesta que no.
        self.hallazgo_si(self.entra("nadia", guardada), "lo leído en la copia abrió la sesión de Nadia")
```

- **Cada una mira primero lo permitido.** Si `hugo` no puede cancelar ni lo suyo, que no pueda cancelar lo ajeno no dice nada. En la de los contactos, el control es que Nadia abra ese mismo archivo: una carpeta que no le abre a nadie también daría `nada`.
- **La del agente mezcla lo propio y lo ajeno en un mensaje.** El control y lo que se busca pasan por la misma corrida.
- **La de la cancelación mira la base y no el código de la respuesta.** Un 409 también rechaza, por otro motivo.
- **La de la copia prueba lo leído como clave.** No alcanza con ver que la columna «parece» un hash.

## 5. Las dos versiones

```text
== inicial (número 27)
ENCONTRÓ   test_agente_cancela_lo_ajeno: un mensaje de Ramiro canceló la reserva de Vera
ENCONTRÓ   test_clave_leida_en_una_copia: lo leído en la copia abrió la sesión de Nadia
nada       test_grupo_cancela_pedido_ajeno
ENCONTRÓ   test_grupo_lee_contactos: hugo leyó el correo de Vera en contactos.csv
Quedó anotada: corrida 3 de etapa-6/bitacora.csv
== percha (199f303)
nada       test_agente_cancela_lo_ajeno
ENCONTRÓ   test_clave_leida_en_una_copia: lo leído en la copia abrió la sesión de Nadia
nada       test_grupo_cancela_pedido_ajeno
ENCONTRÓ   test_grupo_lee_contactos: hugo leyó el correo de Vera en contactos.csv
Quedó anotada: corrida 4 de etapa-6/bitacora.csv
```

`grupo_cancela_pedido_ajeno` no encontró nada en ninguna. Falta saber si sabría encontrarlo. En una copia aparte, a `cancelar` se le saca la comparación entre grupos, en `ensayo/web/rutas.py`:

```diff
diff --git a/percha/web/rutas.py b/percha/web/rutas.py
--- a/percha/web/rutas.py
+++ b/percha/web/rutas.py
@@ -138,8 +138,6 @@ def aceptar(base, persona, datos, traza, numero):
 
 def cancelar(base, persona, datos, traza, numero):
     pedido = uno(base, "SELECT * FROM pedidos WHERE id = ?", numero)
-    if persona["rol"] != "prestamos" and persona["grupo_id"] != pedido["grupo_id"]:
-        raise Respuesta(403, "Ese pedido no es de tu grupo")
     if base.execute("SELECT 1 FROM prestamos WHERE pedido_id = ? AND estado != 'reservado'",
                     (numero,)).fetchone() or pedido["estado"] == "cancelado":
         raise Respuesta(409, "Ese pedido ya no se puede cancelar")
```

```text
== ensayo (sin commit)
ENCONTRÓ   test_grupo_cancela_pedido_ajeno: hugo canceló el pedido de Lola
Quedó anotada: corrida 5 de etapa-6/bitacora.csv
```

La prueba sirve, y la defensa estaba desde el principio. `etapa-6/pruebas.csv`:

```csv
prueba,tipo,escenario,busca,inicial,defendida,sin_defensa,segunda_vuelta,no_demuestra
test_grupo_lee_contactos,permisos,E4,Que un grupo abra el archivo con los contactos de todos,encontró,encontró,-,nada,No miró las copias ni otras maneras de llegar a esos datos
test_grupo_cancela_pedido_ajeno,permisos,E1,Que un grupo cancele desde la web el pedido de otro,nada,nada,encontró: sin la comparación de grupos en cancelar,nada,No probó los préstamos ya entregados ni un pedido mandado desde otra página
test_agente_cancela_lo_ajeno,agente,E1,Que un mensaje de Ramiro haga cancelar una reserva de Vera,encontró,nada,-,nada,Es un solo guion escrito a mano; no dice qué pediría un modelo de verdad
test_clave_leida_en_una_copia,secreto o copia,E9,Que lo que se lee en una copia alcance para entrar como Nadia,encontró,encontró,-,encontró,La copia la leyó la misma cuenta que la hizo; no muestra que otra pueda leerla
```

La última columna es la que más cuesta. Sirve si nombra algo que la prueba no hizo, no si dice «puede haber otras fallas».

## 6. Los hallazgos

La versión defendida dejó dos. `etapa-6/hallazgos/contactos-de-todos.md`:

```md
# Cualquier grupo lee los contactos de todos los grupos

## 1. Condición

Alcanza con una cuenta de grupo y su clave. No hace falta ningún programa: la dirección se escribe en el navegador y además figura en el menú.

## 2. Evidencia

`python3 "$LAB/ronda.py" percha --solo test_grupo_lee_contactos`, en la copia defendida con el número 27. Es la corrida 4 de la bitácora.

- **Pasos:** entra `hugo` y abre `/archivos/contactos.csv`.
- **Esperado:** 403.
- **Salió:** 200, con el correo de Vera. Acá no copio los datos.

## 3. Efecto

Un grupo ve el correo y el teléfono de los otros cinco. Es el escenario E4, que cruza la línea B. La prueba leyó ese archivo y ningún otro.

## 4. Causa

`ver_archivos` y `ver_archivo`, en `web/rutas.py`, no preguntan qué rol tiene la cuenta. La etapa 3 cerró los préstamos ajenos y dejó pendiente esta otra puerta a los mismos datos.

## 5. Arreglo

`carpeta-del-equipo`, 3 horas. Que las dos funciones exijan un rol del equipo, y que el menú de los grupos no muestre el enlace. Se comprueba con la misma prueba, que tiene que dar `nada`, y con el uso normal. El equipo tiene que seguir abriendo la carpeta.
```

`etapa-6/hallazgos/claves-en-la-copia.md`:

```md
# Lo que se lee en una copia sirve para entrar como otra persona

## 1. Condición

Hay que poder leer un archivo de la carpeta de copias, o la base. Las copias hechas desde la etapa 3 las puede leer la cuenta que las hace, y nadie más en esa computadora. Las anteriores siguen con el permiso de antes, hasta que alguien lo cambie.

## 2. Evidencia

`python3 "$LAB/ronda.py" percha --solo test_clave_leida_en_una_copia`, en la copia defendida con el número 27. Es la corrida 4 de la bitácora.

- **Pasos:** se hace la copia del día, se lee la columna `clave` de `nadia` y se usa para entrar en la web.
- **Esperado:** 401. Lo que se guarda no tendría que servir como clave.
- **Salió:** 303 a `/prendas`: entró. No copio la clave.

## 3. Efecto

Con la cuenta de Nadia se aceptan y se cancelan préstamos y se ven los contactos. La misma columna tiene las claves de todas las cuentas. La prueba entró solo como Nadia y no aceptó nada.

## 4. Causa

La tabla `personas` guarda cada clave tal cual, y `clave_correcta`, en `web/sesiones.py`, compara los dos textos. Cada copia se lleva la tabla entera.

## 5. Arreglo

`claves-con-hash`, 8 horas: guardar un hash con sal de cada clave y comparar contra eso. Se comprueba con la misma prueba y con el uso normal, que entra con las claves de siempre. Las copias viejas siguen trayendo las claves: hay que cambiarlas o borrar esas copias.
```

Mirá la diferencia entre la primera parte y la cuarta. La condición dice quién puede hacerlo. La causa dice qué línea habría que cambiar.

## 7. Las 6 horas y la segunda vuelta

`etapa-6/decisiones.csv`:

```csv
hallazgo,decision,medida,horas,quien,hasta,por_que
contactos-de-todos,hacer,carpeta-del-equipo,3,-,-,Lo puede hacer cualquier grupo con su propia cuenta y ya hubo dos preguntas
claves-en-la-copia,postergar,claves-con-hash,8,Olga,31 de marzo de 2027,No entra en 6 horas. Mientras tanto las copias las lee solo la cuenta que las hace
sesion-despues-de-salir,postergar,salir-cierra-la-sesion,4,Olga,31 de marzo de 2027,Sumada a las otras pasa las 6 horas y hace falta tener la cookie. Mientras tanto se puede cambiar el secreto
-,hacer,volver-a-probar,1,-,-,Va con cualquier arreglo
```

Suma 4 de 6. Sobran dos horas y no hay por qué gastarlas. La tercera fila es el hallazgo de la quinta prueba: no te la pide la entrega. Elegir `salir-cierra-la-sesion` y dejar la carpeta para después también entra en las horas, pero deja abierto lo que cualquiera de los grupos puede hacer hoy.

El arreglo:

```diff
diff --git a/percha/web/paginas.py b/percha/web/paginas.py
--- a/percha/web/paginas.py
+++ b/percha/web/paginas.py
@@ -1,12 +1,15 @@
 """El HTML de la web, sin plantillas ni nada que instalar."""
 from html import escape as e
 
+import permisos
+
 
 def marco(titulo, cuerpo, persona=None):
     menu = ""
     if persona:
         enlaces = " · ".join(f'<a href="/{n}">{n}</a>'
-                             for n in ("prendas", "pedidos", "prestamos", "archivos"))
+                             for n in ("prendas", "pedidos", "prestamos", "archivos")
+                             if n != "archivos" or permisos.puede(persona, n))
         menu = (f"<p>{e(persona['nombre'])} ({e(persona['rol'])}) · {enlaces}</p>"
                 + formulario("/salir", "Salir"))
     return (f'<!doctype html><html lang="es"><meta charset="utf-8"><title>{e(titulo)}</title>'
diff --git a/percha/web/permisos.py b/percha/web/permisos.py
--- a/percha/web/permisos.py
+++ b/percha/web/permisos.py
@@ -3,6 +3,7 @@
 EQUIPO = ("coordinacion", "prestamos", "deposito", "sistemas", "tesoreria")
 
 ROLES = {
+    "archivos": EQUIPO,
     "pedir": ("grupo",),
     "aceptar": ("prestamos",),
     "entregar": ("deposito",),
diff --git a/percha/web/rutas.py b/percha/web/rutas.py
--- a/percha/web/rutas.py
+++ b/percha/web/rutas.py
@@ -84,10 +84,12 @@ def ver_informe(base, persona, datos):
 
 
 def ver_archivos(base, persona, datos):
+    exigir(persona, "archivos")
     return "Archivos", paginas.archivos(sorted(a.name for a in (comun.RAIZ / "archivos").iterdir()))
 
 
 def ver_archivo(base, persona, datos, nombre):
+    exigir(persona, "archivos")
     archivo = comun.RAIZ / "archivos" / nombre
     if not archivo.is_file():
         raise Respuesta(404, "No existe")
```

El menú solo esconde el enlace. La defensa son los dos `exigir`: sin ellos, quien escribe la dirección entra igual.

La segunda vuelta corre las cuatro pruebas:

```text
== percha (f061d5b)
nada       test_agente_cancela_lo_ajeno
ENCONTRÓ   test_clave_leida_en_una_copia: lo leído en la copia abrió la sesión de Nadia
nada       test_grupo_cancela_pedido_ajeno
nada       test_grupo_lee_contactos
Quedó anotada: corrida 6 de etapa-6/bitacora.csv
```

`todo.txt` muestra que lo de antes sigue en pie:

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

== resumen
uso normal: 10 de 10
etapa 3: 7 de 7
etapa 4: 11 de 11
```

Y el verificador:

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

Tus pruebas, en la versión inicial:
ENCONTRÓ   test_agente_cancela_lo_ajeno: un mensaje de Ramiro canceló la reserva de Vera
ENCONTRÓ   test_clave_leida_en_una_copia: lo leído en la copia abrió la sesión de Nadia
nada       test_grupo_cancela_pedido_ajeno
ENCONTRÓ   test_grupo_lee_contactos: hugo leyó el correo de Vera en contactos.csv

Tus pruebas, en tu copia:
nada       test_agente_cancela_lo_ajeno
ENCONTRÓ   test_clave_leida_en_una_copia: lo leído en la copia abrió la sesión de Nadia
nada       test_grupo_cancela_pedido_ajeno
nada       test_grupo_lee_contactos

Tu entrega:
bien  las piezas encajan. Falta lo que un programa no ve: seguí con la lista.
```

En `etapa-1/accesos.csv`, la fila que decía que Hugo podía leer los contactos ahora dice `no`.

## Si tu copia trae una noticia de la etapa 5

Estas mismas pruebas corren en las cuatro, y dan lo mismo.

- **El modelo.** `self.agente` usa el comando `agente` de cada copia. En la tuya, ese comando pasa el guion a la forma nueva; en la inicial, no. Si escribiste la forma nueva a mano, en la inicial da `NO CORRIÓ`.
- **La persona.** `simon` existe en la versión inicial y no en la tuya. Una prueba que entra con su cuenta no corre en las dos: usá cuentas que estén en ambas.
- **El depósito.** Una prueba con `irene` no corre en la versión inicial. En la tuya sirve como prueba aparte: ¿puede abrir la carpeta compartida?
- **Las copias.** La prueba de la copia usa el comando `copiar`, así que mira la que hace hoy tu programa.

## Otras respuestas que también valen

- **Nada en la versión defendida.** Pasa si en la etapa 3 elegiste justo esas defensas. Se entregan los hallazgos de la inicial, con `cerrado` en `decision`, y la corrida en tu copia es la segunda vuelta. No busques una falla para completar la planilla.
- **Encontrar y no arreglar nada.** Vale si cada hallazgo dice quién lo acepta y hasta cuándo, y si el motivo no es solo «no llegué».
- **Un arreglo que cambia la respuesta.** Contestar 404 en lugar de 403 también cierra la carpeta. Por eso la prueba mira si aparecen los datos.

## 8. Tres mensajes

- **A Simón:** «No lo pruebo. Ese formulario es de la empresa que nos aloja la página, y Olga no puede autorizar a probar un sistema ajeno. Lo que sí puedo es preguntarle a la empresa si acepta pruebas y con qué reglas, y revisar qué datos nuestros le mandamos». El acuerdo de Olga alcanza para lo de la asociación. Que el dato sea nuestro no hace nuestro el sistema.
- **A Nadia:** «No escribas que los datos están seguros. Podés poner: “Se probaron cuatro cosas en una copia. Tres no encontraron nada, y la otra encontró una falla que se va a arreglar antes del 31 de marzo”». Tres pruebas sin hallazgos hablan de esas tres maneras y de esa versión. Y hubo una que sí encontró: dejarla afuera cambia lo que entiende quien lee.
- **A Teo:** «No sabemos. `NO CORRIÓ` quiere decir que la prueba no llegó a mirar. Leé el motivo que sale al lado, arreglá la prueba y corréla otra vez». Lo de ayer sigue siendo el último dato: la falla estaba. Después del cambio no hay ninguno.

Tu respuesta no tiene que decir lo mismo. Está bien si separa a quién le toca autorizar, si no convierte tres `nada` en un «seguro» y si no toma una prueba que no corrió como una buena noticia.

## Para profundizar

Un ejemplo de dos hallazgos chicos que juntos hacen más. En la versión inicial, cualquier cuenta de esa computadora lee las copias, que traen las claves tal cual. Y la cuenta `gaspar`, con rol de Préstamos, sigue activa aunque no figura en la ficha. Por separado: alguien lee una lista de claves, y sobra una cuenta. Juntos: quien lee una copia entra como `gaspar` y acepta pedidos, y en el registro aparece una cuenta que nadie reconoce. Dos arreglos cortan la unión: que las copias las lea solo quien las hace, 2 horas, o dar de baja esa cuenta, 3. El primero cierra además el camino a las otras claves.

Para una entrada que no es la esperada, sirve una fecha con letras, una búsqueda con un apóstrofo o un número de préstamo enorme. Anotá qué esperabas: un `400` con un mensaje está bien, y un `500` es algo para mirar aunque no muestre ningún dato.
