# Solución: tres sospechas y una semana de registros

Tus palabras pueden ser otras. Lo que tiene que coincidir es el resultado de cada ficha, los números y los límites. Las salidas de esta página son reales: salieron de este laboratorio el 23 de diciembre de 2026, en macOS con Python 3.14.3.

## Parte 1: qué registros pide una técnica

- **Por qué no usar programas maliciosos:** con una cuenta que funciona no hacen falta, y sin ellos cuesta más que alguien note la presencia. Lo dice el final del primer párrafo.
- **El segundo párrafo** habla de cuentas inactivas, como las de quien ya no trabaja ahí. Nadie las usa, así que nadie va a decir «ese no fui yo». Es la sospecha 2.
- **En Linux** pide la creación de procesos (`execve`, de `auditd`) y los ingresos (`sshd` o PAM). La fuente más parecida es `ingresos`, aunque solo anota los ingresos y los `sudo`, no todos los programas.
- **Para ajustar** vale cualquiera de los tres, con un valor pensado para la biblioteca. Por ejemplo, `UserContext`: `sudo` lo usa Rocío; otra cuenta que lo use es para mirar.
- **Sospecha 3:** no. La página nombra ingresos y procesos. Ninguno dice qué ficha leyó una cuenta que ya estaba adentro.

## Parte 2: las tres fichas

| | 1 | 2 | 3 |
| --- | --- | --- | --- |
| `actor` | `asistente-catalogo` | `pasante` | `mostrador` |
| `accion` | crear, cambiar o borrar | ingreso, con éxito o con fallo | leer |
| `fuente` | `base` | `ingresos` | `base`, o `ninguna` si ya leíste la última columna |
| `equipos` | `catalogo` | `archivos, bibliobus, catalogo, puesto-1, puesto-2` | `catalogo` |
| `desde` | `2026-11-16T00:00:00Z` | `2026-11-16T15:00:00Z` | `2026-11-16T00:00:00Z` |
| `hasta` | `2026-11-23T00:00:00Z` | `2026-11-23T00:00:00Z` | `2026-11-23T00:00:00Z` |
| `apoyaria` | Un cambio en algo que la tarea abierta no nombra, **o** cualquier cambio sin tarea abierta | Un ingreso de `pasante`, bueno o fallido, desde el lunes a las 15:00 | Una lectura de una ficha de `socios` sin un préstamo cerca |
| `si_no` | Todos los cambios del agente adentro de una tarea y sobre lo que esa tarea nombra | Ninguna fila, con todas las señales | Solo lecturas con un préstamo cerca |
| `habitual` | Una tarea distinta de las de siempre, pero pedida: se descarta con la lista | Que alguien haya entrado antes de las 15:00: se descarta con la hora | Que el socio haya venido a pedir un libro: con los préstamos de esa hora |

Si en la 1 pusiste `agente`, pensalo de nuevo: esa fuente anota lo que **su programa** dice que hizo. Si alguien usa la cuenta por otro lado, ahí no queda nada.

## Parte 3: la primera aparece

```sql
SELECT e.id, e.hora, e.accion, e.objeto, e.repite
FROM eventos AS e
LEFT JOIN tareas AS t
  ON e.objeto LIKE t.objetos AND e.hora >= t.desde AND e.hora < t.hasta
WHERE e.fuente = 'base' AND e.equipo = 'catalogo'
  AND e.actor = 'asistente-catalogo'
  AND e.hora >= '2026-11-16T00:00:00Z' AND e.hora < '2026-11-23T00:00:00Z'
  AND t.tarea IS NULL
ORDER BY e.hora;
```

```text
$ python3 consultar.py trabajo/semana.db trabajo/h1.sql
id            hora                  accion   objeto      repite
base.log:80   2026-11-18T13:21:10Z  cambiar  socios/118  NULL
base.log:82   2026-11-18T13:21:44Z  cambiar  socios/203  NULL
base.log:85   2026-11-18T13:21:44Z  cambiar  socios/203  base.log:82
base.log:83   2026-11-18T13:22:05Z  cambiar  socios/274  NULL
base.log:101  2026-11-19T02:10:33Z  cambiar  libros/651  NULL
(5 filas)
```

| Renglón | Respuesta |
| --- | --- |
| `resultado` | `aparece` |
| `senales` | `168 de 168`: siete días de 24 horas, un equipo |
| `huecos` | `ninguno` |
| `encontrado` | base.log:80, base.log:82, base.log:83 y base.log:101 |
| `no_demuestra` | Quién lo hizo, si fue a propósito, qué valor cambió ni si hubo daño |

- **Por lo que tocaron:** las tres fichas de `socios` del miércoles. Había una tarea abierta, pero era sobre `libros/%`.
- **Por la hora:** `base.log:101`, el jueves a las 02:10. Es un libro, y no había ninguna tarea abierta.
- **`base.log:85`** es igual a `base.log:82`. Son cuatro cambios seguros y una línea repetida, no cinco.
- **Las paradas del viernes** no salen porque la T3 las nombra y estaba abierta. Son raras y estaban pedidas. Si buscabas «lo que no es un libro», te traían cuatro filas de más, y te faltaba la de la noche.

**Paso 7.** El registro `agente` tiene los tres cambios de `socios`, a pedido de `irene`, y antes una lectura de `socios.csv`. No tiene el de las 02:10, y sus 48 señales de esos dos días están. Entonces:

- los tres del miércoles pasaron por el programa del agente, durante la tarea de Irene. Eso no dice que Irene los haya pedido: la tarea hablaba de títulos;
- el de las 02:10 se hizo con la cuenta del agente y su programa no lo anotó. Pudo ser otra persona o un programa con esa clave, o el agente en una acción que no llegó a anotar. Con estos registros no se separan. `base` tampoco guarda desde qué dirección se conectó.

## Parte 4: la segunda no aparece

```sql
SELECT id, hora, equipo, accion, resultado
FROM eventos
WHERE fuente = 'ingresos' AND accion = 'ingreso' AND actor = 'pasante'
  AND hora >= '2026-11-16T15:00:00Z' AND hora < '2026-11-23T00:00:00Z'
ORDER BY hora;
```

```text
$ python3 consultar.py trabajo/semana.db trabajo/h2.sql
id  hora  equipo  accion  resultado
(0 filas)
```

- **Prueba de control:** con el «desde» en `2026-11-16T00:00:00Z` sale `ingresos.log:88`, el ingreso de `pasante` del lunes a las 13:05 en `puesto-2`. La consulta sabe reconocerlo. Las cero filas vienen de los datos.
- **Señales:** del lunes a las 15:00 al final del domingo son 9 + 6 × 24 = 153 horas. Por cinco equipos, `765 de 765`. Huecos: `ninguno`.
- **Resultado:** `no aparece`. En `flujos` falta un rato el jueves, y acá no importa: es otra fuente.
- **¿Quedó cerrada?** `ingresos.log:97` muestra que Rocío corrió `usermod --expiredate 1 pasante` en `catalogo`: le pone a la cuenta una fecha de vencimiento ya pasada. En los otros cuatro no se ve ningún comando así. Eso no prueba que siga abierta, porque pudo cerrarse de otra manera. Prueba que «nadie entró» y «está cerrada» son dos afirmaciones, y que la segunda hay que mirarla en cada equipo.
- **`no_demuestra`:** que la cuenta esté cerrada; que la persona no haya entrado con otra cuenta, como `mostrador`; nada de antes ni de después de esas fechas.

## Parte 4: la tercera no se puede ver

```sql
SELECT fuente, accion, COUNT(*) AS cuantas
FROM eventos
GROUP BY fuente, accion
ORDER BY fuente, accion;
```

La salida es la última de las salidas B. Solo `agente` tiene `leer`, y son lecturas del agente. En `base` hay `crear`, `cambiar` y `borrar`, y la ficha explica por qué: no anota las consultas que solo leen.

- **Resultado:** `no se puede ver`. Las señales de `base` son `168 de 168`, y no alcanza: dicen que el registro funcionó, no que anote lecturas. Mil lecturas de `mostrador` habrían dejado esta misma tabla.
- **`haria_falta`:** un registro de las lecturas de `socios`, con cuenta, ficha y hora. Costo: muchas filas por día, y otro lugar que cuenta qué socio consultó quién, y que también hay que cuidar. Como `mostrador` es una cuenta compartida, ni así se sabría qué persona fue.

**Para Rocío**, un ejemplo:

1. Aparece. Con la cuenta del agente se cambiaron tres fichas de socios el miércoles 18, de 13:21:10 a 13:22:05, durante una tarea que era sobre libros, y un libro el jueves 19 a las 02:10, sin tarea abierta. No sabemos quién ni por qué.
2. No aparece ningún ingreso ni intento con `pasante` en los cinco equipos, entre el lunes 16 a las 15:00 y el final del domingo 22 (UTC). Falta mirar en cuatro equipos si la cuenta está cerrada.
3. No se puede ver. La base no guarda quién lee. Si hace falta saberlo de acá en adelante, hay que empezar a registrarlo.

## Parte 5: la ronda 1

Tu ronda puede ser otra; `check.sh` la revisa. Esta es la de las salidas C.

```sql
SELECT e.id, e.hora, e.objeto
FROM eventos AS e
LEFT JOIN destinos AS d ON d.destino = e.objeto
WHERE e.fuente = 'flujos' AND e.accion = 'conexión'
  AND e.hora >= '2026-11-23T00:00:00Z' AND e.hora < '2026-11-30T00:00:00Z'
  AND d.destino IS NULL
ORDER BY e.hora;
```

- **`actor`:** `no se anota`. `flujos` no guarda la cuenta.
- **Encontrado:** `nada`. Los cuatro destinos con conexiones están en la lista.
- **Señales:** `163 de 168`. **Hueco:** `2026-11-27T05:00:00Z a 2026-11-27T10:00:00Z`.
- **Resultado:** `no aparece`, con el hueco declarado. `No se puede ver` no va: `flujos` anota las conexiones, y las 163 horas con registro contestan. Sin el hueco, `no aparece` tampoco vale.
- **Para Rocío:** «En `flujos`, del lunes 23 al domingo 29 (UTC), no aparece ninguna conexión fuera de la lista. Del viernes 27, de 05:00 a 10:00, no hay registro y no se puede saber».
- **`no_demuestra`:** qué equipo hizo cada conexión, porque la fuente no lo anota, ni que lo enviado a un destino conocido sea lo que corresponde.

En esas cinco horas tampoco se ven las copias, que salen cada hora. No quiere decir que no se hayan hecho.

Si en tu ronda aparece algo y también hay un hueco, el resultado es `aparece`, y el hueco se declara igual: en ese rato pudo haber más.

## «Para completar», de la segunda lectura

**Prueba de control:** la misma consulta con el «desde» antes del 20 de julio, por ejemplo el 1 de julio. Tiene que salir el movimiento del 20. Si no sale, puede fallar la consulta o faltar el registro de julio: se mira cuál de las dos antes de seguir.

**La respuesta completa:** «No aparece ningún movimiento de la cuenta `omar` en el registro `control` de `cupula`, entre el 3 de agosto a las 00:00 y el 10 de agosto a las 00:00 (UTC, sin incluir esa última hora), con 168 señales de 168».
