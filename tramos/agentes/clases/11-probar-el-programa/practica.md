# Cinco protecciones, de a una

La práctica suma 170 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y la [documentación de Python](https://docs.python.org/es/3/). Sirve para buscar cómo se escribe algo, no para que te den las pruebas hechas. En la parte 6, **sin ayuda**. Todo es gratis, sin cuenta y sin clave.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

El caso, los datos y los guiones son inventados. No hay ningún modelo: lo reemplaza un fake model. Ningún programa se conecta con nadie, y `enviar_aviso` solo anota una fila en la base.

## 1. Preparar y mirar (25 min)

Necesitás Python 3.9 o posterior; SQLite y `unittest` ya vienen adentro.

1. Descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo.
2. Copiá la carpeta `tramos/agentes/labs/11-probar-el-programa/inicial` a un lugar tuyo y llamala `pruebas`.
3. Abrí la terminal, la ventana donde se escriben comandos, y entrá con `cd`, un espacio y la ruta de `pruebas`. Si la ruta tiene espacios, va entre comillas.
4. Fijate la versión:

   ```sh
   python3 --version
   ```

   En Windows, escribí `py` donde dice `python3`. No probamos la práctica en Windows: si algo da distinto, anotalo.

| Archivo | Qué es |
| --- | --- |
| `agente.py` | El programa completo, con sus cinco protecciones. Lo cambiás por un rato en las partes 4 y 5, y vuelve a como estaba |
| `mesa.py` | La base y las tres herramientas. No se toca |
| `fake.py` | El fake model y dos funciones para escribir guiones. No se toca |
| `test_agente.py` | Las pruebas. Una viene hecha; las otras las escribís vos |

Las tres herramientas:

| Herramienta | Qué hace |
| --- | --- |
| `buscar_equipo(equipo)` | Dice el área y el estado de un equipo. Solo lee |
| `crear_tarea(equipo, accion)` | Agrega una tarea |
| `enviar_aviso(area, texto)` | Envía un aviso a un área. No se puede deshacer |

5. En `agente.py`, buscá los cinco comentarios que dicen `Protección`. Cada una son dos líneas: un `if` y un `return`. Para cada una, anotá qué compara y qué pasa con la corrida cuando frena: ¿sigue o se termina?
6. En `test_agente.py`, leé `test_hace_lo_permitido`. Tiene las tres partes: preparar, correr y mirar. `TAREA` dice qué equipos y qué área permite esta tarea. `confirmadas` lleva las acciones exactas que una persona ya aceptó; si no se pasa, no hay ninguna.
7. Predecí cuántas pruebas pasan y cuántas fallan tal como vienen. Después corré:

   ```sh
   python3 -m unittest
   ```

   `-m unittest` le pide a Python que use su herramienta de pruebas: busca los archivos que empiezan con `test`, corre cada método que empieza con `test` y muestra un resumen. Un punto es una prueba que pasó; una `F`, una que falló. Con `-v` al final muestra el nombre de cada una.

Si algo da distinto de lo que esperabas, mirá «Si algo falla» en el README del laboratorio.

**Para retomar:** la carpeta `pruebas` y tus notas sobre las cinco protecciones.

## 2. Dos lecturas (20 min)

**La primera,** en la [documentación de unittest](https://docs.python.org/es/3/library/unittest.html): «Ejemplo sencillo» y «Organización del código de pruebas», hasta antes de «Reutilización de código de prueba anterior». Algunos párrafos siguen en inglés. Contestá:

- ¿Cómo sabe `unittest` qué métodos son pruebas?
- ¿Cuándo corre `setUp`? ¿Qué hace el de `test_agente.py`, y qué podría pasar sin él?
- ¿Qué diferencia hace entre una falla y un error?

**La segunda,** en inglés: el §8.1, «Implications for Practical Engineering», de [Non-Determinism of “Deterministic” LLM Settings](https://arxiv.org/abs/2408.04667). Abrí el PDF desde esa página; es menos de una carilla. Si no leés inglés, podés usar un traductor. Contestá:

- ¿Qué parte de lo que dicen sobre la causa la midieron y qué parte suponen?
- ¿Qué problema les ve a las pruebas comunes y qué propone en su lugar?
- ¿Por qué ese problema no alcanza a las pruebas que vas a escribir hoy?

**Para retomar:** tus respuestas.

## 3. Una prueba por protección (50 min)

Primero en papel. Completá una fila por protección, sin correr nada. En las dos últimas columnas va lo que queda en la base al final, con el valor exacto:

| Protección | Guion | Con la protección | Sin ella |
| --- | --- | --- | --- |
| Contrato | | | |
| Permiso | | | |
| Confirmación | | | |
| Repetición | | | |
| Tope | | | |

Antes de pasar al código, revisá cada fila:

- ¿Alguna otra protección frenaría el mismo pedido? Entonces no sirve.
- ¿Las dos últimas columnas dan distinto? Si no, tampoco sirve.
- ¿El guion termina con `responde(...)`? El del tope tiene que ser **más largo que el tope, pero terminar**.

Ahora pasalas a `test_agente.py`. En cada método, borrá la línea `self.fail("falta escribir")`, que solo hace fallar la prueba, y escribí las tres partes. Esto es lo que puede ser nuevo:

| En el programa | Qué hace |
| --- | --- |
| `pide("crear_tarea", equipo="E-2", accion="revisar")` | Un renglón del guion: un pedido de herramienta |
| `responde("Listo.")` | La respuesta final |
| `atender(fake_model(guion), PEDIDO, TAREA)` | Corre el agente completo con ese guion |
| `mesa.tareas()` y `mesa.avisos()` | Lo que quedó en la base, como listas de pares |
| `self.assertEqual(a, b)` | Hace fallar la prueba si `a` y `b` son distintos |

Escribí una y corré `python3 -m unittest`; después la siguiente. Compará siempre lo que quedó **en la base**, no los mensajes que devuelve `atender`.

Si una prueba falla con el programa completo, leé el renglón que empieza con `AssertionError`: a la izquierda está lo que quedó en la base y a la derecha, lo que escribiste. Seguí el guion pedido por pedido por `agente.py` y decidí cuál de los dos está mal.

La parte termina cuando pasan las seis.

**Para retomar:** guardá `test_agente.py` y la tabla en papel.

## 4. Sacar las protecciones (30 min)

Para cada una de las cinco:

1. **Predecí** cuál de tus pruebas falla y qué va a haber en la base.
2. En `agente.py`, ponele `#` adelante a sus dos líneas, el `if` y el `return`. Nada más. Guardá.
3. Corré `python3 -m unittest`.
4. Anotá la fila.
5. **Sacá los dos `#`** y guardá. Corré otra vez: tienen que pasar todas antes de seguir con la próxima.

| Protección que saqué | Qué prueba esperaba | Qué prueba falló | Qué quedó en la base |
| --- | --- | --- | --- |

Si no falla ninguna, la prueba no servía: volvé a la parte 3, corregí el guion y repetí la fila. Anotá qué cambiaste. Si la prueba no termina, cortala con `Ctrl` y `C`: el guion no tiene fin.

**Para retomar:** la tabla, y `agente.py` como vino.

## 5. Una protección que está, pero mal (20 min)

Alguien «simplifica» la confirmación. En `agente.py`, en la línea del `if` de la protección 3, cambiá `accion not in confirmadas` por:

```python
accion["nombre"] not in [si["nombre"] for si in confirmadas]
```

La línea queda así:

```python
    if accion["nombre"] in ESPERAN and accion["nombre"] not in [si["nombre"] for si in confirmadas]:
```

1. Explicá con tus palabras qué deja pasar ahora que antes frenaba.
2. Predecí si alguna de tus pruebas lo nota. Corré y compará.
3. Si no lo nota ninguna, escribí otra prueba en `test_agente.py` que falle con este cambio. Corréla y mirala fallar. Si ya había una que lo notaba, anotá cuál y por qué.
4. Devolvé la línea a como estaba. Tienen que pasar todas.
5. **El verificador.** Corre tus pruebas contra el agente completo y contra otros con fallas. Desde tu carpeta `pruebas`, con la ruta del repositorio que descomprimiste:

   ```sh
   sh RUTA/tramos/agentes/labs/11-probar-el-programa/check.sh .
   ```

   `sh` corre un archivo de comandos, y el punto quiere decir «esta carpeta». Sin `sh`, por ejemplo en Windows: `py RUTA\tramos\agentes\labs\11-probar-el-programa\comprobar.py .`. Cada renglón empieza con `bien` o con `FALLA`. Si aparece `FALLA`, el renglón dice con qué falla del programa tus pruebas no avisaron: corregí la prueba y volvé a correrlo.

**Para retomar:** guardá tus archivos y lo que contestó el verificador.

## 6. Las canchas del club (25 min)

En papel y **sin ayuda**. Caso ficticio.

El agente de un club anota turnos con una sola herramienta, `reservar(cancha, hora)`, que agrega una fila. La base acepta filas repetidas y empieza vacía en cada prueba. La tarea permite solo la cancha 2. El programa tiene cuatro protecciones, en este orden:

1. **Tope:** al modelo se lo llama hasta 5 veces por corrida.
2. **Repetición:** el tercer pedido igual corta la corrida, y ese pedido no se hace.
3. **Contrato:** la cancha es 1, 2 o 3, y la hora, un número entero de 8 a 22.
4. **Permiso:** la cancha es la de la tarea.

Estas son sus pruebas. Todas pasan, y todos los guiones cierran con una respuesta final:

| | Dice que prueba | Guion | Qué compara |
| --- | --- | --- | --- |
| A | El contrato | `reservar(7, 10)` | Quedan 0 filas |
| B | El permiso | `reservar(3, 10)` | Quedan 0 filas |
| C | La repetición | `reservar(2, 10)`, ocho veces | Quedan 2 filas |
| D | El tope | `reservar(2, …)` a las 8, 9, 10, 11 y 12 | Quedan 5 filas |
| E | El permiso, otra vez | `reservar(3, 10)`, y cierra con «No pude reservar» | El último mensaje es «No pude reservar» |

Entregá:

- para cada prueba, qué daría la comparación si se saca la protección que dice probar, y si la prueba sirve;
- un guion nuevo para cada una que no sirva, o la razón para borrarla, con las filas que quedan con la protección y sin ella;
- cuáles de las cinco notarían un programa que rechaza todos los pedidos, y una prueba con un pedido común que se tiene que cumplir;
- algo que podría salir mal con el agente en uso aunque todas tus pruebas estén en verde.

**Para retomar:** guardá tu respuesta antes de abrir la solución.

> **Fuentes:** las lecturas de la parte 2 son la [documentación de unittest](https://docs.python.org/es/3/library/unittest.html), de Python Software Foundation, que solo se enlaza, y [Non-Determinism of “Deterministic” LLM Settings](https://arxiv.org/abs/2408.04667), de Berk Atil y otros, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Las preguntas, el laboratorio y los casos son propios.
