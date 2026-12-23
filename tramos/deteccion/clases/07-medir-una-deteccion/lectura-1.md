# El mismo acierto, otro día (8 min)

Una regla de detección avisa cuando ve algo que podría ser un problema. Antes de usarla se la ensaya: se le pasan eventos de los que ya se sabe la respuesta y se cuenta cuántas veces acierta. Ese resultado es cierto. Lo que suele fallar es llevarlo tal cual al trabajo de todos los días.

## Dos preguntas distintas

Con las alertas de una regla se pueden hacer dos cuentas, y las dos suenan a «cuánto acierta»:

- **Precisión** (*precision*): de los avisos que dio, ¿cuántos eran ciertos? Se divide por los **avisos**.
- **Sensibilidad** (*recall*): de los problemas que hubo, ¿en cuántos avisó? Se divide por los **problemas**.

El número de arriba es el mismo en las dos: los problemas con aviso. Cambia el de abajo.

Los nombres traen dos confusiones. La sensibilidad también se llama *exhaustividad*. Y «precisión», cuando se habla de estimaciones, quiere decir otra cosa: cuánto cambiaría el número con otra muestra. Acá es siempre la parte de los avisos que eran ciertos.

> **Solo consulta:** las dos definiciones, aplicadas a alertas, en «Alerting Considerations», de [The Site Reliability Workbook, capítulo 5](https://sre.google/workbook/alerting-on-slos/), en inglés. Paráfrasis.

## Un caso resuelto

**Caso ficticio.** Un club de remo guarda los datos de sus socios. Una regla avisa cuando parece que alguien se lleva la lista sin permiso. La ensayan con 50 descargas sin permiso y 50 normales:

| | Con aviso | Sin aviso |
| --- | --- | --- |
| Sin permiso | 45 | 5 |
| Normales | 1 | 49 |

- **Sensibilidad:** 45 de 50, el 90 %.
- **Avisos por error:** 1 de 50 normales, el 2 %.
- **Precisión:** hubo 45 + 1 = 46 avisos, y 45 eran ciertos. Son el 98 %.

Ahora la regla pasa a mirar un día común, con 5.000 eventos y 2 descargas sin permiso. Si se comporta igual que en el ensayo:

1. **Los problemas.** Avisa en el 90 % de 2: se esperan 1,8.
2. **Lo normal.** Quedan 4.998 eventos. Avisa por error en el 2 %: casi 100.
3. **Los avisos.** 1,8 + 100 dan unos 102.
4. **La precisión.** 1,8 de 102: menos de 2 de cada 100.

La regla es la misma y se equivoca igual de poco. Lo que cambió es la **tasa base** (*base rate*): qué parte de los eventos es un problema, antes de mirar ningún aviso. En el ensayo era la mitad. En un día común, 2 de 5.000.

## Quién eligió ese 98 %

Esta es la misma regla con distintas cantidades de problemas en 5.000 eventos:

| Problemas | Avisos ciertos | Avisos por error | Precisión |
| --- | --- | --- | --- |
| 500 | 450 | 90 | 83 % |
| 50 | 45 | 99 | 31 % |
| 2 | 1,8 | 100 | 2 % |

La precisión del ensayo depende de cuántos casos de cada tipo puso quien lo armó. Con mitad y mitad, casi cualquier regla razonable queda bien. Por eso no se puede anunciar como si fuera la de todos los días.

La sensibilidad y la parte de avisos por error se pueden trasladar mejor, porque cada una se mide dentro de un solo grupo. Pero también suponen algo: que los casos del ensayo **se parecen** a los que van a llegar. Si las 50 descargas sin permiso eran todas iguales, ese 90 % habla de esa forma y de ninguna otra.

## Para llevarte de este bloque

Del ensayo se toman dos números, no uno: en cuántos problemas avisa y en cuántos eventos normales se equivoca. Con ellos y con la tasa base del lugar se calcula qué esperar. La precisión real se mide después, con las alertas de verdad. Ese es el próximo bloque.

> **Fuente:** que la precisión y la sensibilidad comparten el número de arriba y cambian el de abajo está adaptado de [Precisión y exhaustividad](https://es.wikipedia.org/w/index.php?title=Precisi%C3%B3n_y_exhaustividad&oldid=165808233), de colaboradores de Wikipedia, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: síntesis y aplicación a alertas. El club y sus números son propios.
