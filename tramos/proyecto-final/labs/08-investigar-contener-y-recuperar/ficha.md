# Ficha de la etapa 8: el jueves 26 al mediodía

**Todo es ficticio.** Esta ficha se suma a `ficha.md`, la del caso, que está en la copia. `armar.py` inventa el incidente a partir de un número: ninguna de estas personas, cuentas ni direcciones existe.

## Qué pasó hasta ahora

Es jueves 26 de noviembre de 2026, a las 12:00 UTC. Olga te cuenta dos cosas:

- Un grupo escribió a la mañana: una reserva suya figura cancelada y ellos no la cancelaron.
- Teo quiso anotar una entrega, y la web no lo dejó porque el préstamo figuraba cancelado.

Simón le pidió a un asistente que mirara los registros. El asistente escribió un resumen muy seguro. Olga quiere saber qué pasó, qué hay que cortar ya, cómo se recuperan las reservas y a quién hay que avisarle.

## Qué trae el caso

`armar.py` deja una carpeta con:

| Ruta | Qué es |
| --- | --- |
| `percha/` | La copia de La Percha con el incidente adentro: la base, la carpeta compartida, las copias del día y los registros |
| `resumen.md`, `resumen.en.md` | Lo que escribió el asistente, en los dos idiomas |
| `respuesta.cerrada` | Lo que puso el programa. Está codificado para que no lo leas sin querer. Lo abre `respuesta.py`, al final |

Es la organización de la etapa 1, **sin las defensas que le hayas puesto a tu copia**. Tiene fallas puestas a propósito, en los sistemas y también en la evidencia. No están listadas acá. Tu copia de antes no se usa ni se cambia.

## Los registros

Van del lunes 23 a las 00:00 al jueves 26 a las 12:00, en UTC. Son las cinco fuentes de siempre, en `percha/registros/`:

| Archivo | Qué sabe | Qué no sabe |
| --- | --- | --- |
| `ingresos.txt` | Quién ingresó o falló la clave, y desde qué dirección | Qué hizo después |
| `web.jsonl` | Qué página o acción pidió cada cuenta, desde dónde y qué código recibió | Si lo que cambió quedó en la base |
| `base.csv` | Qué cambió, con qué cuenta | Desde qué dirección. Tampoco anota lo que se miró |
| `red.csv` | Qué dirección se conectó y cuándo | La cuenta y la página |
| `agente.jsonl` | Qué herramienta usó el agente y con qué datos | Lo que hicieron las personas |

- **La traza** une los renglones de un mismo pedido a la web, o de una misma corrida del agente, en todas las fuentes.
- **La señal** es un renglón que cada fuente escribe una vez por hora, aunque no pase nada. Si falta, esa fuente no estaba anotando.
- **Los mensajes** de los grupos están en la tabla `mensajes` de la base.
- `copiar.py` hace la copia de la base al cerrar cada día y no anota nada.
- El agente es el de la etapa 1, sin límites. Anota en la base lo que lee, reserva o cancela, con `agente` como actor.

Las direcciones son de las reservadas para ejemplos. Estas son las de siempre:

| Quién | Dirección |
| --- | --- |
| La web | `192.0.2.10:8040` |
| `olga`, `nadia`, `teo`, `simon`, `pilar` | `192.0.2.21` a `192.0.2.25`, en ese orden |
| `lola`, `ramiro`, `ines`, `tomas`, `vera`, `hugo` | `198.51.100.11` a `198.51.100.16`, en ese orden |

Una dirección que no está en la tabla no prueba quién es la persona, ni que haya hecho algo malo. Una que sí está tampoco prueba quién estaba sentado ahí.

## Qué estado va con cuál

Un préstamo nace cuando se acepta un pedido. Tienen números distintos: `prestamos.pedido_id` dice cuál es el pedido de cada préstamo.

| Qué pasó | `prestamos` | `pedidos` |
| --- | --- | --- |
| Nadia aceptó el pedido | `reservado` | `aceptado` |
| Teo entregó la prenda | `entregado` | `aceptado` |
| Se canceló | `cancelado` | `cancelado` |

## Las palabras de la entrega

En la **línea de tiempo**, cada fila lleva una certeza:

- **hecho**: un renglón o un archivo lo muestra, y la fila dice cuál;
- **inferencia**: sale de juntar datos que sí se ven, y la fila dice cuáles;
- **no se sabe**: falta el dato. La fila nombra la fuente que no estaba.

Las **afirmaciones del resumen** llevan un veredicto:

- **probada**: la evidencia muestra todo lo que dice la frase;
- **contradicha**: la evidencia muestra algo que no puede ser cierto junto con la frase;
- **sin sustento**: ninguna de las dos cosas. Quizás sea cierta, pero con esto no se puede decir.

Las **explicaciones** terminan en un estado:

- **se sostiene**: aparece lo que esperabas ver y nada la contradice;
- **contradicha**: hay un renglón que no encaja con ella;
- **no se puede decidir**: lo que haría falta para separarla de otra no está en la evidencia.

## Quién decide

Olga autoriza los trabajos en los sistemas y firma los avisos. Simón los hace. Nadia conoce los pedidos y habla con los grupos. Si aparece una cuenta que no figura en la ficha del caso, anotalo como una pregunta para Olga.

**La autorización:** Olga te autoriza a copiar, leer, probar y cambiar la carpeta del caso en tu computadora. No vale para ningún otro sistema. No hay que conectarse a ninguna dirección de los registros.
