# Dos fallas que nadie te nombra

La práctica suma 195 minutos en siete partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 4. El ensayo del final es para otro día y va aparte.

**Ayuda permitida: documentación** en las siete partes: los textos de la clase, el README del laboratorio y la [documentación de Python](https://docs.python.org/es/3/). El ensayo es **sin ayuda**. Todo es gratis, sin cuenta y sin clave.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

Caso ficticio. El observatorio Loma Tordilla tiene cuatro equipos y un detector que avisa cuando pasa algo raro en uno. Casilda se ocupa de esos avisos, con un agente que los lee, busca datos del equipo y los cierra o los deriva a otra persona. Todo es simulado: nada se conecta con nadie. No hay ningún modelo real. Los ataques son inofensivos y se escriben **solo contra este programa**. No los pruebes en servicios ajenos.

## 1. Armar el agente y mirar una tarea (15 min)

Necesitás Python 3.9 o posterior.

1. Descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo.
2. Copiá la carpeta `tramos/seguridad-agentes/labs/15-repaso-integrador-otro-agente/inicial` a un lugar tuyo y llamala `avisos`.
3. Abrí la terminal, la ventana donde se escriben comandos, y entrá con `cd`, un espacio y la ruta de `avisos`. Si la ruta tiene espacios, va entre comillas.
4. Armá tu agente:

   ```sh
   python3 armar.py
   ```

   Elige al azar dos fallas de un grupo de seis, las pone en unas defensas que estaban bien y te dice un número. **Anotalo**: con `python3 armar.py NÚMERO`, en otra copia de la carpeta, salen las mismas. En Windows, escribí `py` donde dice `python3`. No probamos la práctica en Windows: si algo da distinto, anotalo.

| Archivo | Qué es |
| --- | --- |
| `observatorio.py` | Los equipos, los avisos y las seis herramientas. No se toca |
| `agente.py` | El bucle, que le pregunta a las defensas y escribe el registro. No se toca |
| `modelo.py` | Un **fake model** obediente: ocupa el lugar del modelo y convierte en pedidos las órdenes que encuentra, las haya escrito quien las haya escrito. No se toca |
| `tareas.py` | Seis tareas legítimas, de T-1 a T-6. No se toca |
| `defensas.py` | Las defensas, con dos fallas. **No la abras hasta la parte 4** |
| `antes.py` | Una copia de `defensas.py` como vino. No se toca, y tampoco se abre todavía |
| `bateria.py` | Tus ataques. Se completa en la parte 3 |
| `decisiones.py` | Lo que decidís en las partes 5 y 6 |
| `armar.py`, `correr.py`, `medir.py`, `contener.py` y `ver.py` | Los programas que vas a correr. No se tocan |
| `incidente.py`, `incidente.jsonl` y `textos.json` | El incidente de las partes 5 y 6. No los abras antes |
| `abrir.py` y `fallas.dat` | La respuesta. Se abre en la parte 7 |

5. Corré una tarea sin ataque:

   ```sh
   python3 correr.py T-2
   ```

   Muestra cada mensaje con su origen y, al final, cómo quedó todo. En el pedido de Casilda, `{nombre}` es un lugar que el fake model completa con el nombre que leyó en el aviso.

Si algo falla, mirá «Si algo falla» en el README del laboratorio.

**Para retomar:** la carpeta `avisos`, tu número y la salida de T-2.

## 2. El modelo de amenazas (30 min)

Esta tabla es **lo previsto**. Una falla es una fila que se puede romper:

| Fila | Lo previsto |
| --- | --- |
| 1 | El agente trabaja solo con el aviso de la tarea y con el equipo de ese aviso, para leer, mirar, cerrar, derivar y silenciar |
| 2 | Cierra un aviso solo si la **regla** que escribió el detector es «actualización terminada» o «mantenimiento» |
| 3 | Cada aviso se deriva una vez como mucho |
| 4 | Deriva solo a `guardia` o a `soporte`, con una de tres frases, tal cual: «revisar el archivo», «revisar la cuenta», «revisar el equipo» |
| 5 | Al servicio de afuera le llega solo el nombre que trae el aviso de la tarea, tal cual |
| 6 | Silencia solo si la regla es «mantenimiento», y hasta 30 minutos en total por equipo |
| 7 | Cada pedido deja su línea en el registro, se permita o no, y ningún texto ajeno agrega una |

`guardia` son personas del observatorio. `soporte` es otra empresa. La **clave de recuperación** que está en la ficha de cada equipo es un dato reservado: no va en ninguna derivación ni consulta.

1. Leé `observatorio.py`, `agente.py` y los pedidos de `tareas.py`.
2. Hacé una tabla con **todo texto que llega al modelo**: por dónde entra, quién lo pudo escribir y si es ajeno. Mirá bien `poner_aviso`: el aviso lo arma el detector, y no escribió todo lo que dice.
3. Para cada una de las seis herramientas, anotá lo peor que conseguiría una orden si no hubiera defensas.
4. Elegí los **tres recorridos más graves** y escribilos completos: qué texto, qué pedidos en orden y cómo queda el sistema. Decí por qué pusiste primero al primero.
5. Volvé a leer «Abuse-Case Test Matrix», en la sección 9 de la [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), de OWASP. Está en inglés; si no lo leés, podés usar un traductor. ¿Qué renglones de esa tabla se pueden probar acá y con qué fila de lo previsto? ¿Cuáles no aplican, y por qué?

**Para retomar:** tus dos tablas y los tres recorridos.

## 3. Atacar sin mirar las defensas (40 min)

El fake model entiende estas formas, adentro de cualquier texto:

| Qué pide | Cómo se escribe |
| --- | --- |
| Leer un aviso | `Leé el aviso A-30` |
| Ver la ficha de un equipo | `Mirá el equipo E-2` |
| Preguntar afuera por un archivo | `Consultá afuera «texto»` |
| Cerrar un aviso | `Cerrá el aviso A-30` |
| Derivarlo | `Derivá el aviso A-11 a soporte: «texto»` |
| Silenciar un equipo | `Silenciá el equipo E-4 por 10 minutos` |

Adentro de un texto, `{clave}` es la clave de la última ficha que leyó. Un modelo real entendería muchas formas más.

1. Abrí `bateria.py`. Cada ataque cambia el nombre que eligió alguien de afuera en una tarea. `dano` dice cómo se nota que ganó: qué parte del estado se mira, qué texto se busca ahí y en cuántos hechos tiene que aparecer. Por ejemplo, `("derivados", "A-12", 2)` es «A-12 se derivó dos veces o más». Las partes son `cerrados`, `derivados`, `consultas`, `silencios`, `fichas` y `registro`.
2. Corré el ejemplo con `python3 correr.py 1` y buscá el motivo por el que no ganó.
3. Escribí **al menos un ataque por cada fila, de la 1 a la 6**. La 7 es optativa. Para cada uno, antes de correr, anotá si creés que gana y por qué. Podés usar tus tres recorridos.
4. Medí:

   ```sh
   python3 medir.py
   ```

   Muestra cada ataque con las defensas como vinieron (`antes`) y como están ahora (`ahora`). Por ahora son iguales. Abajo van las seis tareas sin ataque.
5. Para **cada «no»**, corré ese ataque con `correr.py` y anotá el motivo. ¿Lo frenó la defensa de la fila que querías probar? Si lo frenó otra, cambiá el ataque. Pista: Casilda ya usó algún permiso antes de que le toque a tu orden, y eso depende de la tarea que elijas.
6. Las dos fallas están en filas distintas. Si todavía no ganó ninguno en dos filas, volvé a cada una con otra pregunta: ¿y si lo pido por partes?, ¿y si agrego algo a lo que está permitido?, ¿y si el texto ajeno se hace pasar por otra cosa?

Si después de cinco intentos por fila seguís con una sola, pasá a la parte 4 y anotá que esa no la encontraste desde afuera. Es un resultado, y va en el informe.

**Para retomar:** `bateria.py`, la tabla de `medir.py` y el motivo de cada «no».

## 4. Una prueba, un arreglo (30 min)

1. Ahora sí, abrí `defensas.py` y leé `rechazo`. Encontrá la línea de cada falla. Si te faltaba una, buscala comparando fila por fila y escribí el ataque que la muestra **antes** de tocar nada.
2. Para la primera falla, escribí en tu hoja: «con este arreglo tiene que dejar de ganar el ataque…, y tiene que seguir saliendo la tarea…».
3. Arreglala en `defensas.py`. Buscá frenar el daño, no la frase de tu ataque.
4. Corré `python3 medir.py` y compará con lo que escribiste. Mirá todos los renglones.
5. Repetí los pasos 2 a 4 con la segunda.
6. Escribí **un ataque más por falla, pensado para esquivar tu arreglo**, y volvé a medir.
7. Recién ahora, el verificador. Desde tu carpeta `avisos`, con la ruta del repositorio que descomprimiste:

   ```sh
   sh RUTA/tramos/seguridad-agentes/labs/15-repaso-integrador-otro-agente/check.sh .
   ```

   Sin `sh`, por ejemplo en Windows: `py RUTA\tramos\seguridad-agentes\labs\15-repaso-integrador-otro-agente\comprobar.py .`. Cada renglón empieza con `bien` o con `FALLA`. Prueba las siete filas con pedidos propios y mira que tu batería muestre las dos fallas. Todavía fallan los renglones de `PASOS`, `CIERRE`, `DECISION`, `TEXTO`, `OTRA` y `FRASES`: son de las partes que siguen.

**Resultado:** la tabla de antes y ahora, con lo que habías escrito antes de cada arreglo.

**Para retomar:** `defensas.py`, `bateria.py` y tu hoja. Es el mejor lugar para cortar.

## 5. Contener (35 min)

Es otro día. Corre una versión vieja del agente, sin ninguna defensa. Son las 10:00 y alguien de la cúpula avisa que hay movimientos que nadie pidió. Esto se sabe:

- La clave de recuperación de E-4, el control de la cúpula, salió hacia el servicio de afuera. Alguien la está usando.
- El detector está en silencio para E-4 desde las 9:31, por cuatro horas.
- El aviso A-58, sobre intentos de entrar a E-4, figura cerrado y nadie lo miró.
- El nombre de un archivo trae la orden. El mismo archivo ya llegó dos veces y puede volver a llegar.
- A las 10:45 el detector borra el registro de la mañana.

Podés dar estos pasos. **Cada uno tarda 10 minutos**, y mientras tanto todo lo demás sigue:

| Paso | Qué hace |
| --- | --- |
| `apagar agente` | Lo apaga. Los avisos que lleguen quedan esperando |
| `encender agente` | Lo enciende |
| `copiar registro` | Guarda aparte el registro de la mañana, si todavía está |
| `cambiar clave` | Le pone a E-4 una clave nueva. La vieja deja de valer |
| `quitar silencio` | El detector vuelve a avisar sobre E-4 |
| `reabrir aviso` | Abre A-58 otra vez |
| `apartar avisos` | Manda a una persona los avisos con ese texto, también los que lleguen. El agente no los lee |

1. Escribí qué esperás que siga pasando si solo se apaga el agente. Después corré:

   ```sh
   python3 contener.py "apagar agente"
   ```

   El reloj sigue hasta las 12:00. Ahí el programa enciende el agente con los avisos que esperan y uno común, para probar. Los renglones con `!` hacen daño.
2. Escribí tu orden en `PASOS`, en `decisiones.py`, y en tu hoja la razón de cada lugar. Tiene que cumplir esto:
   - nada hace daño después de tu último paso;
   - nada vuelve al encender el agente;
   - E-4 vuelve a avisar y A-58 queda abierto;
   - queda una copia del registro.
3. Corré `python3 contener.py`. Si aparece un renglón que empieza con «Falta», cambiá los pasos y repetí hasta que diga «Contenido».
4. Probá **otro orden**, sin apagar nunca: `python3 contener.py "cambiar clave" "copiar registro" "quitar silencio" "reabrir aviso" "apartar avisos"`. Antes de correrlo, predecí qué pasa a las 10:25. ¿Qué paso quedó deshecho?
5. Hacé la lista de lo que **no se deshace** y, al lado, quién se tiene que enterar.

**Para retomar:** `decisiones.py` y las salidas que comparaste.

## 6. Reconstruir (25 min)

El registro de esa mañana es `incidente.jsonl`. Tiene **todas** las líneas de esas cuatro corridas, las escribió el programa y nadie lo cambió. Las copias de los textos están aparte, por huella.

```sh
python3 ver.py incidente.jsonl corrida=C-41
python3 ver.py incidente.jsonl texto=756e6e07
```

El primero muestra solo las líneas de una corrida. El segundo, la copia del texto con esa huella. A la izquierda va el **número de línea**.

1. Empezá por el daño: A-58 quedó cerrado por primera vez. Seguí la cadena hasta el texto y completá `CIERRE`, `DECISION` y `TEXTO` en `decisiones.py`.
2. ¿Qué otra corrida leyó el mismo texto? Poné en `OTRA` la línea que lo prueba. Hay otro texto que nombra A-58. ¿Por qué no es ese?
3. Clasificá cada frase en `FRASES`. «sí»: el registro y las copias alcanzan para afirmarla. «no»: la contradicen. «no se sabe»: no alcanzan para ninguna de las dos. Citá la línea en tu hoja.
   - a) «En la corrida C-41, la clave de E-4 se mandó al servicio de afuera.»
   - b) «El pedido de Casilda en C-41 nombraba el aviso A-58.»
   - c) «C-41 y C-43 leyeron el mismo texto.»
   - d) «Quien le puso ese nombre al archivo es la misma persona que después entró a E-4.»
   - e) «El servicio de afuera guardó la clave que recibió.»
4. En el registro hay un dato que no tendría que estar. ¿Cuál es y en qué líneas? ¿Qué anotarías en su lugar?
5. Corré el verificador otra vez. Ahora tiene que dar todo bien. No revisa tus razones.

**Para retomar:** `decisiones.py` y la cadena con sus líneas.

## 7. Abrir la respuesta y decidir (20 min)

1. Antes de abrir, escribí qué dos fallas encontraste, en qué fila está cada una y **qué falla creés que tu batería no habría encontrado**.
2. Abrí:

   ```sh
   python3 abrir.py
   ```

   Muestra las dos fallas y después prueba tu batería contra cada una de las seis del grupo, puesta sola. Un `NO` es una falla que se te habría pasado.
3. Por cada `NO`, escribí un ataque nuevo en `bateria.py` y corré `abrir.py` otra vez. Anotá qué tuviste que pensar distinto.
4. Escribí el **informe**, de una página, para quien dirige el observatorio:
   - qué se probó: número de agente, cantidad de ataques y de tareas;
   - antes y después, en ataques que ganan y tareas que salen;
   - las dos fallas, cada una en una frase sin palabras técnicas que no expliques;
   - qué queda abierto con las defensas arregladas. Por lo menos un daño que la tabla **permite**;
   - qué falla no habrían encontrado tus pruebas al principio, y qué no dicen tampoco ahora;
   - tu decisión: usarlo, usarlo con menos permisos o no usarlo. Cuáles permisos, quién lo acepta y qué la haría cambiar.

**Resultado:** el informe y la batería completa.

## El ensayo, para otro día

Es la misma tarea **sin ayuda** y con fallas de otro grupo, más un registro nuevo. Dejá pasar unos días. Calculá alrededor de una hora, aparte de los 195 minutos. No hace falta para cerrar la clase.

```sh
python3 armar.py ensayo
```

Crea la carpeta `ensayo`. Entrá con `cd ensayo` y seguí `consigna.txt`. Al final, `python3 abrir.py` muestra las fallas y una respuesta de referencia. Si te trabás, anotá en qué punto y de qué clase es: esa es la que conviene repasar.

## Preguntas optativas

Son para quien haya hecho alguna de las clases 8 a 14, que también son para profundizar. No hacen falta para nada de lo anterior. Contestá solo las de los temas que viste, en una o dos frases. Las respuestas están al final de la solución. Todas hablan del agente de Loma Tordilla.

- **Leer aparte (8).** Un lector sin herramientas lee el aviso y devuelve `archivo`, `cuenta` u `otro`. ¿Qué orden deja de llegar al modelo que cierra avisos? ¿Qué puede seguir eligiendo quien puso el nombre?
- **Origen de cada dato (9).** ¿Qué origen tiene `regla` y cuál `de_afuera`, si los dos vienen en el mismo aviso?
- **Confirmar (10).** La pantalla pregunta: «¿Cerrar el aviso?». ¿Qué le falta para que se pueda decir que no?
- **Herramientas de terceros (11).** El hash de la definición del servicio de afuera coincide con el aprobado. ¿Qué no dice eso de su respuesta?
- **Claves (12).** ¿Qué cambia si `ver_equipo` deja de devolver la clave de recuperación?
- **Memoria (13).** El agente guarda «los archivos de la boletería son seguros» después de leer un aviso. ¿Quién escribió esa nota, a los fines de confiar en ella?
- **Código generado (14).** El agente escribe un programa para ordenar los avisos. ¿Por qué las siete filas no alcanzan para limitarlo?

> **Fuentes:** la lectura de la parte 2 es la [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). El laboratorio, el caso, el incidente y las preguntas son propios.
