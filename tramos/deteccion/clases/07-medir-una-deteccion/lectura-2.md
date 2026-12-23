# Cuarenta para hablar de cuatrocientas (9 min)

Una regla ya dio cientos de alertas. Para saber su precisión habría que revisarlas todas, y cada una puede llevar media hora. La salida es revisar una parte y decir con honestidad cuánto se sabe del resto.

Hay tres pasos, y el orden importa: **criterio, sorteo, rango**.

## 1. El criterio, antes

¿Qué es una alerta «útil»? Si lo decidís mientras las mirás, el criterio se va acomodando a lo que encontrás. Escribilo antes, con lo que hacés en el borde y con lo que no se puede decidir.

**Caso ficticio.** Un taller de bicicletas tiene una regla que avisa cuando alguien abre la caja fuera de hora. Escribieron: «Es útil si nadie había avisado que iba a abrir. Si el aviso llegó después de la apertura, también es útil. Si no puedo averiguarlo, anoto “duda”».

Si a mitad de camino descubrís que faltaba un caso, se corrige el criterio **y se deciden todas de nuevo**. Con media muestra decidida de una forma y media de otra, el número no quiere decir nada.

## 2. El sorteo, sin elegir

Las 30 más nuevas son de esta semana, y esta semana pudo ser rara. Las 30 más graves no se parecen al resto. Las 30 más fáciles tampoco. Al sortear, cada alerta tiene la misma oportunidad de salir, y por eso la muestra puede hablar de todas.

Las que quedan en «duda» también cuentan. Si las sacás, la muestra pasa a ser «alertas fáciles». Se informan aparte, y el rango se calcula dos veces: como si ninguna sirviera y como si sirvieran todas.

## 3. El rango

El taller tuvo 300 alertas, sorteó 30 y encontró 6 útiles: el 20 %. ¿Cuántas de las 300 sirven? Con otro sorteo habrían salido 4 o 9. En lugar de un número, se da un rango.

Una forma de hacerlo es dar vuelta la pregunta: **si en las 300 hubiera tantas útiles, ¿sería raro haber sacado 6?**

| Si en las 300 hubiera… | ¿Qué tan raro sería lo que salió? |
| --- | --- |
| 20 útiles | Sacar 6 o más pasa en 1 de cada 100 sorteos. Muy raro |
| 60 útiles | Sacar 6 o más pasa en 58 de cada 100. Nada raro |
| 120 útiles | Sacar 6 o menos pasa en 1 de cada 100. Muy raro |

Un programa prueba todas las cantidades, de 0 a 300, y se queda con las que no hacen raro el resultado. Descarta las que lo dejan en el 2,5 % de una punta o de la otra:

```text
$ python3 rango.py 6 30 300
6 en 30, sorteadas de 300: 20,0 % de la muestra
rango del 95 %: de 25 a 113 en las 300
en porcentaje:  de 8,3 % a 37,7 %
```

El **95 %** describe al método, no a tu rango: de cada 100 muestras sorteadas así, cerca de 95 o más dan un rango que contiene el valor real. Volver a muestrear los propios datos, como en Probabilidad, da un resultado parecido.

> **Fuente:** el método que descarta los valores que harían raro el resultado es el de Clopper y Pearson, contado en [Binomial proportion confidence interval](https://en.wikipedia.org/w/index.php?title=Binomial_proportion_confidence_interval&oldid=1388356742), y la cuenta de un sorteo sin repetir, en [Hypergeometric distribution](https://en.wikipedia.org/w/index.php?title=Hypergeometric_distribution&oldid=1364778061), los dos de colaboradores de Wikipedia, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: explicación sin fórmulas y caso propio.

## Cuántas revisar

Con 400 alertas y un 20 % de útiles en la muestra, el rango queda así:

| Revisadas | Rango | Ancho |
| --- | --- | --- |
| 20 | de 6 % a 43 % | 37 puntos |
| 80 | de 13 % a 29 % | 16 puntos |
| 160 | de 16 % a 26 % | 10 puntos |

Con cuatro veces más trabajo, de 20 a 80, el ancho baja a algo menos de la mitad. Antes de sortear más, preguntate si la decisión cambia. Si vas a corregir la regla tanto con 13 % como con 29 %, ya alcanza.

## Te toca completar

El taller escribió: «El 25 % de las alertas sirve: 6 de 24. Sacamos 6 de las 30 porque no pudimos averiguar qué había pasado». Escribí qué está mal en esa cuenta y entre qué dos cantidades de útiles calcularías el rango. La respuesta está al final de la solución de la práctica.
