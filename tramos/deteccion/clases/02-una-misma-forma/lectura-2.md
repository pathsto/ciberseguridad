# Lo que no se adivina

## Dos horas distintas

Mirá esta línea del mismo caso ficticio. La cuenta `copias` hace el respaldo de noche:

```text
2026-11-10T11:00:02Z|2026-11-09 23:40:00 catalogo-1 sudo usuario=copias orden="respaldar --destino=/srv/copias" resultado=aceptado
```

**La `hora` dice cuándo pasó, según el reloj del equipo; la `hora_llegada`, cuándo llegó la línea al lugar donde se juntan todas.** Acá hay más de ocho horas entre una y otra.

Las dos sirven, para preguntas distintas. Con `hora` ordenás los hechos. Con `hora_llegada` sabés qué se podía ver en cada momento: a las seis de la mañana, nadie podía encontrar este respaldo en la carpeta.

## La zona sale de la línea o de la ficha

La hora de llegada termina en `Z`: está en UTC. La otra, `23:40:00`, es una **hora local sin zona**. Sola no alcanza: en otra zona, las 23:40 son otro momento.

Para eso está la **ficha de la fuente**: un archivo corto donde quien conoce el sistema anotó cómo escribe. La de `ingresos.log` dice que la zona es `-0300`, tres horas menos que UTC. Entonces, para llegar a UTC, se **suman** tres:

```text
2026-11-09 23:40:00  en -03:00   ->   2026-11-10T02:40:00Z
```

Cambió hasta el día. Si buscás por fecha sin convertir, este evento aparece en la jornada equivocada.

Las reglas quedan así:

1. Si la línea trae la zona, vale la de la línea.
2. Si no la trae, vale la de la ficha.
3. Si tampoco está en la ficha, la línea **no entra** en `eventos`.

La tercera cuesta aceptarla, porque casi siempre hay una zona que parece obvia. Pero una hora mal convertida no se nota: tiene la misma forma que una buena. Una línea rechazada, con su motivo, se nota y se puede arreglar.

Todas las horas se guardan con la misma escritura, `2026-11-10T02:40:00Z`. Así, ordenarlas como texto da el orden de los relojes. Con unas en `Z` y otras en `-03:00`, no.

Una zona fija como `-0300` sirve donde la hora no cambia en el año. Donde hay horario de verano, la ficha tiene que decir el nombre de la zona, y el programa tiene que saber qué regla valía ese día.

## Un resultado que nadie previó

La ficha dice también qué palabras usa la fuente: `aceptado` es `éxito` y `rechazado` es `fallo`. Un día aparece esto:

```text
2026-11-10T11:18:33Z|2026-11-10 08:18:31 catalogo-1 ingreso usuario=rocio.vera desde=10.4.1.23 resultado=vencido
```

`vencido` no está en la ficha. ¿Venció la contraseña y no entró? ¿Entró y le pidieron cambiarla? La línea no lo dice. Un programa apurado hace esto:

```python
resultado = "fallo" if valor == "rechazado" else "éxito"
```

Anota como éxito todo lo que no conoce. Al revés, «todo lo que no es aceptado es un fallo», también inventa. El valor es **`desconocido`**, y la palabra de la fuente queda en `original`. Cuando alguien averigüe qué quiere decir, se suma a la ficha y se carga de nuevo.

Elastic Common Schema tiene un valor parecido, `unknown`, con otro sentido: ahí es la fuente la que no sabe cómo salió. Acá, quien no sabe somos nosotros.

## Tres destinos distintos

| Qué pasa | Qué se guarda |
| --- | --- |
| La línea no trae el dato y no tiene por qué traerlo: una señal no tiene resultado | El evento, con NULL en esa columna |
| La línea trae un valor que la ficha no explica | El evento, con `desconocido` |
| La línea está cortada, o no se puede saber su hora | Nada en `eventos`: va a `rechazados`, con el motivo |

En los dos primeros casos sabés cuándo, dónde y quién. Perder eso por un campo sería tirar de más.

## Para completar

Otro caso ficticio: un taller de bicicletas usa el mismo formato de texto y las mismas palabras. Su ficha dice `-0300`.

```text
2026-11-12T01:31:02Z|2026-11-11 22:31:00 taller-2 ingreso usuario=ana.sol resultado=vencido
```

- `hora`: ____, porque la ficha dice `-0300`.
- `resultado`: ____, porque ____.
- `origen`: ____, porque la línea no trae `desde`.

Completalo en papel. El chequeo que sigue empieza por acá.

> **Fuente:** por qué una hora local sin zona no alcanza y cuándo se pueden ordenar las horas como texto, de los §§4.4 y 5.1 del [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339.html), de Graham Klyne y Chris Newman; solo se enlaza. La hora del hecho y la de llegada, de `@timestamp` en [Base fields](https://www.elastic.co/docs/reference/ecs/ecs-base) y de `event.ingested` en [Event fields](https://www.elastic.co/docs/reference/ecs/ecs-event); los valores del resultado, de [event.outcome](https://www.elastic.co/docs/reference/ecs/ecs-allowed-values-event-outcome). Las tres páginas son de Elastic, [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Cambios: traducción, recorte y casos propios.
