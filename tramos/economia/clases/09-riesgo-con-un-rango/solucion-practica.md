# Una resolución de referencia

Si usaste la hoja, tus sorteos son otros y los números de las partes 3 a 5 no tienen que coincidir justo. Si usaste el programa con las semillas 1, 2 y 3, sí. Las cuentas aparte y las de las partes 1 y 7 coinciden siempre.

## 1. La fuente

1. 35 000, 50 000 y 80 000 dólares. El promedio simple es 165 000 dividido 3, **55 000**. Con el más probable pesando cuatro veces, 315 000 dividido 6, **52 500**.
2. 80 000 menos 35 000 son 45 000; dividido 6, **7500**.
3. De **45 000 a 60 000**. El texto imprime de 39 000 a 66 000, que está a 13 500 del promedio, no a 7500. No coincide con su propia fórmula, y el documento no explica la diferencia. No se puede saber desde acá cuál de los dos quiso usar.
4. Para ver un rango de valores posibles cuando hay varias cosas inciertas a la vez. Dice que no siempre es necesario.

La tercera respuesta importa: una fuente seria también se comprueba. De ahí tomamos los tres valores y los dos promedios, que rehiciste y dan bien, y no los intervalos.

## 2 a 4. Mil años con 3 %

Esta es la salida del programa en macOS, con Python 3.14.3 y semilla 1:

```text
Años sin pérdidas: 696
Promedio: 6383.0
Mediana: 0.0
Percentil 95: 40000
Años con más de 30000: 60
Año más caro: 140000
```

Y la tabla completa, con las semillas 1, 2 y 3:

| Corrida | Probabilidad | Años sin pérdidas | Promedio | Mediana | Percentil 95 | Años con más de 30 000 | Año más caro |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 3 % | 696 | 6383 | 0 | 40 000 | 60 | 140 000 |
| 2 | 3 % | 694 | 7082 | 0 | 40 000 | 71 | 202 000 |
| 3 | 3 % | 689 | 7121 | 0 | 40 000 | 76 | 160 000 |
| 1 | 1 % | 879 | 2228 | 0 | 8000 | 20 | 112 000 |
| 1 | 4 % | 619 | 7968 | 0 | 40 000 | 70 | 142 000 |

**Las cuentas aparte.** 0,97 elevado a 12 es 0,694: unos **694** años sin pérdidas de cada mil. El promedio es 12 por 0,03 por 20 000, **7200**.

**Cuánto varía.** Los años sin pérdidas y la mediana casi no cambian. El año más caro cambia mucho, porque depende de un solo año. El promedio también se mueve bastante: de mil años, unos 36 incidentes cuestan 100 000 y suman la mitad de todo lo perdido. En una corrida salen 30 y en otra, 42. Por eso un promedio de 6383 no contradice el 7200. Tu percentil 95 puede dar otro valor, como 42 000 o 52 000: también está bien.

**Las predicciones.** Es común esperar que el año del medio pierda algo cercano a 7200. Pierde 0, porque casi siete de cada diez años terminan sin incidentes.

## 5. Con 1 % y con 4 %

- **La mediana** sigue en 0 en los tres casos: siempre hay más de la mitad de los años sin pérdidas. **El promedio** baja a la tercera parte con 1 %.
- **Cuentas aparte.** Con 1 %, 886 años y 2400. Con 4 %, 613 años y 9600. La corrida del 4 % dio 7968: son los sorteos de la corrida 1, que también había salido baja con 3 %.
- **El percentil 95 con 1 %** da 8000 en esta corrida. Suena tranquilo, y aun así 20 años de mil pierden más de 30 000. El percentil no avisa nada de ellos, porque son menos de 50.
- **Las dos distancias.** Entre las tres corridas de 3 % hay 738. Entre 1 y 4 %, 5740. La primera se achica simulando más: con cien mil años, el programa dio 7193 para 3 %. La otra no: con cien mil años para 1 %, dio 2368, y la distancia sigue ahí. Para achicarla hay que averiguar cada cuánto pasa: buscar incidentes en facturas y correos de los últimos años, y empezar a anotarlos.

## 6. Dos frases

Una versión posible:

> «Lo más común es un año sin pérdidas, entre 6 y 9 de cada 10; entre 2 y 10 de cada 100 pierden más de 30 000, y repartido entre muchos años el promedio está entre 2400 y 9600.
>
> Sale de simular mil años con una probabilidad de 1 a 4 % por mes, que una persona estimó de memoria, y con diez costos sacados de facturas propias y de dos editoriales conocidas; no sabemos cuál de esas probabilidades es la nuestra ni si un incidente puede costar más de 100 000».

La tuya sirve si pasa la lista de la consigna. No hace falta que use el percentil 95. Si solo dice «entre 2400 y 9600 por año», todavía falta lo principal: que la mayoría de los años no se pierde nada y que algunos se pierde mucho más.

El «entre 2 y 10» sale de la distribución exacta, calculada aparte: 2,4 % con 1 % por mes y 9,5 % con 4 %. En la corrida de la tabla dieron 20 y 70 de mil. Si escribiste «entre 2 y 7» con esos datos, está bien.

## 7. Los dos riesgos

**Atendería primero el segundo**, la base de clientes.

**Qué es cierto.** Los dos promedios: 12 por 0,50 por 1200 son 7200, y 0,02 por 360 000 también. Los dos percentiles también están bien. El del segundo es 0 porque 98 de cada 100 años no pasa nada.

**Qué no.**

- **Que el segundo sea el menos peligroso.** El primero cuesta como máximo 12 por 1200, 14 400 en un año: con 15 000 apartados siempre alcanza. El segundo cierra la empresa cuando pasa. El percentil 95 no lo ve, porque pasa en menos de 5 de cada 100 años.
- **Que haya que simular.** Del primero alcanza con el máximo. El segundo tiene dos resultados: 0 o 360 000. No hay nada que un sorteo agregue.

Y no espera a pasar justo una vez cada 50 años: la probabilidad de que ocurra al menos una vez en diez años es 1 menos 0,98 elevado a 10, 18 %.

**Las dos frases.**

> «En 98 de cada 100 años no pasa nada; en los otros 2 se pierden 360 000 y la distribuidora cierra, porque tiene 15 000 apartados.
>
> El 2 % es una estimación, porque nunca pasó; no sabemos cuánto se aleja del valor real, y tampoco está medido el costo».

**Con 1 o con 4 %** la decisión es la misma. En los dos casos el promedio y la frecuencia cambian, pero cuando ocurre no hay con qué pagarlo. Acá conocer mejor la frecuencia no cambia qué riesgo va primero, aunque sí puede cambiar cuánto conviene gastar en él.

Atender primero no quiere decir gastar cualquier monto ni olvidarse de los cortes, que sí cuestan 7200 por año. Si elegiste los cortes porque son más seguros o más fáciles de arreglar, fijate qué dato usaste: el caso no dice cuánto cuesta arreglar ninguno de los dos, y los cortes nunca pasan lo apartado.
