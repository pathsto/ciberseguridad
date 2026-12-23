# Dos números para decir «lo de siempre» (8 min)

«Hoy mandó mucho.» ¿Mucho comparado con qué? Para contestar hace falta haber escrito antes qué hace ese equipo un día cualquiera. Esa descripción se llama **línea de base** (*baseline*): unas pocas medidas, tomadas durante unos días, contra las que se compara el día siguiente.

En esta clase las medidas salen de **flujos**. Un flujo es un renglón que resume los paquetes que fueron de un equipo a otro por un rato: quién, a quién, a qué puerto, desde cuándo, cuántos paquetes y cuántos bytes. Lo anota un sensor puesto en el camino, y solo de lo que pasa por ahí.

Para cada equipo y cada día miramos tres cosas:

- los **bytes** que mandó;
- los **destinos**: a cuántas direcciones distintas les mandó algo;
- las **horas**, en UTC, en que empezó algún flujo.

## Un caso resuelto

**Caso ficticio.** En un taller de tapices, la computadora del telar mandó esto en siete días, en MB:

```text
lun 40   mar 42   mié 39   jue 41   vie 900   sáb 40   dom 43
```

**Paso 1: ordenar.** 39, 40, 40, 41, 42, 43, 900.

**Paso 2: la mediana**, el valor del medio. Hay siete, así que es el cuarto: **41**. Si la cantidad es par, no hay uno solo en el medio: se promedian los dos. Con catorce días son el séptimo y el octavo.

**Paso 3: el rango**, del menor al mayor: **de 39 a 900**.

¿Por qué la mediana y no el promedio? El promedio de esos siete días es 164 MB, y ningún día se pareció a eso. El viernes solo lo subió. La mediana casi no se entera de un día raro: si el viernes hubieran sido 9.000, seguiría en 41.

El rango es lo contrario: **un solo día raro lo estira**. Si mañana el telar manda 700 MB, estará dentro del rango, y va a ser diecisiete veces lo de un día común. Por eso van los dos números juntos, y por eso, cuando un extremo está muy lejos de la mediana, se busca qué pasó ese día antes de darlo por bueno.

## Las horas

El telar empezó algún flujo a estas horas:

| Hora UTC | Días en que aparece, de 7 |
| --- | --- |
| 12 a 20 | 7 |
| 22 | 2 |

Hace falta una regla para decir cuáles son habituales. En esta clase: **una hora es habitual si aparece en la mitad de los días o más**. Las de 12 a 20 lo son; la 22, no, aunque ya haya pasado dos veces. La mitad es una elección, como cualquier umbral. Lo que importa es escribirla antes de comparar y no cambiarla para que el resultado quede lindo.

## Dentro y fuera

Con la línea escrita, un día nuevo se compara sin opinar:

- los bytes o los destinos están **fuera** si superan el máximo o no llegan al mínimo;
- las horas están **fuera** si hay actividad en una que no es habitual.

Mandar mucho menos también es quedar fuera. Si el telar manda 2 MB, algo dejó de pasar.

> **Fuente:** la idea de armar un perfil con lo que se observa durante un período y comparar contra él es de [SP 800-94](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-94.pdf), §2.3.2, de Karen Scarfone y Peter Mell, NIST, dominio público en Estados Unidos. Cambios: síntesis en español, medidas, reglas y caso propios.
>
> **Solo consulta:** la [documentación de `statistics`](https://docs.python.org/es/3/library/statistics.html#statistics.median), de Python, define la mediana y dice que los valores atípicos, los que están muy lejos del resto, la mueven menos que al promedio.
