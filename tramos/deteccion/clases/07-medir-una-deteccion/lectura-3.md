# Lo que no avisó (8 min)

Hasta acá todo salió de las alertas. Pero lo que la regla dejó pasar no está en la lista de alertas: justamente, no avisó. **La sensibilidad no se puede calcular mirando solo los avisos.** Falta el número de abajo, cuántos problemas hubo.

## Tres maneras de buscarlo

**Sortear entre lo que no avisó.** Parece lo natural y casi nunca alcanza. Imaginá 5.000 eventos sin aviso. Sorteás 40, los revisás y ninguno es un problema:

```text
$ python3 rango.py 0 40 5000
0 en 40, sorteadas de 5000: 0,0 % de la muestra
rango del 95 %: de 0 a 359 en las 5000
en porcentaje:  de 0,0 % a 7,2 %
```

Podría haber ninguno o más de 300. Cuando lo que se busca es raro, el sorteo casi seguro no lo encuentra.

**Comparar con otra fuente.** Un reclamo, una auditoría o un registro distinto traen problemas que se conocieron por otro camino, y se mira en cuáles había aviso. Sirve, con un límite: son los problemas **que alguien notó**.

**Poner casos a propósito.** Se cargan eventos de prueba que la regla tendría que ver y se cuenta en cuántos avisa. Se sabe exactamente cuántos hubo, porque los pusiste vos.

## Treinta de treinta

Pusiste 30 casos y la regla avisó en los 30. ¿No se le escapa nada? Volvé a dar vuelta la pregunta. Si se le escapara 1 de cada 100, lo más común sería no ver ninguna falla en 30 casos. Si se le escapara 1 de cada 3, sería casi imposible. El **tope** es el porcentaje más alto que todavía no hace raro lo que viste.

Hay un atajo, la **regla del tres** (*rule of three*): con 0 fallas en *n* casos, el tope del 95 % es cerca de **3 dividido *n***. Con 30 casos son 3 ÷ 30: podría escaparse **hasta cerca de uno de cada diez**. La cuenta sin atajo da 9,5 %.

El tope no dice que se escape uno de cada diez. Dice que con 30 casos no podés descartarlo.

> **Fuente:** adaptado de [Rule of three (statistics)](https://en.wikipedia.org/w/index.php?title=Rule_of_three_(statistics)&oldid=1322415534), de colaboradores de Wikipedia, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: síntesis y aplicación a casos puestos a propósito. La página la da por buena con más de 30 casos; con 30 justos, el atajo y la cuenta difieren en medio punto.

## «Casos como esos»

El tope vale para casos como los que pusiste, y probados por separado. Fijate en dos trampas:

- **Treinta veces el mismo caso.** Si repetís el mismo cambio, desde la misma cuenta y en el mismo minuto, probaste un caso, no treinta.
- **Una forma que no pusiste.** Si todos entraron por la oficina, no sabés nada de los que entran por el teléfono. Ahí no hay tope: hay un «no se midió».

**Caso ficticio.** Una panadería tiene una regla que avisa si alguien cambia un precio sin pedido. Puso 60 cambios de prueba en la caja 1, en días y horas distintos, y avisó en los 60. La panadería también tiene una caja 2 y una tienda en internet. ¿Qué podés escribir de la caja 1? ¿Y de las otras dos? Contestá antes de seguir; la respuesta está al final de la solución de la práctica.

## Cómo se escribe una medición

Una medida de una regla se puede usar si dice cinco cosas: **qué** se midió, **sobre cuántos** casos, **de dónde** salieron, con qué **rango** y **qué no** se midió. Compará:

> «La regla tiene un 98 % de efectividad.»

> «En octubre, 6 de 30 alertas sorteadas de 300 fueron útiles: entre 25 y 113 en total. De 30 casos puestos en la caja, avisó en todos: de casos así podría escaparse hasta cerca del 10 %. No medimos lo que pasa por internet.»

La segunda es más larga y promete menos. También es la única con la que alguien puede decidir algo.

> **Solo consulta:** que una medida hecha con cuidado igual puede tener errores, y que un intervalo de confianza ayuda a verlos, en el §3.1.5 de [SP 800-55v1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-55v1.pdf), del NIST, el instituto de estándares de Estados Unidos, en inglés. Paráfrasis; la panadería es inventada.

## Para llevarte

- La precisión de un ensayo depende de cuántos problemas puso quien lo armó. No se traslada a un día común.
- Para medir las alertas reales: criterio escrito antes, sorteo entre todas y un rango.
- Lo que se escapa no está en las alertas. Con 0 perdidos en *n* casos puestos, el tope es cerca de 3 ÷ *n*, y vale solo para casos como esos.
- Decir qué no se midió es parte de la medición.
