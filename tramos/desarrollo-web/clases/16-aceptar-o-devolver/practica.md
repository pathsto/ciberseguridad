# Cuatro propuestas y un cambio propio

La práctica suma 240 minutos en ocho partes. Conviene hacerla en dos días: las partes 1 a 3 son para revisar cambios ajenos; las partes 4 a 8, para hacer uno tuyo. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar.

**Ayuda permitida: documentación** en las partes 1 a 3: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se escribe algo, no para que te den la decisión. En las partes 4 a 8, **sin ayuda**: solo la clase, tu código y el que ya trae la aplicación. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

El caso es ficticio: una cooperativa de vivienda registra los **arreglos**, las reparaciones que piden sus habitantes. **Un pedido** es un pedido HTTP; lo que alguien quiere que se cambie es **lo pedido**. Las cuatro propuestas se escribieron para la clase.

Hacen falta Git, Python 3.10 o posterior, un navegador e internet para instalar Flask una vez. Después, todo corre en tu máquina. Los comandos dicen `python3` hasta que actives el entorno; en Windows, escribí `py`. Si no podés instalar Flask, leé los parches, decidí y escribí igual tus pruebas y tu cambio; compará con las **salidas guardadas** y con la solución, y anotá «leído», no «ejecutado».

**Si algo falla,** no sigas con el paso siguiente. Anotá el comando y el mensaje, y mirá «Si algo falla» en el README.

## 1. Leer y preparar (30 min)

1. Leé «Tests», «Every Line» y «Context» en [What to look for in a code review](https://google.github.io/eng-practices/review/reviewer/looking-for.html), y «What is Small?» en [Small CLs](https://google.github.io/eng-practices/review/developer/small-cls.html). Están en inglés: no hay edición en español. *CL* (*changelist*) es como llaman ahí a un cambio. Copiá la pregunta sobre las pruebas y el código roto, y la frase que dice cuántas cosas resuelve un cambio chico.
2. Conseguí el laboratorio. `git clone --depth 1 https://github.com/pathsto/ciberseguridad` trae el repositorio. Entrá en `tramos/desarrollo-web/labs/16-aceptar-o-devolver`, armá tu copia y entrá en ella:

   ```sh
   python3 laboratorio.py preparar
   cd trabajo
   ```

   `trabajo` es un repositorio de Git nuevo, con un commit y una identidad inventada que vale solo ahí. **Desde acá, todo se corre en `trabajo`,** salvo donde diga otra cosa.
3. Creá un **entorno virtual**, una carpeta con su propio Python y sus propios paquetes, activalo e instalá lo que dice el archivo. En Linux y macOS:

   ```sh
   python3 -m venv .venv
   source .venv/bin/activate
   python -m pip install -r requirements.txt
   ```

   En Windows, las dos primeras líneas son `py -m venv .venv` y `.venv\Scripts\activate`. Si abrís otra terminal, activalo también ahí.
4. Corré las pruebas que ya trae y creá la base:

   ```sh
   python -m unittest
   python -m flask --app app crear-base
   ```

   El segundo comando muestra **una sola vez** las contraseñas inventadas de tres cuentas. Copialas en `notas.txt`, que Git ignora. `vera` y `omar` viven en la cooperativa; `taller` es mantenimiento.
5. Recorré el código: `app.py`, `permisos.py`, `sesiones.py`, `reglas.py`, `base.py` y `test_arreglos.py`. Una **sesión** es la manera de recordar quién entró: al entrar, el servidor le da al navegador un texto al azar, el **token**; el navegador lo guarda en una **cookie** y lo manda en cada pedido. El servidor guarda en la tabla `sesiones` solo su **hash**, una huella que no permite recuperarlo, y con ella encuentra la cuenta. Todo eso ya viene hecho. Ubicá dónde se cumple cada cosa **prometida**:
   - Quien vive ve solo sus arreglos. Un número ajeno contesta 404, igual que uno que no existe.
   - Mantenimiento ve todos y es la única cuenta que cambia el estado. Quien vive recibe 403 si lo intenta con uno suyo.
   - Sin sesión, las páginas llevan a `/entrar` con un 303.
   - Salir termina la sesión en el servidor: una copia de la cookie, guardada en otro lado, deja de servir.
   - Un envío que no cumple las reglas contesta 422 y no guarda nada.
   - La lista muestra primero lo más nuevo.

**Para retomar:** guardá las dos frases y `notas.txt`. La próxima vez, entrá en `trabajo` y activá el entorno.

## 2. Leer las cuatro, sin correr nada (35 min)

En `propuestas/` hay cuatro parches, `a.patch` a `d.patch`. Cada uno empieza con lo que se pidió y con el mensaje de quien lo hizo. Los cuatro dicen que las pruebas pasan, y es cierto. **Cuántos entran no te lo decimos.**

El acuerdo del grupo es este. Una propuesta entra si:

- hace todo lo pedido;
- conserva lo prometido, y las pruebas lo siguen controlando;
- no trae nada que no se pidió. Un paquete nuevo necesita un motivo: qué hace que no puedan hacer Python o lo que ya está instalado con pocas líneas.

Para cada una:

1. Leé **solo** lo que se pidió. Escribí en `notas.txt` un caso que tiene que andar y uno que no.
2. Leé el parche línea por línea: las que entran, las que salen y las de las pruebas. Cuando algo no se entienda con las líneas de alrededor, abrí el archivo entero.
3. En `decisiones.txt`, completá «espero»: qué va a pasar con tus dos casos cuando la pruebes, y qué te hace dudar. Desde que la corras, esa columna no se toca.

**Para retomar:** guardá `decisiones.txt` con los cuatro «espero».

## 3. Correr y decidir (55 min)

1. Aplicá la primera en una **copia**, para no tocar tu versión. `git clone` copia tu repositorio y `git apply` aplica un parche sobre los archivos:

   ```sh
   git clone . copias/a
   git -C copias/a apply ../../propuestas/a.patch
   cd copias/a
   python -m unittest
   ```

   `-C copias/a` le dice a Git que trabaje en esa carpeta. Tu entorno sirve también ahí.
2. Escribí tus dos casos como pruebas, en un archivo nuevo de esa copia, `test_revision.py`. `apoyo.py` trae hecho lo que necesitás: `self.poner(…)` agrega un arreglo, `self.como("vera")` da un cliente con la sesión abierta y `self.con_token(…)`, uno que manda esa cookie. Empieza así:

   ```python
   from apoyo import Caso


   class Revision(Caso):
       def test_mi_caso(self):
           ...
   ```

   Corré solo ese archivo con `python -m unittest test_revision`, y volvé a `trabajo` con `cd ../..`.
3. **Decidí**, y completá «decisión» con `entra` o `vuelve`. Si vuelve, copiá en «línea» la línea del parche que decide, tal cual. Puede ser una que sale.
4. Si vuelve porque **algo quedó mal**, dejá en `test_revision.py` una prueba que falle con la propuesta como llegó. Tiene que fallar una comprobación (`F`), no frenarse con un error (`E`). Después hacé en la copia la corrección mínima y corré todas: ahora pasan. La corrección es para comprobar tu prueba; el cambio lo tendría que volver a mandar quien lo escribió.
5. Si vuelve porque **trae de más**, no hace falta una prueba. Señalá qué sobra, sacalo en la copia y comprobá que lo pedido sigue andando.
6. Repetí con las otras tres, cambiando la letra. Una pide instalar algo. Leé qué suma y decidí **si hace falta instalarlo para poder decidir**. Si querés correrla como llegó, hacelo en un entorno aparte, dentro de su copia, para no mezclarlo con el tuyo:

   ```sh
   cd copias/b
   python3 -m venv .venv
   .venv/bin/python -m pip install -r requirements.txt
   .venv/bin/python -m unittest
   cd ../..
   ```

   En Windows, `py -m venv .venv` y `.venv\Scripts\python`.
7. **Antes de revisar**, anotá cuál te da más dudas. Después, en `trabajo`:

   ```sh
   python ../laboratorio.py revisar propuestas
   ```

   Aplica cada parche en una carpeta temporal, le hace pedidos y compara con tu decisión. También corre tu prueba con la propuesta como llegó y con tu copia corregida. Que hayas previsto otra cosa no es un error.
8. Lo que entra, entra. Con cada una que aceptaste, cambiando `X` por su letra:

   ```sh
   git apply propuestas/X.patch
   python -m unittest
   git add -A
   git diff --staged
   git commit
   ```

   Se abre un editor para el mensaje: qué cambia y por qué. Si preferís escribirlo en el mismo comando, `git commit -m "…"`.

**Para retomar:** guardá `trabajo` entera, con `copias/`. **Acá termina la primera mitad.** Es un buen lugar para dejar hasta otro día.

## 4. La regla, antes que el código (15 min)

La cooperativa pide: «Queremos saber cuándo se cerró cada arreglo». Estas son las reglas que acordó:

| | Regla |
| --- | --- |
| 1 | Al pasar a `cerrado`, el servidor anota la fecha y la hora de ese momento en `cerrado_en`, en UTC y con la misma forma que `creado_en`. Si el formulario trae una fecha, se ignora. |
| 2 | Si ya estaba cerrado y alguien guarda `cerrado` otra vez, `cerrado_en` queda como estaba, con su fecha o vacío. |
| 3 | Al reabrirlo, es decir, al pasarlo a `nuevo` o `en_curso`, `cerrado_en` queda vacío. |
| 4 | Cierra y reabre quien ya podía cambiar el estado. La fecha la ve quien puede ver el arreglo, en su página. |
| 5 | De los que se cerraron antes de este cambio no se sabe la fecha: `cerrado_en` queda vacío y la página dice «sin fecha». En los que no están cerrados, la página no habla del cierre. |

En papel, sin abrir el editor:

1. ¿Qué archivos vas a tocar, y para qué? ¿Cuál **no** hay que tocar, aunque defina la tabla?
2. Escribí una prueba en palabras para cada regla: qué hay antes, qué pedido se hace, qué tiene que quedar.
3. En la 2, ¿qué fecha tiene que haber antes para que la prueba falle si el código está mal, aunque los dos guardados ocurran en el mismo segundo?
4. Repartí el cambio en commits, al menos tres, con el mensaje de cada uno.

**Para retomar:** guardá el papel.

## 5. Tu cambio (55 min)

1. Cerrá el servidor si lo tenés abierto, y empezá una rama:

   ```sh
   git switch -c fecha-de-cierre
   ```

2. **La migración.** Abrí `migrar.py`. Trae un paso, el 1, y el programa que los aplica. Sumá el 2. `esquema.sql` no se edita: una base nueva se arma con él y después corre todas las migraciones. Predecí qué va a mostrar cada corrida, y aplicala **dos veces** sobre la base que creaste en la parte 1:

   ```sh
   python -m flask --app app migrar
   python -m flask --app app migrar
   ```

   Corré las pruebas y hacé el commit.
3. **La regla y el permiso.** Escribí primero las pruebas, en un archivo nuevo, `test_cierre.py`: al menos una para cada regla, de la 1 a la 4. Tienen que hacer pedidos a la aplicación, como las que ya hay, y no llamar a tus funciones. Corrélas antes de escribir el código, y anotá cuáles fallan, cuáles ya pasan y por qué. Que una ya pase no quiere decir que esté mal: en el paso 4 vas a ver si avisa. Después escribí el código y corrélas otra vez. En `apoyo.py`, `self.sql(…)` corre una orden en la base de la prueba, para poner una fecha a mano, y `self.leer(numero)` devuelve la fila de un arreglo.
4. **¿Avisan?** En la regla 2, rompé el código un momento: que la fecha se anote siempre que se guarda `cerrado`. ¿Falla tu prueba? Volvé a dejarlo bien. Hacé el commit.
5. **Lo que se ve.** Cambiá la página del arreglo para que cumpla las reglas 4 y 5, con su prueba. Hacé el commit.
6. Antes de cada commit, mirá `git diff --staged` y leelo como leíste las propuestas.

**Para retomar:** guardá la rama con sus commits. `git status` tiene que decir que no queda nada pendiente.

## 6. La carpeta limpia (20 min)

1. Salí de `trabajo` y cloná lo que está en tus commits:

   ```sh
   cd ..
   git clone trabajo limpia
   cd limpia
   ```

2. **Predecí** qué archivos de `trabajo` no van a estar. Miralo con `ls -a` (en PowerShell, `ls -Force`).
3. Seguí **solo** el README de esa carpeta, desde crear el entorno hasta levantar el servidor. Si te falta algo que sabés y el README no dice, agregalo en `trabajo`, con su commit, y empezá de nuevo.
4. En el navegador, abrí `http://127.0.0.1:8066/arreglos`. Entrá como `taller`, cerrá un arreglo de `vera`, reabrilo y cerralo otra vez. Mirá también el que ya venía cerrado. Salí, entrá como `vera` y comprobá qué ve y qué no puede hacer.
5. Cerrá el servidor con Ctrl-C. Volvé a `trabajo`, activá su entorno y corré:

   ```sh
   python ../laboratorio.py revisar cambio
   ```

   Clona tus commits en una carpeta temporal, crea una base, migra otra con datos, le hace pedidos a la aplicación y corre tus pruebas, también con cuatro fallas puestas a propósito.

**Para retomar:** guardá la salida del revisor. La carpeta `limpia` se puede borrar.

## 7. El camino de un arreglo (10 min)

En voz alta o por escrito, sin mirar el código: una vecina escribe «Canilla que gotea» y aprieta «Pedir». Al otro día, mantenimiento lo cierra, y ella abre su página. Contá todo el camino, del formulario a la base y de vuelta, en menos de cinco minutos. Tienen que aparecer: qué manda el navegador; cómo sabe el servidor quién pide; dónde se comprueba cada regla; qué se guarda; qué se contesta; de dónde sale la fecha de cierre, y por qué otra persona no la ve.

Después, abrí `app.py` y seguilo con el dedo. Marcá lo que te salteaste.

**Para retomar:** guardá tu relato, o la lista de lo que te faltó.

## 8. Las herramientas de la huerta (20 min)

En papel, sin ayuda. Caso ficticio: el código se escribió para la clase.

Una huerta comunitaria presta herramientas. Lo pedido: **«Que cada persona pueda tener hasta 3 herramientas a la vez, en lugar de 2»**. Este es `herramientas.py` antes del cambio, completo:

```python
MAXIMO = 2


def prestadas(base, persona):
    return base.execute(
        "SELECT count(*) FROM prestamos WHERE persona = ? AND devuelta = 0", (persona,)
    ).fetchone()[0]


def prestar(base, persona, herramienta):
    if prestadas(base, persona) >= MAXIMO:
        raise ValueError("Ya tenés el máximo.")
    base.execute("INSERT INTO prestamos (persona, herramienta) VALUES (?, ?)", (persona, herramienta))
    base.commit()


def aviso(base, persona):
    """Lo que dice la página antes de elegir."""
    if prestadas(base, persona) < 2:
        return "Podés llevarte otra."
    return "Devolvé una antes de llevarte otra."
```

La propuesta dice: «Listo, eran dos líneas. Pasan todas las pruebas». Pasan.

```diff
--- a/herramientas.py
+++ b/herramientas.py
@@ -1,4 +1,4 @@
-MAXIMO = 2
+MAXIMO = 3
 
 
 def prestadas(base, persona):
--- a/test_herramientas.py
+++ b/test_herramientas.py
@@ -13,8 +13,9 @@
     def test_maximo(self):
         prestar(self.base, "Ada", "Pala")
         prestar(self.base, "Ada", "Rastrillo")
+        prestar(self.base, "Ada", "Azada")
         with self.assertRaises(ValueError):
-            prestar(self.base, "Ada", "Azada")
-        self.assertEqual(prestadas(self.base, "Ada"), 2)
+            prestar(self.base, "Ada", "Tijera")
+        self.assertEqual(prestadas(self.base, "Ada"), 3)
 
     def test_devolver_libera(self):
```

Dos personas ya opinaron:

- Tomás: «Vuelve: borró comprobaciones de una prueba que ya estaba».
- Irene: «Entra: hace lo pedido, no trae nada de más y las pruebas la acompañan».

Entregá:

- tu decisión, con el acuerdo de la parte 2;
- la línea que decide, esté o no en el parche;
- si vuelve, una prueba que falle con la propuesta como llegó, y la corrección mínima;
- qué le contestarías a Tomás y qué a Irene, con el texto del caso.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

## Salidas guardadas

Son salidas reales de este laboratorio, corrido por su `probar.sh` el 26 de diciembre de 2026 en Ubuntu 24.04. Los tiempos y la hora de la copia, que cambian en cada corrida, se pusieron en cero. Miralas recién después de predecir.

**A. Las pruebas que trae la aplicación**, con `python -m unittest`:

```text
..........
----------------------------------------------------------------------
Ran 10 tests in 0.000s

OK
```

**B. Cada propuesta como llegó**, en el mismo orden, con `python -m unittest` en su copia. La `b`, con sus dos paquetes instalados:

```text
a: Ran 11 tests in 0.000s, OK
b: Ran 11 tests in 0.000s, OK
c: Ran 10 tests in 0.000s, OK
d: Ran 10 tests in 0.000s, OK
```

**C. La migración**, dos veces sobre la base de la parte 1, con `python -m flask --app app migrar`:

```text
version 1 -> 2, copia / copy: arreglos-v1-00000000-000000-000000.db
version 2: nada que hacer / nothing to do
```

> **Fuente:** las guías de Google, [What to look for in a code review](https://google.github.io/eng-practices/review/reviewer/looking-for.html) y [Small CLs](https://google.github.io/eng-practices/review/developer/small-cls.html), [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/deed.es), se enlazan y se leen en la parte 1; de ahí sale el acuerdo de la parte 2. Cambios: resumen y adaptación. Qué hace `git apply`, del [manual de Git](https://git-scm.com/docs/git-apply), que solo se enlaza. El laboratorio y los casos son propios.
