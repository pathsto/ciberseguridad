Va en el mismo orden que la consigna: podés leer una parte y corregir antes de pasar a la siguiente. Si usás un asistente, también sirve para revisar lo que te conteste.

<!-- con-niveles
**Si hiciste la versión esencial,** andá directo a la parte 2.
-->

## 1. El contexto

| Alerta | Dueño | Importancia | Cambio previsto | Lista de señaladas |
| --- | --- | --- | --- | --- |
| A01 | Casilda (N2, 2027-03-01) | alta (N2) | C1 la explica (2027-09-01) | |
| A02 | Casilda (N4, 2027-03-01) | media (N4) | ninguno | L1, vigente y **compartida** (2027-08-21) |
| A05 | Evaristo (N1, 2027-03-01) | alta (N1) | ninguno. C5 es de otro día | |
| A15 | **Wanda** (N3, 2027-09-07) | alta (N3) | ninguno. C4 coincide en la cuenta y en la hora, y es de `oficina`, no de `ventas` | |
| A16 | **Wanda** (N3) | alta (N3) | ninguno. C4, igual que en A15, y además no habla de mandar nada | L3, propia. Valía desde el 5 de septiembre y se anotó el 8 a las 15:00, después de la alerta |
| A18 | Evaristo (N1) | alta (N1) | C5 la explica (2027-09-07) | |
| A23 | **sin dato:** `camara` no está en el inventario | **sin dato** | ninguno | **Nada vigente.** L2 venció el 31 de agosto (2027-06-02). No quiere decir que la dirección sea buena |
| A24 | Evaristo (N1) | alta (N1) | ninguno | |

En A15 y A16, el dueño que valía a esa hora es Wanda: `ventas` cambió de manos el 7 a las 12:00.

**El objetivo 1 queda en «logrado»** si coinciden los datos, si cada uno tiene su renglón y su fecha, escrita por lo menos una vez, y si C4 no quedó como explicación de A15 ni de A16.

## 2. Los casos y su orden

**De las 26 salen 19 casos.** Tienen más de una alerta: A05 a A09; A15 y A16; A18 y A19; A21 y A22. Las cuatro que siguen a A05 están a 20 minutos justos de la anterior, y entran.

**Un orden posible.** El criterio, escrito antes:

- **Importancia,** pesa 3: alta 2, media 1, baja 0. Sin dato cuenta 2 y lleva un signo de pregunta.
- **Evidencia,** pesa 2: algo hecho que muestran dos reglas 2, algo hecho que muestra una 1, un indicio 0.
- **Espera,** pesa 2: sigue y cada rato es peor 2, empeora a partir de una hora conocida 1, da lo mismo 0.
- **Lo que un cambio previsto explica entero** va al final.
- **Desempate:** la primera alerta más vieja y, si siguen iguales, el número.

| Orden | Caso | Importancia | Evidencia | Espera | Puntaje |
| --- | --- | --- | --- | --- | --- |
| 1 | A15 y A16, `evaristo` en `ventas` | 2 | 2 | 2 | 6 + 4 + 4 = 14 |
| 2 | A21 y A22, `vendedor` en `ventas` | 2 | 1 | 2 | 6 + 2 + 4 = 12 |
| 3 | A24, identidad **sin dato** en `piletas` | 2 | 1 | 2 | 6 + 2 + 4 = 12 |
| 4 | A23, `evaristo` en `camara` | **2?** | 0 | 0 | 6? |
| 5 | A20, `casilda` en `oficina` | 1 | 0 | 0 | 3 |
| 6 a 11 | A13, A14, A17, A18 y A19, A25, A26 | | | | previstos |

**Al mover un peso** en un punto, de a uno, los cinco primeros quedan iguales. El 2 y el 3 empatan siempre: los separa el desempate, no el criterio.

**Tu orden puede ser otro.** Comprobá esto:

- A15 y A16, A21 y A22, y A24 ocupan los tres primeros lugares, en cualquier orden entre ellos: muestran algo hecho, sin explicación, en equipos de importancia alta.
- A20 y A23 van en el cuarto y el quinto, en cualquier orden: son indicios.
- Los seis previstos van al final.
- Se ve que falta la importancia de `camara`, y no cuenta como la más baja.
- Con tus pesos y tus valores, las sumas dan lo que escribiste, y los empates se resuelven con tu regla.

**El objetivo 2 queda en «logrado»** si los casos coinciden, si se cumplen esos cinco puntos, si tu criterio no usa la gravedad de la herramienta ni la cantidad de alertas y si anotaste qué cambia al mover un peso.<!-- con-niveles  En la versión esencial, con esto terminás.-->

## 3. Qué hace cada regla

**La carga de hoy:** 3, 7, 2, 4, 7 y 3. El promedio es 4,3 por turno. Esconde que hubo dos turnos con 7 y uno con 2, y que la noche del 6 fueron cinco veces la misma bomba.

**Los casos reales** son cuatro: la bomba rota (A05 a A09), la cuenta de Evaristo (A15 y A16), los precios a 1 (A21 y A22) y la cuenta nueva en `piletas` (A24).

**Unas decisiones que cumplen:**

```text
regla,aviso,agrupa,calla
bomba-muda,interrumpir,sí,A18 A19
fuera-de-hora,interrumpir,no,A04 A13 A25
envio-grande,interrumpir,no,A10 A14 A26
direccion-señalada,horario,no,A23
cambio-de-precios,interrumpir,sí,A01 A11 A17
admin-nuevo,interrumpir,no,
```

Las correcciones, en palabras:

- `bomba-muda`: no avisa de la bomba 2 el 8 de septiembre de 10:00 a 11:00, por C5. Si a las 11:00 sigue sin contestar, suena.
- `fuera-de-hora`: no avisa del ingreso de `wanda` a `oficina` de 22:00 a 22:30.
- `envio-grande`: no avisa de lo que manda `respaldo` desde `oficina` a `198.51.100.70` de 00:45 a 01:30.
- `direccion-señalada`: compara solo con renglones vigentes a la hora de la conexión.
- `cambio-de-precios`: no avisa de `vendedor` en `ventas` de 08:55 a 09:10.

Quedan 0, 1, 0, 2, 1 y 1 interrupciones. Los cuatro casos se ven a la hora de su primera alerta.

**Otras, sin ninguna corrección, que también cumplen:**

```text
regla,aviso,agrupa,calla
bomba-muda,interrumpir,sí,
fuera-de-hora,interrumpir,no,
envio-grande,horario,no,
direccion-señalada,retirar,no,
cambio-de-precios,horario,no,
admin-nuevo,interrumpir,no,
```

Quedan 0, 2, 0, 2, 1 y 2. Los precios a 1 se ven a las 17:00, con una hora de margen. Es más simple y cuesta más: Wanda sigue sonando cada noche, y retirar `direccion-señalada` deja de ver cualquier conexión con una dirección de quien ataca.

**Y unas que no cumplen.** Son las primeras, con un solo cambio: `cambio-de-precios` agrupa, pero no calla nada.

```text
cambio-de-precios,interrumpir,sí,
```

El 8 a las 09:00 suena A17, que es la lista de precios de todos los días. A las 13:15, A21 es la misma regla, la misma identidad, el mismo equipo y el mismo turno, así que **no suena**. El caso de los precios a 1 se pierde, y ningún turno pasa de dos: mirando solo la carga, parece perfecto.

Otras que fallan:

| Decisión | Qué pasa |
| --- | --- |
| Callar todo lo de `vendedor` | Se pierden los precios a 1 |
| Callar a `evaristo` por C4 en `fuera-de-hora` y en `envio-grande` | Se pierde el caso de su cuenta: C4 es de `oficina` |
| `fuera-de-hora` y `envio-grande`, las dos a `horario` | El caso de la cuenta de Evaristo se ve a las 10:00 y tenía que verse antes de las 06:00 |
| `admin-nuevo` a `horario` | Se ve al día siguiente. Suena una vez en tres días: callarla no ahorra nada |

**El objetivo 3 queda en «logrado»** si la carga de hoy coincide, si `repasar.py` dice «bien» en los seis turnos y «a tiempo» en los cuatro casos, o te da eso a mano, y si cada corrección nombra a quién, dónde y cuándo o a qué dirección, sin callar nada más. En `direccion-señalada` alcanza con que mire solo lo vigente a esa hora. Puede no haber ninguna corrección. Si corregiste después de abrir `despues.csv`, vale: anotá qué cambiaste.

## 4. La firma

Una firma posible, para las primeras decisiones. `admin-nuevo` no cambia.

| Regla | Motivo | Responsable | Revisión | Qué se deja de ver |
| --- | --- | --- | --- | --- |
| `bomba-muda` | Cinco avisos de una misma bomba, y dos de un trabajo previsto (C5) | Evaristo | 4 de octubre de 2027 | Que la bomba sigue sin contestar después del primer aviso del turno, y una falla de verdad durante el cambio del filtro |
| `fuera-de-hora` | Es la guardia de todas las noches (C2) | Wanda | 4 de octubre de 2027 | Que otra persona entre a `oficina` con la cuenta de Wanda de 22:00 a 22:30 |
| `envio-grande` | Es la copia de cada noche (C3) | Casilda | 11 de octubre de 2027 | Que salga por ahí algo que no es la copia, a esa hora y a esa dirección |
| `direccion-señalada` | Casi siempre es una dirección compartida, y una ya había vencido | Casilda | 11 de octubre de 2027 | Se ve más tarde: hasta 17 horas. Y una dirección vencida que se vuelva a usar no se ve |
| `cambio-de-precios` | Es la lista de precios del día (C1) | Wanda | 11 de octubre de 2027 | Que `vendedor` cargue precios malos de 08:55 a 09:10, y el segundo cambio raro de un mismo turno |

Cada regla que cambia tiene que decir lo que pierde. Mandarla a `horario` pierde tiempo: hasta 17 horas, de las 17:00 a las 10:00. Agrupar pierde las que siguen. Corregir pierde lo que quede del lado callado. «Nada» no vale: siempre se pierde algo.

**Lo que no demuestra** haber vuelto a pasar los tres días, por ejemplo:

- que ande bien en otra semana: las decisiones se eligieron mirando estos mismos días;
- que no haya problemas que ninguna regla vio: esos no están entre las 26;
- que alguien atienda el aviso: se midió cuándo llega.

**Qué contar dentro de un mes,** por ejemplo: cuántos turnos pasaron de dos, cuántos casos reales tuvieron antes una alerta callada o cerrada sin mirar, y cuántas alertas cerradas de una muestra estaban bien cerradas. El tiempo de cierre no sirve, porque la forma más corta de bajarlo es cerrar sin mirar.

**El objetivo 4 queda en «logrado»** si cada regla que cambia tiene motivo, un responsable con nombre, una fecha antes de fin de octubre de 2027 y lo que se pierde, si nombraste dos cosas que la prueba no demuestra y si lo que vas a contar no premia cerrar rápido.

## 5. Cómo seguir

- **<!-- con-niveles Los objetivos de tu versión--><!-- sin-niveles -->Los cuatro objetivos<!-- /sin-niveles --> en «logrado»:** el desafío está cumplido.<!-- con-niveles  Son los cuatro en la completa, y el 2 en la esencial.--> Guardá tu trabajo.
- **Alguno en «todavía no»:** corregí y repetí la parte que corresponde. Si necesitaste copiar la solución, cerrala y escribila de nuevo otro día, sin mirar.
- **Si un asistente te dijo otra cosa,** corré `repasar.py` o buscá el renglón en `papeles.txt`. Vale lo que está ahí.

**Lo que esto no demuestra:** los tres juegos de decisiones se corrieron con `repasar.py` sobre estas 26 alertas. El programa no lee tus condiciones en palabras: que callen lo que dicen lo comprobás vos.

> **Fuente:** el caso, las alertas, los papeles y el programa son propios.
