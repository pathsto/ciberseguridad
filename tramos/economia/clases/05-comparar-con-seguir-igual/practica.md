**Ayuda permitida:** sin ayuda. Usá papel, una calculadora, una hoja de cálculo si querés y las lecturas de esta clase. En la parte 1 abrís una página y podés usar un diccionario. Escribí cada predicción antes de hacer la cuenta.

# Trescientos pedidos por mes (138 min)

**Caso ficticio.** En una cadena de ferreterías, cada vez que alguien necesita entrar a un programa o a una carpeta hace un pedido. El equipo de sistemas lo lee, decide y da el acceso. Son 300 pedidos por mes y quieren automatizarlos. Tenés que comparar opciones, encontrar qué daría vuelta la decisión y decir qué averiguarías antes.

Podés cortar al final de la parte 4 y seguir otro día. Guardá la ficha, tu hoja y tus predicciones.

## La ficha

| Dato | Estimación |
| --- | --- |
| Pedidos por mes | 300 |
| Minutos por pedido, hoy | 12 |
| Horas para construir la automatización | 160 |
| Horas de mantenimiento por mes | 10 |
| Minutos para revisar cada pedido automatizado | 4 |
| Pedidos automatizados que salen mal | 6 % |
| Minutos para corregir cada uno que sale mal | 45 |

1. Se revisan todos los pedidos automatizados. Los que salen mal se descubren en esa revisión, antes de dar el acceso, y llevan 45 minutos **además** de los 4.
2. Lo que se elija se usa **12 meses** y después se reemplaza. Los meses se cuentan desde que empieza a funcionar. Lo que pasa antes es igual en todas las opciones.
3. La empresa acepta un cambio si en esos 12 meses recupera las horas invertidas.
4. Todas las horas son del mismo equipo, que tiene otros trabajos esperando. Una hora ahorrada vale lo mismo que una invertida.
5. Los números son inventados.

## 1. Lo que dice la fuente (20 min)

Abrí [The Green Book 2026](https://www.gov.uk/government/publications/the-green-book--2/the-green-book-2026#business-as-usual). Está en inglés. Es una guía para el gasto público británico: tomamos el método, no sus reglas. Palabras que ayudan: *proposal*, la propuesta que se evalúa; *appraisal*, la comparación de opciones antes de decidir; *benchmark*, el punto de comparación; *forecast error*, la diferencia entre lo calculado y lo que pasó; *preferred option*, la opción que va ganando.

Leé tres secciones: «Business as usual», [«Optimism bias»](https://www.gov.uk/government/publications/the-green-book--2/the-green-book-2026#optimism-bias) y [«Sensitivity analysis and switching values»](https://www.gov.uk/government/publications/the-green-book--2/the-green-book-2026#sensitivity-analysis-and-switching-values). Contestá con tus palabras:

1. ¿Por qué dice que seguir igual no es lo mismo que no hacer nada?
2. ¿Qué tres cosas suelen salir distintas de lo previsto, y para qué lado?
3. ¿De dónde tiene que salir el porcentaje para corregir? ¿Qué se usa si no hay datos propios?
4. ¿Qué dos preguntas pone como ejemplo de valor límite? Decilas sin usar NPSV, que es una forma de llamar al saldo total de una opción en dinero.

**Si la página no abre,** anotalo y usá este resumen. Seguir igual es lo que se espera si continúa lo actual y no se hace la propuesta. No es no hacer nada: la gente va a seguir actuando para lograr lo suyo, y eso tiene costos, beneficios y riesgos. Los costos suelen ser más altos que lo previsto, los beneficios más bajos y los tiempos más largos. La corrección sale de los errores pasados de la propia organización; si no hay datos, hay valores generales en otra guía. Un valor límite es el que tendría que tomar un dato para que la opción deje de convenir. Ejemplos: cuándo queda por debajo de otra opción y cuándo su saldo pasa a ser negativo.

## 2. Seguir igual o automatizar (18 min)

1. Sin calcular, predecí: ¿cuántas de las horas de hoy desaparecen con la automatización?
2. Calculá cuántas horas por mes cuesta seguir igual.
3. Calculá cuántas costaría con la automatización: revisar, corregir y mantener. Dejá los tres números a la vista.
4. Calculá el ahorro neto por mes, en cuántos meses se recupera lo invertido y el saldo a los 12 meses.

Después armá la hoja. Poné los nombres en la columna A y estos valores y fórmulas en la B:

```text
B1   300                              Pedidos por mes
B2   12                               Minutos por pedido, hoy
B3   160                              Horas para construir
B4   10                               Mantenimiento por mes
B5   4                                Minutos para revisar
B6   6                                Porcentaje que sale mal
B7   45                               Minutos para corregir
B8   12                               Meses de uso
B9   =B1*B2/60                        Seguir igual, horas por mes
B10  =(B1*B5+B1*B6/100*B7)/60+B4      Automatizar, horas por mes
B11  =B9-B10                          Ahorro neto por mes
B12  =B3/B11                          Meses para recuperar
B13  =B11*B8-B3                       Saldo en los meses de uso
```

El porcentaje va como 6, no como 6 %: la fórmula ya lo divide por 100. Si B11 da cero o negativo, no hay ahorro y B12 no significa nada.

**Comprobá la hoja** con otros números antes de confiar en ella: 100 pedidos, 6 minutos hoy, 18 horas de construcción, 1 de mantenimiento, 3 minutos de revisión, 10 de porcentaje, 12 minutos para corregir y 12 meses. Tiene que dar 2 horas de ahorro, 9 meses y un saldo de 6. Si no da, revisá B10. Después volvé a los datos de la ficha y compará con lo que hiciste a mano.

Si trabajás sin hoja, hacé las mismas cuentas en papel.

## 3. La construcción se alarga (10 min)

Los tres trabajos anteriores del equipo se calcularon en 100, 40 y 70 horas. Llevaron 130, 52 y 91.

1. ¿Qué porcentaje de más llevó cada uno?
2. Predecí si, corregida así, la automatización todavía cumple la regla 3.
3. Corregí las 160 horas y calculá otra vez los meses y el saldo.

## 4. Un dato por vez (28 min)

Volvé a poner 160. En esta parte cambiás un solo dato y dejás los demás como en la ficha.

**El porcentaje que sale mal.**

1. Predecí: ¿hasta qué porcentaje se recupera en 12 meses? ¿Desde cuál no se recupera nunca?
2. Encontrá el primero. Una forma: ¿cuánto hay que ahorrar por mes para recuperar 160 en 12 meses? De las 60 horas de hoy, ¿cuántas quedan entonces para corregir? ¿Cuántos pedidos son? ¿Qué parte de 300?
3. Encontrá el segundo de la misma manera, con un ahorro de cero.
4. **Comprobá los dos en la hoja.** Escribí la cuenta en B6, no el número redondeado: por ejemplo, si te dieran 20 pedidos, `=20/300*100`. El primero tiene que dar 12 meses justos y el segundo, un ahorro de cero. Con el segundo, B12 divide por cero y puede mostrar un error: es lo esperado; mirá B11. Si aparece un número casi cero, es por redondeo.

**Los otros.** Encontrá el valor que da 12 meses justos en cada uno y comprobalo en la hoja:

| Dato | Ficha | Límite a 12 meses |
| --- | --- | --- |
| Horas para construir | 160 | |
| Mantenimiento por mes | 10 | |
| Minutos para revisar | 4 | |
| Minutos por pedido, hoy | 12 | |

5. ¿Hay alguna cantidad de horas de construcción que haga que no se recupere nunca, aunque el programa se usara para siempre? ¿Por qué?
6. Poné ahora las horas corregidas de la parte 3. ¿Cuál es el límite de fallas para 12 meses? Comparalo con el 6 % de la ficha.

**Para retomar:** volvé a poner 160 y 6. Guardá la hoja y los límites.

## 5. Pedir menos aprobaciones (22 min)

Alguien miró qué se pide. De los 300 pedidos, 75 son para tres cosas que usa todo el personal: el calendario, los manuales y la reserva de salas. En los últimos seis meses no se rechazó ninguno. Propone dar esas tres cosas a cada persona cuando entra a trabajar y sacarlas cuando se va, sin pedido. No se automatiza nada.

- Prepararlo lleva **30 horas**.
- Mirar una vez por mes que las tres listas estén al día lleva **3 horas**.
- Esos 75 también llevan 12 minutos cada uno: se midieron aparte.
- Los otros 225 siguen igual que hoy. De esos se rechazaron **31** en seis meses. Hay pedidos para ver sueldos y datos de clientes.

1. Predecí cuál de las tres opciones deja mejor saldo a los 12 meses.
2. Calculá las horas por mes de esta opción, su ahorro neto, en cuántos meses se recupera y su saldo.
3. Completá la tabla con las estimaciones de la ficha:

| | Seguir igual | Automatizar | Pedir menos aprobaciones |
| --- | --- | --- | --- |
| Horas invertidas | 0 | 160 | 30 |
| Horas por mes | | | |
| Ahorro neto por mes | — | | |
| Meses para recuperar | — | | |
| Total en 12 meses | | | |
| Saldo | — | | |

**Comprobala:** el total de seguir igual menos el total de cada opción tiene que dar su saldo. Si no da, contaste algo dos veces o te falta lo invertido.

4. Corregí también las 30 horas con el porcentaje de la parte 3. ¿Cambia el orden?
5. Alguien pide hacer las dos cosas: primero sacar los 75 pedidos y después automatizar los 225 que quedan, con las mismas 160 horas de construcción y 10 de mantenimiento. ¿Cuánto ahorraría por mes la automatización ahora? ¿Se recupera en 12 meses?
6. Otra persona dice: «Si sacar 75 aprobaciones ahorra tanto, saquemos las 300». Contestale con un dato de la lista y con algo que la cuenta en horas no muestra.

## 6. Qué conviene averiguar (18 min)

Hasta acá gana una opción. ¿Qué dato podría cambiar eso? Para que automatizar le gane, su saldo tiene que pasar el de pedir menos aprobaciones.

1. Encontrá con qué porcentaje de fallas las dos opciones dejan el mismo saldo. Usá las 160 y las 30 horas de la ficha. Comprobalo en la hoja.
2. Compará tus límites con esta tabla. La última columna ya está calculada para los demás datos:

| Dato de la automatización | Rango razonable | De dónde sale | Empata con pedir menos en |
| --- | --- | --- | --- |
| Horas para construir | 160 a 208 | Los tres trabajos anteriores | 84 |
| Mantenimiento por mes | 9 a 12 | Un programa parecido que ya usan | 3,7 |
| Minutos para revisar | 3,5 a 4,5 | Cronometrados | 2,7 |
| Minutos para corregir | 40 a 50 | Cronometrados | 23,9 |
| Minutos por pedido, hoy | 11,5 a 12,5 | Cronometrados en 100 pedidos | 13,7 |
| Pedidos que salen mal | 2 % a 15 % | Ver abajo | (tu resultado) |

El 6 % sale de una prueba en papel: escribieron las reglas del programa y las aplicaron a 50 pedidos viejos, elegidos porque eran claros. Tres salieron mal. En otras dos automatizaciones del equipo, el porcentaje fue 2 y 15.

3. Para cada dato, anotá si su rango cruza el límite de 12 meses, el del empate, los dos o ninguno. Los minutos para corregir no los calculaste en la parte 4: su límite de 12 meses es 55,6.
4. Si pudieras averiguar **uno solo** antes de decidir, ¿cuál sería? Justificalo con la tabla.
5. ¿Qué tiene de flojo la prueba de los 50 pedidos? Proponé una mejor, sin construir nada y sin dar ningún acceso. Escribí antes de hacerla qué harías con cada resultado.
6. En el mejor caso, 2 % de fallas, ¿cuánto más dejaría automatizar que pedir menos aprobaciones? ¿Cuántas horas gastarías en averiguarlo?

## 7. Las actualizaciones, sin guía (22 min)

**Caso ficticio.** Una empresa de catering tiene 40 computadoras. Una persona instala a mano las actualizaciones de seguridad: 15 minutos por computadora y por mes. Le ofrecen una herramienta sin licencia paga que las instala sola.

- Ponerla a funcionar lleva 45 horas.
- Mantenerla lleva 2 horas por mes, tenga las computadoras que tenga.
- Cada mes falla en el 5 % de las computadoras, y arreglar cada una lleva 60 minutos.
- Con las dos formas, todas quedan al día dentro del mismo mes.
- 30 de las 40 computadoras ya están vendidas. Al terminar el mes 5 las reemplazan por otras que se actualizan solas y no piden trabajo. La fecha está firmada. Las otras 10 siguen igual.
- La comparación es a 12 meses. Las horas de esa persona tienen otro uso.
- La herramienta empezaría a funcionar el primer día del mes 1. Las 45 horas se cuentan aparte.

Alguien escribió:

> «Hoy son 10 horas por mes y con la herramienta serían 4. Las 45 horas se recuperan en siete meses y medio, así que en el año ganamos 27. En cambio, no hacer nada nos cuesta 120 horas. Hagámoslo».

Decidí si conviene. Contestá con tus cuentas qué parte de la nota es cierta y cuál no. Escribí un dato que te haría decidir lo contrario, desde qué valor, y comprobá que con ese valor el saldo dé cero.

Antes de abrir la solución, anotá qué parte de tu cuenta te deja más dudas.
