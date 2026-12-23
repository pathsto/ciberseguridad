# Tres líneas, las mismas columnas

## Tres maneras de decir quién hizo qué

Caso ficticio. La Biblioteca Rodante Amancay lleva libros en camioneta y guarda tres registros del martes 10 de noviembre de 2026. Los tres van a parar a una misma carpeta. Estas son tres de sus líneas:

```text
2026-11-10T11:05:42Z|2026-11-10 08:05:40 catalogo-1 ingreso usuario=irene.paz desde=10.4.1.21 resultado=rechazado
```

```text
2026-11-10T11:40:31Z,2026-11-10T08:40:30-03:00,catalogo-1,tomas.luna,cambio,Cuaderno de rutas,error,10.4.1.22
```

```text
{"llegada": "2026-11-10T11:20:42Z", "hora": "2026-11-10T11:20:41Z", "equipo": "agentes-1", "agente": "asistente-catalogo", "en_nombre_de": "rocio.vera", "accion": "cambio", "objeto": "Cuaderno de rutas", "resultado": "hecho", "direccion": "10.4.2.15"}
```

La primera es texto: alguien trató de entrar en un equipo. La segunda es **CSV**, un formato con los campos separados por comas: alguien quiso cambiar una ficha del catálogo. La tercera es **JSON**, un formato con pares de nombre y valor: la escribió un agente de IA, y hay un objeto JSON en cada línea.

Las tres dicen cuándo, dónde, quién, qué y cómo salió. Pero lo dicen con otros nombres, en otro orden y con otras palabras: `rechazado`, `error` y `hecho`. Una pregunta como «¿qué falló entre las ocho y las nueve?» habría que hacerla tres veces.

## Normalizar

**Normalizar** (*log normalization*) es pasar lo que dice cada fuente a las mismas columnas, con la misma escritura. Así quedan las tres líneas:

| Columna | Qué guarda | Texto | CSV | JSON |
| --- | --- | --- | --- | --- |
| `id` | Archivo y número de línea | `ingresos.log:5` | `catalogo.csv:5` | `agente.jsonl:3` |
| `hora` | Cuándo pasó, en UTC | `2026-11-10T11:05:40Z` | `2026-11-10T11:40:30Z` | `2026-11-10T11:20:41Z` |
| `hora_llegada` | Cuándo llegó la línea a la carpeta, en UTC | `2026-11-10T11:05:42Z` | `2026-11-10T11:40:31Z` | `2026-11-10T11:20:42Z` |
| `fuente` | Qué registro es | `ingresos` | `catalogo` | `agente` |
| `equipo` | Dónde pasó | `catalogo-1` | `catalogo-1` | `agentes-1` |
| `actor` | Qué cuenta lo hizo | `irene.paz` | `tomas.luna` | `asistente-catalogo` |
| `en_nombre_de` | A pedido de quién | NULL | NULL | `rocio.vera` |
| `accion` | Qué hizo, con la palabra de la fuente | `ingreso` | `cambio` | `cambio` |
| `objeto` | Sobre qué | NULL | `Cuaderno de rutas` | `Cuaderno de rutas` |
| `resultado` | `éxito`, `fallo` o `desconocido` | `fallo` | `fallo` | `éxito` |
| `origen` | Desde qué dirección | `10.4.1.21` | `10.4.1.22` | `10.4.2.15` |
| `original` | La línea completa, sin tocar | la línea | la línea | la línea |
| `repite` | El `id` de la primera línea igual de la misma fuente, si esta la repite | NULL | NULL | NULL |

Los nombres de las columnas van sin tilde; los valores, con la suya: `éxito`, `señal`. En una consulta hay que escribirlos igual.

UTC es la hora de referencia, igual en todo el mundo, y la `Z` del final la marca. En la segunda lectura vas a ver cómo se convierte.

Los nombres de las columnas son una elección. Hay esquemas públicos que ya eligieron, como **Elastic Common Schema**, y en la práctica vas a comparar este con ese. Lo que importa es que toda la organización use el mismo.

## Lo que la línea no dice

La primera línea no dice a pedido de quién ni sobre qué objeto. Esas columnas quedan en **NULL**: falta el dato. No van con un texto vacío ni con un guion, para que «no lo dice» se escriba siempre igual.

Tampoco se completan con lo que sabés por otro lado. El cambio del agente aparece también en el registro del catálogo, que no nombra a Rocío Vera. En ese evento, `en_nombre_de` queda en NULL. Unir las dos fuentes es un paso posterior, que se hace a la vista. Si lo mezclás acá, después nadie sabe qué dijo cada registro.

## Una fila que no es un hecho

Cada fuente de cada equipo manda además una **señal** por hora, aunque no pase nada:

```text
2026-11-10T11:00:02Z|2026-11-10 08:00:00 catalogo-1 señal
```

Si la señal falta, no sabés qué pasó en esa hora. Si está y no hay otros eventos, no hubo eventos registrados. Por eso entra en la tabla como una fila más, con `accion` igual a `señal`. No tiene actor ni resultado.

## Para qué queda el original

La tabla es una interpretación, y puede estar equivocada. Con `original` podés:

- ver lo que no entró en ninguna columna;
- comprobar qué dijo la fuente, palabra por palabra;
- corregir el programa y armar la tabla de nuevo.

El `id` completa la vuelta. `ingresos.log:5` te lleva a la línea 5 de ese archivo, aunque haya otra línea idéntica. Un número puesto por orden de carga no dice dónde mirar.

> **Fuente:** qué es normalizar y por qué los registros nombran distinto la misma cosa, de los §§2.3.1 y 3.2 de la [guía SP 800-92](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-92.pdf), de Karen Kent y Murugiah Souppaya, NIST, de dominio público en Estados Unidos. Cuándo, dónde, quién, qué, objeto y resultado, adaptado de «Event attributes» en [Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Guardar la línea original y para qué, de `event.original` en [Event fields](https://www.elastic.co/docs/reference/ecs/ecs-event), de Elastic, [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Cambios: traducción, recorte y caso propio.
