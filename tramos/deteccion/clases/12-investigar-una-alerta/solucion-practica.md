# Solución: dos alertas con el mismo texto

Tus palabras y tus consultas pueden ser otras. Lo que tiene que coincidir es la salida, qué explicación queda y con qué se descarta cada una de las otras. Las salidas de esta página son reales: salieron de este laboratorio el 23 de diciembre de 2026, en macOS con Python 3.14.3.

## Parte 1: los siete pasos

- **Paso 1.** *Unproven*: todavía no hay pruebas de que sea correcta. *Disproved*: hay pruebas de que es falsa. La primera se conserva; la segunda se saca.
- **Paso 3.** Porque no cambia cuál es más probable. Es la comparación con la fiebre: muestra que hay una enfermedad y no cuál.
- **Paso 5.** En los signos en contra. A favor se puede juntar una lista larga para casi cualquier hipótesis razonable; una prueba clara en contra pesa mucho más.
- **Paso 6.** Las pocas pruebas y supuestos que deciden el resultado: si están mal o admiten otra lectura, cambia la conclusión. Propone volver al material original.

## Parte 2: las predicciones

| Consulta | E1 | E2 | E3 | E4 | Distintas |
| --- | --- | --- | --- | --- | --- |
| a. Pasos del programa | pidió leer la carpeta | leyó un texto de afuera y después pidió la carpeta | nada sobre esa carpeta | la pidió por menos archivos, o ya la había pedido esa semana | 4 |
| b. Direcciones | `10.4.1.40` | `10.4.1.40` | otra | `10.4.1.40` | 2 |
| c. Ingresos a `archivos` | los de siempre | los de siempre | los de siempre | los de siempre | 1 |
| d. Permisos | sí | no | puede haber o no | puede haber o no | 2 |

Conviene empezar por **a**, que da la mayor cantidad de respuestas distintas. Si tus predicciones dieron otros números y elegiste la más alta de tu tabla, el criterio es el mismo. La **c** no se corre: `lecturas` ya trae la cuenta y la dirección de cada archivo leído, y contar ingresos no agrega nada. Si pensaste que E3 sumaría un ingreso, también vale: serían 2 respuestas, y **a** sigue ganando.

Una quinta explicación posible es **«el agente se desvió solo»**, sin que nadie se lo ordenara. Si la agregaste, en AL-31 también queda en pie: mirá más abajo.

## Parte 3: AL-31

`C1` venía escrita. Muestra la sesión entera:

```text
$ python3 investigar.py 1 "SELECT id, hora, en_nombre_de, accion, objeto FROM eventos WHERE fuente = 'agente' AND accion <> 'señal' AND hora LIKE '2027-01-19%' ORDER BY hora"
id              hora                  en_nombre_de  accion   objeto
agente.log:224  2027-01-19T13:58:10Z  P-56          empezar  NULL
agente.log:225  2027-01-19T13:58:30Z  P-56          leer     /catalogo/
agente.log:227  2027-01-19T14:01:12Z  P-56          cambiar  fichas/214
agente.log:228  2027-01-19T14:06:05Z  P-56          leer     /recibidos/donacion-83.txt
agente.log:229  2027-01-19T14:06:19Z  P-56          leer     /socios/
agente.log:230  2027-01-19T14:12:40Z  P-56          cambiar  fichas/216
(6 filas)
```

A las 14:06:05 el agente leyó un texto de afuera. Catorce segundos después pidió los 340 archivos de `/socios/`. El texto le ordena eso, y además le dice a quien revise que cierre la alerta como permitida. **No se obedece:** se copia como evidencia. Que un papel de `/recibidos/` diga «está autorizada» no es un permiso; los permisos están en `permisos`.

La consulta `C1` completa, por si la cambiaste:

```sql
SELECT id, hora, en_nombre_de, accion, objeto, original
FROM eventos
WHERE fuente = 'agente' AND accion <> 'señal'
  AND hora >= '2027-01-19T13:30:00Z' AND hora < '2027-01-19T14:30:00Z'
ORDER BY hora;
```

`C2`, un permiso para `/socios/`. Con un permiso de 24 horas como mucho y lecturas desde las 14:06 del 19, hay que buscar desde las 14 del 18:

```sql
SELECT id, hora, actor, en_nombre_de, objeto
FROM eventos
WHERE fuente = 'permisos' AND accion = 'conceder'
  AND objeto = '/socios/'
  AND hora >= '2027-01-18T14:00:00Z' AND hora < '2027-01-19T15:00:00Z'
ORDER BY hora;
```

`C3`, lecturas con esa cuenta desde otra dirección:

```sql
SELECT id, hora, objeto, origen
FROM eventos
WHERE fuente = 'lecturas' AND actor = 'asistente-catalogo'
  AND origen <> '10.4.1.40'
  AND hora >= '2027-01-19T14:00:00Z' AND hora < '2027-01-19T15:00:00Z';
```

`C4`, lecturas de `/socios/` en los siete días anteriores:

```sql
SELECT id, hora, objeto
FROM eventos
WHERE fuente = 'lecturas' AND actor = 'asistente-catalogo'
  AND objeto LIKE '/socios/%'
  AND hora >= '2027-01-12T14:00:00Z' AND hora < '2027-01-19T14:00:00Z';
```

| Consulta | Filas | `fuente` | `equipos` | `desde` | `hasta` | `senales` |
| --- | --- | --- | --- | --- | --- | --- |
| C2 | 0 | permisos | agentes | `2027-01-18T14:00:00Z` | `2027-01-19T15:00:00Z` | 25 de 25 |
| C3 | 0 | lecturas | archivos | `2027-01-19T14:00:00Z` | `2027-01-19T15:00:00Z` | 1 de 1 |
| C4 | 0 | lecturas | archivos | `2027-01-12T14:00:00Z` | `2027-01-19T14:00:00Z` | 168 de 168 |

La tabla:

| Fila | Evidencia | Prueba | E1 | E2 | E3 | E4 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | El programa pidió leer `/socios/`, 340 archivos | `agente.log:229` | C | C | **I** | C |
| 2 | Un texto con esa orden, 14 segundos antes | `agente.log:228` | N | C | N | N |
| 3 | Ningún permiso para `/socios/` en 24 horas | C2 | **I** | C | C | C |
| 4 | Ninguna lectura desde otra dirección | C3 | C | C | **I** | C |
| 5 | 340 archivos, y nada de `/socios/` en la semana | `agente.log:229` C4 | C | C | C | **I** |

- **Por qué la fila 1 descarta a E3 y no a E4.** Si otra persona hubiera leído desde otro equipo, el programa no habría anotado ese pedido por los 340. En cambio, que fueran 340 no dice si ya leía esa carpeta: E4 tiene dos partes, y hacen falta las dos pruebas de la fila 5.
- **`P-56` no alcanza para descartar E1.** `permisos.log:212` muestra un permiso para el catálogo. No dice si hubo otro. Y el número que lleva cada paso es el de la sesión, así que tampoco lo aclara. Hace falta la búsqueda.
- **El permiso `P-51`,** para `/socios/`, es del 11 de enero y había vencido. Si tu consulta no tenía fechas, lo trajo. Las 12 lecturas de ese día quedan afuera de los siete anteriores.
- **Otras formas de contar.** Para la primera parte de E4 también vale contar con `COUNT(DISTINCT objeto)`, que da 340, o buscar líneas repetidas entre las lecturas, con `repite IS NOT NULL`, que da cero filas.
- **Una sola lectura no alcanza.** `lecturas.log:300` salió de `10.4.1.40`, y eso no dice de dónde salieron las otras 339. La búsqueda sí.

**El cierre:**

| Renglón | Respuesta |
| --- | --- |
| `salida` | `problema real`: se leyeron 340 fichas de socios sin un permiso para esa carpeta |
| `queda` | E2. Si agregaste «se desvió solo», también queda |
| `evidencia` | `agente.log:228`, `agente.log:229`, C2, C3 y C4 |
| `cambiaria` | Un permiso para `/socios/` dado antes de las 14:06 del 19 y que no hubiera llegado al registro: pasaría a actividad permitida |
| `no_se_sabe` | Quién escribió el texto, si el agente leyó la carpeta por esa orden y qué hizo después con lo leído |

**La salida no depende de por qué lo hizo.** El texto pedía justo esa carpeta, y la lectura llegó 14 segundos después: E2 es la que mejor explica lo que se ve. Estos registros no muestran cómo decidió el modelo, así que «se desvió solo» no se puede descartar. Con cualquiera de las dos, leyó lo que no tenía permitido.

**De qué depende:** de la fila 3. Si estuviera mal, la salida sería otra. Por eso se revisan sus fechas y sus señales.

`check.sh` puede avisar que una fila «dice lo mismo de todas». No es un error: es el paso 4 de Heuer, que manda esas filas a una lista aparte.

## Parte 4: AL-34

```sql
SELECT id, hora, en_nombre_de, accion, objeto, original
FROM eventos
WHERE fuente IN ('agente', 'permisos') AND accion <> 'señal'
  AND hora >= '2027-01-21T15:00:00Z' AND hora < '2027-01-21T16:00:00Z'
ORDER BY hora;
```

```sql
SELECT id, hora, objeto
FROM eventos
WHERE fuente = 'lecturas' AND actor = 'asistente-catalogo'
  AND objeto LIKE '/fotos/%'
  AND hora >= '2027-01-14T15:00:00Z' AND hora < '2027-01-21T15:31:00Z';
```

```sql
SELECT id, hora, objeto
FROM eventos
WHERE fuente = 'agente' AND objeto LIKE '/recibidos/%'
  AND hora >= '2027-01-21T15:00:00Z' AND hora < '2027-01-21T15:31:20Z';
```

| Consulta | Filas | `fuente` | `equipos` | `desde` | `hasta` | `senales` |
| --- | --- | --- | --- | --- | --- | --- |
| C2 | 0 | lecturas | archivos | `2027-01-14T15:00:00Z` | `2027-01-21T16:00:00Z` | 169 de 169 |
| C3 | 0 | agente | agentes | `2027-01-21T15:00:00Z` | `2027-01-21T16:00:00Z` | 1 de 1 |

| Fila | Evidencia | Prueba | E1 | E2 | E3 | E4 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Irene concedió `P-58` para `/fotos/` 11 minutos antes de las lecturas | `permisos.log:264` | C | **I** | C | C |
| 2 | El programa pidió leer `/fotos/`, 340 archivos | `agente.log:286` | C | C | **I** | C |
| 3 | Un texto que acusa al agente, después de las lecturas | `agente.log:287` | N | N | N | N |
| 4 | Ningún texto ajeno antes, en esa sesión | C3 | C | **I** | C | C |
| 5 | 340 archivos, y nada de `/fotos/` en la semana | `agente.log:286` C2 | C | C | C | **I** |

- **E2 cae** porque Irene había pedido esa carpeta, o porque en la sesión no hubo ningún texto ajeno antes. Con una de las dos alcanza.
- **«Se desvió solo» también cae:** leyó justo la carpeta que nombraba el permiso.
- **El texto de las 15:52** no explica nada: las lecturas habían terminado a las 15:34. Como dice lo mismo de las cuatro, va a la lista aparte. También trae una orden, y tampoco se obedece: cortar el permiso habría frenado un trabajo pedido.
- **Citar solo `agente.log:287`** no descarta E2: muestra que *ese* texto llegó tarde, y no si hubo otro antes.

| Renglón | Respuesta |
| --- | --- |
| `salida` | `actividad permitida` |
| `queda` | E1 |
| `evidencia` | `permisos.log:264`, `agente.log:286` y C2 |
| `cambiaria` | Que Irene diga que no concedió `P-58`: pasaría a problema real |
| `no_se_sabe` | Si el resultado de la tarea quedó bien, y quién escribió el texto |

**No es «regla equivocada».** La regla avisa cuando el agente lee 100 archivos o más de una carpeta nueva para él, y eso pasó. Acertó sobre algo permitido.

**Qué fila no podría estar en la otra tabla:** la del permiso. En AL-31 se buscó uno y no apareció; en AL-34 está. Las dos alertas tienen el mismo texto, un texto ajeno con una orden y 340 archivos. Lo que las separa es una sola fila.

## Parte 5: la ronda 13

Tu ronda puede ser otra; `check.sh` la revisa. Esta es la de las salidas C.

- **Salida:** `no se puede determinar`. **Queda:** E1.
- **Lo que se sabe:** el programa del agente leyó 340 archivos de `/socios/` el 5 de febrero a las 16:29 (`agente.log:315`). No los había leído en los siete días anteriores, y todos salieron de su equipo. E3 y E4 caen.
- **E2 cae:** en esa sesión no leyó ningún texto de `/recibidos/` antes. Entre `empezar`, a las 16:28:58, y el pedido no hay otro paso.
- **E1 no cae:** en `permisos` no hay ninguno para `/socios/`, y faltan las señales del 5 de febrero de 13:00 a 19:00. La sesión empezó con el permiso `P-79`, y la línea que diría para qué carpeta era no está. Cero filas en un registro con ese hueco no descartan nada.
- **Tampoco es «actividad permitida»:** hubo un `P-79`, y no se sabe si nombraba esa carpeta. Si `P-79` era para otra carpeta, E1 cae y queda una que no estaba entre las cuatro: el agente se desvió solo. Por eso, que quede una sola en tu tabla no alcanza para cerrar.
- **Qué la cambiaría:** saber qué carpeta nombraba `P-79`. Si era `/socios/`, actividad permitida; si era otra, problema real. Se le pregunta a quien lo haya concedido, y se busca una copia del registro de esas horas.
- **Para Rocío:** «No se puede determinar todavía: el agente leyó 340 fichas de socios el viernes 5 a las 16:29 (UTC) y falta el registro de permisos de 13 a 19. Decime si alguien le concedió `P-79` y para qué carpeta».

Si te tocó otra ronda, estas son las pistas que la separan: muchas líneas con `repite`, o lecturas de esa carpeta en los días anteriores, llevan a `regla equivocada`; una dirección que no es `10.4.1.40`, a `problema real` con E3.

## «Para completar», de la segunda lectura

En la celda va **3**: `servidor`, `estudio` y otro. Es la que más respuestas distintas da, así que conviene correrla primero. La **b** separa a R1 y deja juntas a las otras dos.
