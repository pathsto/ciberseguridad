# De las fechas a las historias (8 min)

Las fechas no traen el nombre de lo que pasó. Traen el resultado. Quien investiga va al revés: junta varias historias y descarta las que no pueden dejar ese resultado.

## Tres pasos

1. **Escribí varias historias**, no una. Si se te ocurre una sola, todavía no buscaste.
2. **Aplicale las reglas a cada una.** ¿Qué cuatro fechas dejaría?
3. **Descartá solo con una fecha que no cierra**, y decí cuál. «Me parece raro» no descarta nada.

Lo que queda es lo **posible**. Que una historia cierre no dice que haya pasado: dice que las fechas no la contradicen.

## Un caso para completar

**Caso ficticio.** En un club de ferromodelismo aparece `planos.txt`:

```text
contenido    2024-05-20T11:00:00Z
metadatos    2027-09-14T16:05:30Z
acceso       2025-08-01T10:00:00Z
nacimiento   2027-09-14T16:05:30Z
```

Ramiro escribe cuatro historias sobre el 14 de septiembre a las 16:05:30:

| Historia | ¿Cierra? | Por qué |
| --- | --- | --- |
| Estaba en este disco desde 2024 y le cambiaron el nombre | No | El **nacimiento** sería de 2024 o anterior |
| Lo escribieron de cero en ese momento | No | El **contenido** sería de ese momento |
| Se trajo con `mv` desde otro disco | Sí | Se explica abajo |
| Le agregaron una línea | … | … |

Completá el último renglón en tu hoja. La respuesta está al final de la solución de la práctica.

## `mv` hace dos cosas distintas

- **Dentro del mismo disco**, `mv` cambia el nombre o la carpeta. Es el mismo archivo: el nacimiento no se mueve.
- **Entre dos discos**, no alcanza con cambiar el nombre. `mv` copia el archivo, le pone al nuevo las fechas de contenido y de acceso del original, y borra el viejo. El nacimiento y los metadatos son los de la mudanza.

Por eso «lo movieron» no es una historia completa. Falta decir desde dónde.

## Qué otro dato las separa

Supongamos que quedan dos: `mv` desde otro disco, o un programa que creó el archivo y le puso a mano esas dos fechas viejas. Las cuatro fechas son iguales en las dos. Mirarlas más tiempo no ayuda.

Hace falta un dato **que dé distinto según la historia**, y que esté en otro lado:

| Dato | Si se trajo de otro disco | Si se le pusieron las fechas |
| --- | --- | --- |
| Una copia de seguridad del otro disco, de antes del 14 | Puede tener el archivo con esas dos fechas | No tendría por qué tenerlo |
| El historial de comandos | Puede tener el `mv` | Puede tener un comando que cambia fechas |
| La fecha de metadatos, con más decimales | No separa: las dos la dejan nueva | No separa |

«Puede» está puesto a propósito. Si la copia de seguridad tiene el archivo, la primera historia gana mucho. Si no lo tiene, quizás no se hizo a tiempo.

> **Fuente:** que `mv` entre dos sistemas de archivos copia y conserva la fecha de contenido y la de acceso, de la norma [POSIX, mv](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/mv.html), **solo enlace**. Los tres pasos y el caso son propios.
