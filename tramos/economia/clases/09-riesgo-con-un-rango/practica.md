**Ayuda permitida:** sin ayuda para predecir, calcular y escribir. Usá papel, calculadora, las lecturas de esta clase y una hoja de cálculo o Python. Para saber cómo se usa una función o un menú, vale la ayuda del programa. En la parte 1 abrís un documento en inglés y vale un traductor. Escribí cada predicción antes de comprobarla.

# Mil años de una editorial (138 min)

**Caso ficticio.** Una editorial de mapas quiere saber cuánto le cuestan los incidentes informáticos. Alguien ya lo escribió en una línea: «Perdemos 7200 por año». Tenés que comprobar de dónde sale ese número y reescribirlo de modo que sirva para decidir.

Podés cortar al final de la parte 4 y seguir otro día. Guardá la hoja o el programa, tu tabla y tus predicciones.

## La ficha

1. **Cada cuánto.** La persona que lleva los sistemas dio tres valores para la probabilidad de un incidente en un mes: 1 % si es optimista, 3 % lo más probable y 4 % si es pesimista. Lo dijo de memoria: no hay un registro.
2. **Cuánto cuesta.** Administración armó una lista de diez costos con facturas propias y de dos editoriales conocidas. Se toman como igual de probables: 2000, 3000, 4000, 5000, 6000, 8000, 12 000, 20 000, 40 000 y 100 000.
3. Hay un incidente por mes como máximo. Que haya uno no cambia la probabilidad del mes siguiente ni el costo del próximo.
4. Los montos están en pesos de enero y son inventados.

## 1. Lo que dice la fuente (20 min)

Abrí [NIST IR 8286A r1](https://nvlpubs.nist.gov/nistpubs/ir/2025/NIST.IR.8286Ar1.pdf). Está en inglés. Leé dos secciones: «2.3.2.2. Three-Point Estimation» (páginas 52 a 54 del documento, 63 a 65 del archivo) y «2.3.2.4. Monte Carlo Simulation» (56 y 57; 67 y 68 del archivo). Palabras que ayudan: *likelihood*, probabilidad de que pase; *impact*, el daño si pasa; *SME*, persona que conoce el tema; *phishing*, un engaño por mensaje para que alguien entregue datos o acceso; *expected value* (EV), promedio o valor esperado; *sigma* (σ), una medida de cuánto se dispersan los valores.

Contestá con tus palabras:

1. En el ejemplo del phishing, ¿cuáles son los tres valores y qué dos promedios saca? Rehacé las dos cuentas.
2. Da una fórmula para sigma: pesimista menos optimista, dividido 6. ¿Cuánto da en ese ejemplo?
3. Un intervalo del 68 % va de un sigma por debajo del promedio a un sigma por encima. Con tu sigma y el promedio de 52 500, ¿qué intervalo sale? Comparalo con el que imprime el texto.
4. ¿Para qué dice que sirve simular? ¿Dice que haga falta siempre?

**Si el documento no abre,** anotalo y usá este resumen. A una persona que conoce el tema se le piden tres valores de lo que costaría un phishing exitoso: 35 000 el optimista, 50 000 el más probable y 80 000 el pesimista, en dólares. El promedio simple da 55 000; con el más probable pesando cuatro veces, 52 500. Sigma es pesimista menos optimista, dividido 6. El texto dice que hay un 68,27 % de confianza en que la pérdida esté entre 39 000 y 66 000. Simular ayuda a ver un rango de valores posibles sorteando muchas veces las probabilidades y los costos; no siempre es necesario.

## 2. Predecir (8 min)

Vas a simular mil años de doce meses con 3 % por mes. Antes, escribí:

1. ¿Cuántos de los mil van a terminar sin ninguna pérdida?
2. Si los ordenás de menor a mayor pérdida, ¿cuánto se pierde en el año del medio?
3. ¿Cuántos van a perder más de 30 000?
4. Si repetís el sorteo, ¿cuánto creés que va a cambiar el promedio?

## 3. Mil años (35 min)

Elegí **una** de las dos formas. Las dos hacen lo mismo. Si no podés usar ninguna, andá a «Sin hoja ni programa», al final.

### Con una hoja de cálculo

Las fórmulas están escritas para LibreOffice Calc en español, que es gratuito. Si tu hoja las rechaza, probá con coma en lugar de punto y coma. Los nombres en inglés están en la tabla. `INDICE` va sin acento.

1. En A1 escribí `Probabilidad por mes` y en B1, `0,03`. En A4 a A13 escribí los diez costos de la ficha, uno por celda.
2. **Los sorteos.** En D2 escribí `=ALEATORIO()`: da un número entre 0 y 1. Copiá D2. En el cuadro de nombre, a la izquierda de la barra de fórmulas, escribí `D2:AA1001` y apretá Intro: se selecciona el bloque. Pegá. Si la hoja no llega hasta la columna AN o la fila 1001, agregalas antes. Las columnas D a O dicen si hubo un incidente en cada mes; las P a AA, cuánto costó.
3. **Dejalos fijos.** La hoja sortea de nuevo cada vez que recalcula. Con el bloque seleccionado, copialo y pegalo encima con Editar ▸ Pegado especial, solo los números. Tocá D2: tiene que mostrar un número, no una fórmula.
4. **Las pérdidas.** En AB2 escribí `=SI(D2<$B$1;INDICE($A$4:$A$13;ENTERO(P2*10)+1);0)`. Si el sorteo del mes es menor que la probabilidad, elige uno de los diez costos; si no, pone 0. Copiala y pegala en `AB2:AM1001`.
5. **El año.** En AN2 escribí `=SUMA(AB2:AM2)`. Copiala y pegala en `AN2:AN1001`.
6. En B15 a B20 escribí estas fórmulas, con su nombre al lado, en la columna A:

| Celda | Qué es | Fórmula | En inglés |
| --- | --- | --- | --- |
| B15 | Años sin pérdidas | `=CONTAR.SI(AN2:AN1001;0)` | `=COUNTIF(AN2:AN1001,0)` |
| B16 | Promedio | `=PROMEDIO(AN2:AN1001)` | `=AVERAGE(AN2:AN1001)` |
| B17 | Mediana | `=MEDIANA(AN2:AN1001)` | `=MEDIAN(AN2:AN1001)` |
| B18 | Percentil 95: el lugar 950 | `=K.ESIMO.MENOR(AN2:AN1001;950)` | `=SMALL(AN2:AN1001,950)` |
| B19 | Años con más de 30 000 | `=CONTAR.SI(AN2:AN1001;">30000")` | `=COUNTIF(AN2:AN1001,">30000")` |
| B20 | Año más caro: el lugar 1000 | `=K.ESIMO.MENOR(AN2:AN1001;1000)` | `=SMALL(AN2:AN1001,1000)` |

Las otras funciones, en inglés, son `RAND`, `IF`, `INDEX`, `INT` y `SUM`.

### Con Python

Guardá esto como `riesgo.py` y corré `python3 riesgo.py`. En Windows puede ser `py riesgo.py`.

```python
import random

PROBABILIDAD = 0.03   # de un incidente en un mes
SEMILLA = 1           # otro número entero da otros sorteos
COSTOS = [2000, 3000, 4000, 5000, 6000, 8000, 12000, 20000, 40000, 100000]

random.seed(SEMILLA)
totales = []
for anio in range(1000):
    total = 0
    for mes in range(12):
        hay_incidente = random.random()
        cual = random.random()
        if hay_incidente < PROBABILIDAD:
            total = total + COSTOS[int(cual * 10)]
    totales.append(total)

totales.sort()
print("Años sin pérdidas:", totales.count(0))
print("Promedio:", sum(totales) / 1000)
print("Mediana:", (totales[499] + totales[500]) / 2)
print("Percentil 95:", totales[949])
print("Años con más de 30000:", sum(t > 30000 for t in totales))
print("Año más caro:", totales[999])
```

`random.random()` da un número entre 0 y 1. `random.seed` fija el comienzo: con la misma semilla salen siempre los mismos sorteos, y con otra, otros. Las posiciones se cuentan desde 0, por eso el lugar 950 es `totales[949]`.

### Probala antes de creerle

Poné la probabilidad en **0**: los mil años tienen que terminar sin pérdidas. Ponela en **1**: no puede quedar ningún año sin pérdidas, y el promedio tiene que rondar 240 000, que son doce incidentes de 20 000. Si no da eso, revisá la fórmula de AB2 o el programa. Después volvé a 3 %.

Anotá los seis números en la primera fila de tu tabla:

| Corrida | Probabilidad | Años sin pérdidas | Promedio | Mediana | Percentil 95 | Años con más de 30 000 | Año más caro |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 3 % | | | | | | |
| 2 | 3 % | | | | | | |
| 3 | 3 % | | | | | | |
| 1 | 1 % | | | | | | |
| 1 | 4 % | | | | | | |

## 4. ¿Da lo que tiene que dar? (20 min)

1. Calculá **sin sortear** cuántos años de mil terminan sin pérdidas: 0,97 multiplicado por sí mismo doce veces, por mil. En la hoja, `=0,97^12*1000`.
2. Calculá el promedio sin sortear: 12 por 0,03 por el promedio de los diez costos.
3. Compará con tu corrida. Al armar la clase se corrió este modelo 12 000 veces: los años sin pérdidas quedaron siempre entre 634 y 745, y el promedio, entre 4730 y 9942. Si el tuyo queda afuera, lo más probable es un error. Revisá, en este orden, la probabilidad de B1, la lista de costos y que AN sume las doce columnas.
4. **Guardá primero la corrida 1:** en la hoja, hacé una copia del archivo; en Python, anotá la semilla. La usás en la parte 5. Después repetí el sorteo dos veces y anotá las corridas 2 y 3. En la hoja, escribí otra vez `=ALEATORIO()` en D2, copialo en `D2:AA1001` y dejalo fijo. En Python, cambiá la semilla.
5. ¿Cuál de los seis números cambió más de una corrida a otra? ¿Cuál menos? ¿Por qué el promedio se mueve tanto, si son mil años?
6. Volvé a tus predicciones de la parte 2 y explicá la que más se alejó.

**Para retomar:** guardá la tabla, los sorteos de la corrida 1 y las dos cuentas aparte.

## 5. Con 1 % y con 4 % (20 min)

Usá los sorteos de la corrida 1. Así, lo único que cambia es la probabilidad.

1. Predecí: si la probabilidad pasa de 3 a 1 %, ¿qué pasa con la mediana? ¿Y con el promedio?
2. Poné 1 % y después 4 %, y completá la tabla. Comprobá los años sin pérdidas y el promedio con las cuentas de la parte 4.
3. Con 1 %, mirá el percentil 95 y los años con más de 30 000. Si un informe mostrara solo el percentil, ¿qué quedaría afuera?
4. Compará dos distancias: la que hay entre los promedios de tus tres corridas de 3 % y la que hay entre los de 1 % y 4 %. ¿Cuál se achicaría si simularas cien mil años? ¿Qué harías para achicar la otra?

## 6. Dos frases (15 min)

Reescribí «Perdemos 7200 por año» en **dos frases**, para alguien que administra y no es del área técnica. Antes de abrir la solución, comprobá que:

- dicen cada cuánto no se pierde nada o cómo es un año común;
- dicen cada cuánto se pasa un monto alto, y cuál;
- cada número que depende de la probabilidad va con dos valores: el que da con 1 % y el que da con 4 %;
- si aparece el promedio, no suena a lo que se pierde cada año;
- dicen de dónde salen la probabilidad y los costos;
- dicen algo que no se sabe y que más sorteos no van a contestar;
- no tienen más precisión de la que hay: «6 a 9 de cada 10», no «61,27 %».

## 7. Dos riesgos iguales, sin guía (20 min)

**Caso ficticio.** Una distribuidora de libros aparta 15 000 por año para pagar incidentes. Lo que no se usa en el año va a otra cosa. Si un año necesita más que eso, no puede pagar los sueldos y cierra. Tiene dos riesgos:

- **El sistema de pedidos se corta.** Cada mes hay un 50 % de probabilidad de que pase, una vez como máximo. Cada corte cuesta 1200. Está medido: tienen el registro de cinco años.
- **Se pierde la base de clientes.** Se estima un 2 % de probabilidad por año, una vez como máximo. Costaría 360 000. Nunca pasó.

Alguien escribió:

> «Los dos riesgos valen lo mismo, 7200 por año. El percentil 95 del primero es 10 800 y el del segundo es 0. Así que el segundo es el menos peligroso, y hay que ocuparse del primero. De todos modos, antes de decidir hay que simular los dos».

Decidí qué riesgo atenderías primero. Contestá con tus cuentas qué parte de la nota es cierta y cuál no. Escribí las dos frases que pondrías en el informe para el segundo riesgo. Después suponé que el 2 % está mal y puede ser 1 o 4 %: ¿cambia tu decisión?

Antes de abrir la solución, anotá qué parte de tu respuesta te deja más dudas.

## Sin hoja ni programa

Si no pudiste usar ninguna de las dos formas, escribí primero tus predicciones. Después usá estos resultados, que salieron del programa de la parte 3. «Lugar» es la pérdida del año que queda ahí al ordenar los mil. El promedio, la mediana y el percentil los sacás vos.

| Corrida | Probabilidad | Suma de los mil años | Años en 0 | Lugar 500 | Lugar 501 | Lugar 950 | Más de 30 000 | Año más caro |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 3 % | 6 383 000 | 696 | 0 | 0 | 40 000 | 60 | 140 000 |
| 2 | 3 % | 7 082 000 | 694 | 0 | 0 | 40 000 | 71 | 202 000 |
| 3 | 3 % | 7 121 000 | 689 | 0 | 0 | 40 000 | 76 | 160 000 |
| 1 | 1 % | 2 228 000 | 879 | 0 | 0 | 8000 | 20 | 112 000 |
| 1 | 4 % | 7 968 000 | 619 | 0 | 0 | 40 000 | 70 | 142 000 |
