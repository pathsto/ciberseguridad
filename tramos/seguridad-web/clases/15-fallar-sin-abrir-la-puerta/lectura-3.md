# Un registro que contesta

## Qué tiene que decir un evento

Bruno llama: «¿alguien vio mi reparación?». Para contestar hace falta un registro, y que cada **evento**, o sea, cada cosa que se anota, diga lo suficiente:

| Campo | Qué dice | Ejemplo |
| --- | --- | --- |
| `hora` | Cuándo, en UTC | `2027-03-10T14:02:05+00:00` |
| `actor` | Quién lo hizo | `ana` |
| `a_nombre_de` | Por encargo de quién, si no fue por su cuenta | `null` |
| `accion` | Qué quiso hacer | `ver` |
| `objeto` | Sobre qué | `reparacion:4` |
| `resultado` | Cómo terminó: `hecho`, `negado` o `error` | `negado` |
| `referencia` | De qué pedido es | `7c1e09b2d4f6` |

`null` es la manera de JSON de decir «nada». **UTC** es la hora de referencia en todo el mundo. «10/03 14:02», sola, no dice de qué lugar es, y en los países que cambian la hora hay una que se repite. Con UTC se pueden ordenar juntos los eventos de dos máquinas.

La `referencia` es la misma para todos los eventos de un pedido. Así se ve que la comprobación que falló y la página negada fueron parte de lo mismo.

Se anota lo que sale bien y lo que no: ingresos, permisos negados, cambios y errores. Si solo quedaran los errores, no habría cómo contestarle a Bruno. Tampoco va todo. En un registro lleno de cosas que nadie mira, lo importante pasa de largo.

## Un renglón, un evento

El taller escribe cada evento como texto corrido. Alguien arma un pedido a mano, sin usar la página, y manda un nombre con un salto de línea. El casillero del navegador no lo dejaría, pero el servidor recibe lo que le manden:

```python
import json

nombre = "ana\n10/03 09:00 carla salir cuenta:carla"
print("10/03 09:05 - ingresar cuenta:" + nombre)
print(json.dumps({"accion": "ingresar", "objeto": "cuenta:" + nombre}))
```

```text
10/03 09:05 - ingresar cuenta:ana
10/03 09:00 carla salir cuenta:carla
{"accion": "ingresar", "objeto": "cuenta:ana\n10/03 09:00 carla salir cuenta:carla"}
```

En texto corrido quedaron dos renglones, y el segundo cuenta algo que Carla nunca hizo. Se llama **log injection**: un dato ajeno que agrega o cambia eventos.

`json.dumps` arma un texto en JSON y escribe el salto como `\n`, dos caracteres comunes. Todo sigue en un renglón, y el nombre raro queda adentro de `objeto`, donde corresponde. Eso lo hace `json.dumps`. Si juntás las llaves y las comillas a mano, un nombre con comillas vuelve a romperlo.

## Lo que se escribió no es quién lo hizo

Alguien escribe `ana` y una clave equivocada. ¿Quién fue? No se sabe. Lo único seguro es que alguien probó con esa cuenta. Entonces `actor` queda en `null` y el nombre va en `objeto`: `cuenta:ana`.

Con el agente pasa algo parecido. El taller tiene uno que arma un resumen para quien se lo pide. Si el evento dice solo `ana`, parece que Ana abrió todo a mano. Si dice solo `agente`, no se sabe para quién. Hacen falta los dos campos: `actor` es quien ejecutó y `a_nombre_de`, la persona cuyo permiso usó.

## Lo que no va

Un registro se guarda mucho tiempo y lo lee gente que no tendría por qué ver ciertos datos. No van las claves, las cookies de sesión ni los tokens: con uno de esos, quien lea el registro puede entrar como otra persona.

Hay tres maneras de que se cuelen sin querer:

- **La clave mal escrita.** Parece inútil porque no sirvió. Muchas veces es la buena con una letra cambiada, o la de otra cuenta.
- **El mensaje de una excepción.** `int("tornillo-verde-83")` falla con un mensaje que repite `tornillo-verde-83`. Alcanza con anotar qué excepción fue y en qué función.
- **La dirección completa.** Lo que va después del `?` puede traer cualquier cosa, y un enlace para recuperar la cuenta lleva un token.

Se puede mirar cada dato y sacar lo peligroso, o decidir de antemano qué campos entran y no dejar lugar para otros. Pensá cuál de las dos sigue funcionando cuando alguien agrega un campo nuevo al formulario.

## Lo que un registro no puede contestar

Un registro contesta con los campos que tiene. Con los de la tabla se sabe quién cambió un costo y cuándo. No se sabe cuánto decía antes ni por qué lo cambió. Antes de sacar una conclusión, señalá el campo que la sostiene. Si no hay ninguno, la respuesta es que ese registro no alcanza, y qué campo falta.

Que algo no figure tampoco prueba que no pasó: puede ser algo que el programa no anota. Y este registro es un archivo que la misma aplicación puede cambiar. Cuidarlo de quien la controle pide mandarlo a otro lugar, y eso queda fuera de esta clase.

## Para llevarte

- Una comprobación de permiso que no pudo terminar contesta que no, y queda anotada como error.
- Los cambios que van juntos se guardan en una sola transacción. «Hecho» se anota cuando ya está hecho.
- La persona ve un mensaje general y una referencia. El detalle queda adentro.
- Cada evento es una línea JSON con quién, a nombre de quién, qué, sobre qué, cómo terminó y cuándo, sin claves, cookies ni tokens.

> **Fuente:** qué eventos anotar, qué dice cada uno, qué datos dejar afuera y *log injection*, adaptados de «Which events to log», «Event attributes», «Data to exclude» y «Log Injection» en [Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html). La hora en UTC, del requisito 16.2.2 de [ASVS 5.0](https://github.com/OWASP/ASVS/blob/master/5.0/en/0x25-V16-Security-Logging-and-Error-Handling.md). Anotar por separado el agente y la persona, de «Monitoring & Observability» en [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html). Las tres son de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen, traducción y ejemplos propios. `json.dumps`, de su [documentación](https://docs.python.org/es/3/library/json.html), de Python Software Foundation; solo se enlaza. El caso, los nombres de los campos y los programas son propios.
