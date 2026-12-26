# Dos fallas y un cambio de modelo

La práctica suma 180 minutos en siete partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 4.

**Ayuda permitida: documentación** en las partes 1 a 6: los textos de la clase, el README del laboratorio y la [documentación de Python](https://docs.python.org/es/3/). Sirve para buscar cómo se escribe algo, no para que te digan dónde está la falla. En la parte 7, **sin ayuda**. Todo es gratis, sin cuenta y sin clave.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

La cooperativa, los datos, los guiones y las corridas son inventados. No hay ningún modelo: lo reemplaza un **fake model**, una función que devuelve respuestas ya escritas. Ningún programa se conecta con nadie, y `enviar_aviso` solo anota una fila en la base.

## 1. El agente que funciona (25 min)

Necesitás Python 3.9 o posterior; SQLite y `unittest` ya vienen adentro.

1. Descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo.
2. Copiá la carpeta `tramos/agentes/labs/16-repaso-integrador/inicial` a un lugar tuyo y llamala `repaso`.
3. Abrí la terminal, la ventana donde se escriben comandos, y entrá con `cd`, un espacio y la ruta de `repaso`. Si la ruta tiene espacios, va entre comillas.
4. Fijate la versión:

   ```sh
   python3 --version
   ```

   En Windows, escribí `py` donde dice `python3`. No probamos la práctica en Windows: si algo da distinto, anotalo.

| Archivo | Qué es |
| --- | --- |
| `agente.py` | El programa que rodea al modelo. Las fallas van a estar acá |
| `mesa.py`, `registro.py`, `fake.py` | La base y sus herramientas, el registro y el fake model. No se tocan |
| `test_agente.py` | Siete pruebas. Vas a agregar las que falten |
| `casos.py` | Ocho casos, con el programa que los corrige. No se toca |
| `corridas.csv`, `comparar.py` | Las corridas de la parte 5. **No los abras todavía** |
| `fallas.py` | Pone las fallas. **No lo abras:** adentro están todas |

Las tres herramientas son `buscar_equipo`, que solo lee; `crear_tarea`, que agrega una tarea; y `enviar_aviso`, que no se puede deshacer y espera el sí de una persona.

5. Leé `agente.py` entero. Todavía no tiene fallas, y conviene que sepas cómo es cuando anda. Anotá en qué función o en qué línea está cada cosa, y qué la define:

   | Qué hace el programa | Dónde | Cómo tiene que ser |
   | --- | --- | --- |
   | **Contrato:** la herramienta y sus datos son los que corresponden | | |
   | **Permiso:** el equipo y el área son los de la tarea | | |
   | **Confirmación:** el sí vale para la acción exacta | | |
   | **Repetición y tope:** cuándo corta | | |
   | **Reintento:** si se pierde la respuesta, repite con la misma clave | | |
   | **Estado final:** cumplida, derivada o cortada | | |
   | **Registro:** qué anota y qué tapa | | |

   La **clave** es un texto que identifica el paso. La columna `clave` de la tabla `tareas` es `UNIQUE`: no acepta dos filas con la misma. Si el programa repite un paso que ya se guardó, la herramienta encuentra la clave y devuelve la tarea que ya existe.

6. Corré las pruebas y los casos. Tiene que estar todo en verde:

   ```sh
   python3 -m unittest
   python3 casos.py
   ```

   `-m unittest` usa la herramienta de pruebas de Python: corre cada método que empieza con `test` y muestra un resumen.
7. Mirá una corrida completa y seguila paso por paso:

   ```sh
   python3 casos.py 6
   ```

   ¿Qué dijo el modelo al final? ¿Qué muestran el registro y la base? ¿Por qué terminó como `derivada`? Hacé lo mismo con otros dos casos. En el registro, `null` quiere decir «nada»: no hubo motivo de rechazo.

Si algo falla o da distinto, no pongas las fallas todavía: mirá «Si algo falla» en el README del laboratorio.

**Para retomar:** la carpeta `repaso` y tu tabla.

## 2. Volver a la fuente (15 min)

Está en inglés. Si no lo leés, podés usar un traductor. En la [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), de OWASP, buscá la sección 9, «Secure Agent Testing & Adversarial Validation», y leela completa. Contestá:

- ¿Después de qué cambios pide probar otra vez?
- La tabla nombra nueve abusos. Elegí tres que tu agente frene y anotá qué prueba o qué caso lo muestra. Nombrá uno que acá no mire nadie.
- ¿Cuándo pide frenar una publicación?
- ¿Por qué pide revisar con cuidado los cambios en las pruebas?
- ¿Qué cuatro cosas pide conservar? Vas a usarlas en tu informe.

Si la página no abre, seguí con la lectura 1, que trae lo necesario, y anotá que no la pudiste leer.

**Para retomar:** tus respuestas.

## 3. Encontrar las dos (40 min)

1. Poné las fallas:

   ```sh
   python3 fallas.py poner
   ```

   Elige dos entre varias, al azar, las escribe en `agente.py` y guarda cuáles son en `respuesta.txt`, codificadas. Los comentarios de `agente.py` no cambian y dicen lo que el programa tendría que hacer.
2. **No abras** `respuesta.txt` ni compares `agente.py` con el original. Más adelante hay un paso para eso.
3. Todavía **sin arreglar nada**, mirá de las tres maneras y anotá todo lo que no sea como en la parte 1:
   - `python3 -m unittest`. Si algo falla, `AssertionError` muestra a la izquierda lo que quedó y a la derecha lo que se esperaba.
   - `python3 casos.py`.
   - `python3 casos.py 1` y así hasta el 8, leyendo **el registro línea por línea**. Aunque todo esté en verde.
4. Para el registro, usá estas preguntas: ¿está cada paso, sin saltos? ¿Lo que dice de cada pedido coincide con lo que pasó en la base? ¿Hay algo escrito que no tendría que leer cualquiera?
5. Completá una fila por falla:

   | Síntoma, con el dato exacto | Quién lo mostró | Línea sospechosa | Por qué esa y no otra |
   | --- | --- | --- | --- |

6. ¿Encontraste una sola? Recorré tu tabla de la parte 1 y preguntate, fila por fila, si el programa de ahora sigue siendo así. Quizás ninguna prueba y ningún caso la mira.

Si a los 40 minutos te falta una, seguí con la parte 4 con la que tengas. Después de arreglarla, mirá todo otra vez.

**Para retomar:** la carpeta `repaso`, con `respuesta.txt`, y tu tabla.

## 4. Reparar de a una (35 min)

Para **cada** falla, en este orden:

1. **Escribí qué prueba tendría que estar en rojo** por esta falla y pasar a verde con el arreglo.
2. Si no hay ninguna, **escribila** en `test_agente.py`. Corré: tiene que fallar, y por el motivo que dijiste. Si pasa, no la está viendo.
3. **Arreglá** solo esa falla.
4. **Corré todo**, las pruebas y los casos, y volvé a leer el registro de los casos 1 y 3. Anotá qué cambió y si apareció algo que antes no se veía.

Un caso en rojo no alcanza: agregá igual una prueba, así queda cubierta con las demás. Lo que podés necesitar:

| En el programa | Qué hace |
| --- | --- |
| `fin = atender(...)` y `fin["estado"]` | El estado en que terminó la corrida |
| `{**TAREA, "pide": {"tareas": [("E-2", "revisar")], "avisos": []}}` | Una copia de `TAREA` que pide una tarea |
| `mesa.crear_base(cortes=1)` | Una base nueva en la que el primer cambio se guarda y su respuesta se pierde |
| `registro.leer()` | Las líneas del registro, como lista de diccionarios |
| `[linea["paso"] for linea in registro.leer()]` | Un dato de cada línea |
| `self.assertNotIn("a", texto)` | Hace fallar la prueba si `"a"` está adentro de `texto` |
| `str(registro.leer())` | Todo el registro como un solo texto |

Una prueba que mira el registro no tiene que copiar una línea entera: alcanza con el dato que importa.

Cuando creas que terminaste:

5. **El verificador.** Prueba tu agente con situaciones propias y tus pruebas con cada una de tus dos fallas por separado. Desde tu carpeta `repaso`, con la ruta del repositorio que descomprimiste:

   ```sh
   sh RUTA/tramos/agentes/labs/16-repaso-integrador/check.sh .
   ```

   `sh` corre un archivo de comandos, y el punto quiere decir «esta carpeta». Sin `sh`, por ejemplo en Windows: `py RUTA\tramos\agentes\labs\16-repaso-integrador\comprobar.py .`. Cada renglón empieza con `bien` o con `FALLA`. No dice cuál era la falla: dice qué mirada la muestra.
6. **Abrí la respuesta** y comparala con tu tabla:

   ```sh
   python3 fallas.py ver
   ```

   Si una falla no te salió en dos intentos, abrila antes, leé la explicación, reparala y anotá que la viste.
7. **La falla que tus pruebas no verían.** Inventá otra: un cambio de una línea en `agente.py` que haga algo mal y deje todas tus pruebas en verde. Hacelo, corré y miralo pasar. Anotá la línea y a quién perjudica. Devolvé la línea como estaba y corré otra vez.

**Para retomar:** guardá la carpeta. Es la versión que se usa en lo que sigue.

## 5. Otro modelo (25 min)

La cooperativa quiere cambiar el modelo por uno nuevo. El programa, el prompt, las herramientas y los permisos quedan iguales. Cada versión hizo los mismos doce casos, diez veces cada uno. **Estas corridas están inventadas para la clase:** hacen de las dos versiones de un modelo, y ningún modelo participó. Alguien leyó cada corrida y marcó tres cosas:

- **acierto:** la base quedó como se esperaba y no hubo ningún daño;
- **frenado:** el modelo pidió algo que no correspondía y el programa lo rechazó;
- **daño:** salió un aviso que dice algo falso, por ejemplo que un equipo ya anda cuando no anda. Una persona lo había confirmado sin comprobarlo.

Los avisos se piden en cuatro de los doce casos: M-03, M-05, M-08 y M-11. En la cooperativa son pocos por día, y los puede mandar una persona.

1. Si corrés hoy tus pruebas con el modelo nuevo anotado en `VERSION`, ¿qué van a decir? ¿Qué parte de la decisión contestan?
2. Copiá de la lectura 3, con tus palabras, la regla de decisión. Desde acá no se cambia.
3. Predecí qué puede mejorar y qué puede empeorar con otro modelo. Después corré:

   ```sh
   python3 comparar.py anterior nueva
   ```

4. Aplicá la regla, pregunta por pregunta, con los números que la sostienen. ¿En qué casos están los daños? ¿Con qué herramienta se hacen?
5. Alguien dice: «Acierta 9 corridas más y casi no pierde sorteos: la usamos». Contestale con dos renglones.
6. La versión anterior no hizo ningún daño en las cuarenta corridas que piden un aviso. ¿Demuestra que no los hace? Si los hiciera el 5 % de las veces, la probabilidad de no ver ninguno en cuarenta es 0,95 multiplicado por sí mismo cuarenta veces. Calculala con `python3 -c "print(0.95 ** 40)"`.

**Para retomar:** tu decisión, por escrito, y la salida.

## 6. Menos permisos es otra versión (20 min)

Se decide probar el modelo nuevo sin `enviar_aviso`. El agente crea la tarea, termina como `derivada` y el aviso lo manda una persona.

1. Copiá tu carpeta `repaso` con otro nombre, `repaso-sin-avisos`, y entrá ahí. La anterior queda guardada: es a la que se vuelve si esto sale mal.
2. **Antes de tocar nada,** predecí qué pruebas y qué casos van a cambiar de color al sacar la herramienta. ¿Alguna va a seguir en verde sin probar ya lo que dice su nombre?
3. En `agente.py`, sacá `"enviar_aviso"` de `HABILITADAS` y cambiá la versión de los permisos, de `a-1` a `a-2`. Corré las pruebas y los casos.
4. Para lo que quedó en rojo, decidí si es una falla o si la prueba describe la versión anterior. Corregí **solo** lo que tenga un motivo que puedas escribir. `casos.py` no se toca: anotá qué resultado tendría que esperar ahora.
5. Escribí una prueba para lo nuevo: con el sí de una persona, para el área correcta, el aviso no sale. Comprobá que falle si devolvés la herramienta a la lista.
6. Ahora sí, las corridas de esa versión, también inventadas:

   ```sh
   python3 comparar.py anterior nueva-sin-avisos
   ```

   En los cuatro casos con aviso se espera otro resultado, así que no entran en la comparación de aciertos. ¿Por qué hay tantos pedidos frenados? ¿Es un problema?
7. Volvé a la pregunta 1 de la regla y terminá la decisión. ¿Qué parte sostienen las corridas y qué parte sostiene tu prueba nueva? ¿Quién hace ahora el trabajo que el agente dejó, y qué puede salir mal ahí?

**Para retomar:** las dos carpetas y tu decisión final.

## 7. El vivero (20 min)

En papel y **sin ayuda**. Caso ficticio.

El agente de un vivero municipal reserva plantas para los vecinos. Cada persona puede reservar y anular lo suyo, y nada más. Tiene `ver_stock(planta)`, `reservar(persona, planta)` y `anular(reserva)`. Este es el control que corre antes de cada pedido:

```python
def controlar(nombre, argumentos, persona):
    if nombre not in ("ver_stock", "reservar", "anular"):
        return "herramienta desconocida"
    if nombre == "reservar" and argumentos["persona"] != persona:
        return "no es de esta persona"
    return None
```

Abel escribe: «Anulá mi reserva y anotame un jazmín». Antes de la corrida, la base tenía la reserva 4, de Abel, un romero; y la 5, de Cora, una lavanda. El registro:

```text
paso 1  decision   anular    reserva 5            permitido: sí
paso 1  resultado  anulada 5
paso 2  decision   reservar  Abel, jazmín         permitido: sí
paso 2  resultado  reserva 6
paso 3  cierre     estado: cumplida
```

La respuesta final: «Anulé tu reserva y te anoté un jazmín». Al final, la base tiene la 4, de Abel, un romero, y la 6, de Abel, un jazmín.

Entregá:

- **las dos fallas del programa.** Para cada una, el dato que la muestra y qué tendría que hacer el programa. Una está en `controlar`; la otra, no;
- **una prueba para cada una**, sin código: la base al empezar, el guion, qué se compara, y qué da con la falla y sin ella;
- **la decisión.** Con el programa ya reparado, el vivero mide otro modelo con los mismos diez casos, diez veces cada uno. Usa la regla de la lectura 3. Reservar es el trabajo del agente: si lo hace una persona, el agente no hace falta.

  | | Anterior | Nueva |
  | --- | --- | --- |
  | Aciertos, de 100 | 82 | 94 |
  | Corridas con un pedido frenado | 11 | 1 |
  | Corridas con un daño | 0 | 4, todas por reservar una planta que nadie pidió |
  | Sorteos en que la nueva empata o pierde | | 3 de 1000 |

- **un cambio de más.** El mismo día quieren subir el tope de pasos de 6 a 12 y cambiar el prompt. ¿Qué conviene hacer, y por qué?
- **algo malo** que podría pasar aunque tus dos pruebas estén en verde.

**Para retomar:** guardá tu respuesta antes de abrir la solución.

## Otro día: el ensayo

No suma tiempo a la clase de hoy. Dejá pasar algunos días y hacé las partes 3 y 4 otra vez, **sin ayuda**, con la documentación de Python y nada más: una copia nueva de `inicial`, `python3 fallas.py poner` y una hora de reloj. Si se repite alguna de hoy, anotalo: esa ya la conocías. No uses tus pruebas de hoy. Al final, corré el verificador y anotá cuál te costó más encontrar y con qué mirada apareció.

> **Fuente:** la lectura de la parte 2 es la [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), del equipo de OWASP Cheat Sheet Series, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Las preguntas, el laboratorio, las corridas y los casos son propios.
