# Lo que esconde un color

## Dos amarillos (8 min)

Una **matriz de riesgo** cruza cuántas veces pasa algo con cuánto cuesta cada vez, y da un color. Esta es la de la clase:

| Horas cada vez ↓ · Veces por año → | Baja: menos de 1 | Media: de 1 a 10 | Alta: más de 10 |
|---|---|---|---|
| **Alto:** más de 100 | Amarillo | Rojo | Rojo |
| **Medio:** de 10 a 100 | Verde | Amarillo | Rojo |
| **Bajo:** menos de 10 | Verde | Verde | Amarillo |

Los cortes son una decisión, no una ley. El NIST también propone una escala que ata cada palabra a un número: en su tabla G-3, «moderada» es de 1 a 10 veces por año. Esa tabla es para errores, accidentes y hechos naturales. La G-2, la de ataques a propósito, no dice cuántas veces por año.

**Caso ficticio.** Un taller de relojes tiene tres problemas medidos y puede aguantar hasta **400 horas** perdidas por un solo hecho:

| Problema | Veces por año | Horas cada vez | Color | Horas por año |
|---|---|---|---|---|
| Etiquetas cambiadas | 3 | 11 | Amarillo | 33 |
| Turnos perdidos | 8 | 95 | Amarillo | 760 |
| Inundación del depósito | 0,2 | 1000 | Amarillo | 200 |

Los tres son amarillos. Los dos primeros están en la misma casilla, y uno cuesta 23 veces lo que el otro. El color sirve para mostrar un panorama. **Para ordenar, volvé a los números.**

## Dos órdenes que no coinciden

- **Por horas por año:** turnos (760), inundación (200), etiquetas (33).
- **Por peor caso**, lo que cuesta una sola vez: inundación (1000), turnos (95), etiquetas (11).

Los dos están bien hechos: contestan preguntas distintas. El primero dice dónde se va más trabajo a la larga. El segundo, qué golpe es más grande.

Ojo con el 200 de la inundación. Es un promedio: ningún año cuesta 200 horas. La mayoría cuesta 0 y alguno cuesta 1000, que es más de lo que el taller aguanta. Por eso, antes de ordenar, compará cada peor caso con el límite. Si lo pasa, no alcanza con mirar el promedio.

## Cuando dos rangos se pisan

Con rangos, la comparación tiene una regla. **A va antes que B solo si el mínimo de A es mayor que el máximo de B.**

- A: de 90 a 200. B: de 20 a 60. No se pisan: va primero A.
- A: de 30 a 90. B: de 60 a 150. **Se pisan** entre 60 y 90. La respuesta correcta es: «con estos datos no se sabe cuál va primero».

No vale comparar los máximos ni los puntos medios para salir del paso. Sí vale decir **qué dato lo decidiría**: uno que achique un rango hasta que dejen de pisarse. Si hay que actuar hoy, elegí con otro criterio, como el peor caso, y escribí cuál usaste.

## Lo que las horas no cuentan

Las horas miden el trabajo de la organización. No miden el daño a otras personas: que se conozca su domicilio, que reciban un dato peligroso. Anotalo aparte, al lado del número. Un escenario barato en horas puede ir primero por eso.

## Para llevarte

- Un escenario tiene causa, hecho y consecuencia, y al final del año se puede decir si pasó.
- Cada número lleva un mínimo, un máximo y su fuente. Si no hay dato, se dice cuál falta.
- El mismo color puede esconder 33 y 760 horas por año.
- Si dos rangos se pisan, no se sabe cuál va primero. Decí qué dato lo decidiría.

> **Fuentes:** matriz adaptada de la tabla 5 de [A basic risk assessment and management method](https://www.ncsc.gov.uk/collection/risk-management/a-basic-risk-assessment-and-management-method), del NCSC del Reino Unido, en inglés. Contiene información del sector público con licencia [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Cambios: traducción, colores y cortes con números. NIST, [SP 800-30 Rev. 1](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-30r1.pdf) (2012), tablas G-2 y G-3 del apéndice G, en inglés, dominio público en EE. UU. El caso, los dos órdenes y la regla de los rangos son propios.
