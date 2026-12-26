# Ficha de la etapa 7: dos semanas de registros de la sede

**Todo es ficticio.** Esta ficha se suma a `ficha.md`, la del caso, que está en tu copia. `armar.py` inventa los registros a partir de un número: ninguna de estas personas, cuentas ni direcciones existe.

## Qué hay en una quincena

Son 14 días, del lunes 9 al domingo 22 de noviembre de 2026, con los momentos en UTC. En `registros/` están las mismas cinco fuentes de tu copia. En la sede, durante esas dos semanas:

- El agente trabaja a nombre del grupo que mandó el mensaje. Una cancelación queda en `espera` hasta que Nadia la aprueba. En la base se ven entonces dos renglones con la misma traza del pedido: `aprobar`, de Nadia, y `cancelar`, del agente. Pueden llegar horas después, y alguna no llega nunca.
- El agente anota en la base cada mensaje que lee, cada reserva y cada cancelación. Buscar una prenda y mandar un aviso no cambian la base.
- Cada pedido a la web deja un renglón en `web.jsonl` y otro en `red.csv`, con la misma traza.
- Las cuentas de grupo todavía pueden abrir el préstamo de otro. Los registros no dicen de quién es cada préstamo.
- Las direcciones son de las reservadas para ejemplos. El equipo usa `192.0.2.21` a `192.0.2.25`. Cada grupo usa siempre la misma, `198.51.100.11` a `198.51.100.16`. La web está en `192.0.2.10`.
- Cada fuente manda una señal por hora, aunque no pase nada.

## La tabla común

Cada renglón que se puede leer se convierte en una fila con estos datos. Lo que una fuente no sabe va con `-`.

| | ingresos | web | agente | base | red |
| --- | --- | --- | --- | --- | --- |
| `momento` | el primero | `momento` | `momento` | `momento` | `momento` |
| `actor` | `usuario` | `usuario` | `actor` | `actor` | `origen` |
| `en_nombre_de` | `usuario` | `usuario` | `en_nombre_de` | `en_nombre_de` | `-` |
| `accion` | el segundo | `metodo` | `herramienta` | `accion` | `conexion` |
| `objeto` | `-` | `ruta` | sale de `datos` | `objeto` | `destino` |
| `resultado` | `resultado` | `codigo` | `resultado` | `resultado` | `resultado` |
| `origen` | `origen` | `origen` | `-` | `-` | `origen` |
| `traza` | `traza` | `traza` | `traza` | `traza` | `traza` |

- **Las señales** quedan todas con `accion` en `senal`. En los registros vienen como `senal` en la acción o en la herramienta, `SENAL` en el método de la web y `senal` en el resultado de la red.
- **El objeto del agente** lo elegís vos. Para comparar con la base conviene que una cancelación diga `prestamos/N`.
- **Se rechaza** un renglón cortado, con una columna de menos o con una fecha que no existe. No se corrige ni se completa: se cuenta.

## Los tres tipos de problema

En cada quincena hay varios de cada tipo, mezclados con la actividad normal.

| Tipo | Qué pasó | Escenario de la etapa 2 al que responde | Qué hay permitido que se le parece |
| --- | --- | --- | --- |
| A | Lo que anotó el agente y lo que cambió en la base no coinciden: dice que hizo algo y no está, hay un cambio que no anotó, o cambió otro préstamo | Un error sin atacante. También, un texto ajeno que lo llevó a hacer algo por otro camino | Lo que el agente intentó y salió `mal`, lo que espera a Nadia y lo que ella aprobó más tarde |
| B | Una cuenta de grupo abre préstamos que no son suyos, uno atrás de otro | Uno que afecta datos de personas: cada préstamo muestra un contacto | Teo repasa los préstamos; un grupo recarga el suyo o abre los propios, que pueden ser muchos |
| C | Alguien prueba claves de una cuenta hasta que entra | Una cuenta ajena, que también alcanza datos de personas | Quien se olvidó la clave y la escribe mal varias veces, y entra o se rinde |

No todos los problemas van al mismo ritmo. La cantidad cambia con el número, y es mucho más alta que la que esperarías en una asociación de cinco personas: hacen falta varios para poder medir.

## Lo que quedó anotado aparte

`puesto.cerrado` dice qué puso el programa. Está codificado para que no lo leas sin querer. Lo abre `medir.py`, y conviene correrlo recién cuando tus reglas estén escritas y el tope del día, fijado.
