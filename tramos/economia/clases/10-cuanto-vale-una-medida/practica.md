**Ayuda permitida:** sin ayuda para las cuentas y las decisiones. Usá papel, una hoja de cálculo o Python, y las lecturas de esta clase. En las partes 1 y 5 abrís páginas en inglés y podés usar un traductor. Para la hoja o Python vale la documentación. Escribí cada predicción antes de hacer la cuenta.

# Cinco opciones para un mismo riesgo (141 min)

**Caso ficticio.** Una cooperativa de tejedores vende por internet. Cada tanto un incidente deja sin funcionar la tienda y el depósito. Tenés que comparar cuatro formas de tratar ese riesgo, sumar un seguro y decidir dos veces.

Podés cortar al final de la parte 4 y seguir otro día. Guardá la ficha, tu tabla, los sorteos y tus predicciones.

## La ficha

- Cada mes hay un **3 %** de probabilidad de un incidente, y nunca más de uno en el mismo mes. Lo que pasa un mes no cambia lo que pasa en otro.
- Un incidente cuesta uno de estos diez montos, todos con la misma probabilidad: 2000, 3000, 4000, 5000, 6000, 8000, 12 000, 20 000, 40 000 y 100 000 pesos. El promedio es **20 000**.

| Opción | Costo por año | Qué hace |
| --- | --- | --- |
| Nada | 0 | Seguir como hoy |
| Frecuencia: segundo factor para entrar a todos los sistemas | 3000 | Baja a la mitad la cantidad de incidentes |
| Cada pérdida: copias separadas y un plan ensayado para volver a vender | 2500 | Baja a la mitad lo que cuesta cada incidente |
| Las dos | 5500 | Cada una funciona igual con o sin la otra |

1. «Pérdida» es lo que la cooperativa paga por los incidentes de un año. El costo de la medida se paga siempre y va aparte.
2. «Total» es el costo de la medida más la pérdida promedio.
3. Los números son inventados, también que las medidas bajen a la mitad. No los uses para una organización real.

## 1. Lo que dicen dos fuentes (16 min)

Abrí [The Green Book 2026](https://www.gov.uk/government/publications/the-green-book--2/the-green-book-2026#expressing-uncertainty-in-quantitative-terms), una guía británica para comparar gastos públicos, y leé «Expressing uncertainty in quantitative terms». Palabras que ayudan: *expected value*, el promedio que sale de multiplicar cada valor por su probabilidad y sumar; *range*, el rango: el valor más bajo y el más alto que son razonables; *P90*, el valor que nueve de cada diez casos no pasan.

1. ¿Qué dos cosas propone dar como la forma más simple de mostrar que algo es incierto?
2. ¿Qué son los *tail risks* y qué dice de los intervalos y del P90 cuando hay uno?

Después abrí [Embracing Risk](https://sre.google/sre-book/embracing-risk/), del libro de Google sobre cómo mantener servicios funcionando, y buscá el **primer** apartado que se llama «Cost». Compara lo que cuesta subir la disponibilidad, la parte de los pedidos que se atienden bien, con lo que se gana.

3. ¿De dónde salen los 900 dólares? ¿Qué harías si la mejora costara 1200?
4. ¿Qué número de tu ficha cumple el papel de esos 900 para la medida de la frecuencia? Decilo con palabras; lo calculás en la parte 3.

**Si una página no abre,** anotalo y usá este resumen. The Green Book pide una estimación central y un rango alrededor, con los supuestos explicados. Los *tail risks* son resultados raros con costos extremos; los intervalos y el P90 muchas veces no los reflejan bien. En el libro de Google, un servicio que ingresa un millón de dólares pasa de atender bien el 99,9 % de los pedidos al 99,99 %. Es 0,09 % más, y 0,09 % de un millón son 900. Si la mejora cuesta menos, conviene; si cuesta más, no.

## 2. Antes de la cuenta (5 min)

Sin calcular, escribí:

1. el orden de las cuatro opciones, del total más bajo al más alto;
2. cuál deja menos años con pérdidas de más de 60 000;
3. si las dos juntas ahorran lo mismo, más o menos que la suma de cada una por separado.

No lo cambies después.

## 3. El promedio, a mano (20 min)

1. Calculá cuántos incidentes hay por año en promedio y cuánto se pierde por año sin hacer nada.
2. Completá la tabla:

| | Costo | Pérdida promedio que queda | Pérdida que evita | Total |
| --- | --- | --- | --- | --- |
| Nada | 0 | | 0 | |
| Frecuencia | 3000 | | | |
| Cada pérdida | 2500 | | | |
| Las dos | 5500 | | | |

3. Sumá lo que evita cada medida sola y comparalo con lo que evitan las dos juntas. Explicá la diferencia en una frase, sin usar la palabra «porcentaje».
4. Si la segunda medida ya está puesta, ¿cuánto evita sumar la primera? ¿Conviene, por el promedio?
5. ¿Cuánto tendría que bajar la frecuencia la primera medida, sola, para pagarse? Comprobalo: con ese número, el total tiene que dar lo mismo que no hacer nada.

**Control:** en todas las filas, la pérdida que queda más la que evita da lo mismo. Si no, revisá esa fila.

## 4. El año muy malo, con sorteos (34 min)

El promedio no dice cuántos años pasan de 30 000 o de 60 000. Para eso vas a sortear mil años de doce meses. Elegí **uno** de los tres caminos.

### Camino A: hoja de cálculo

Cada fila es un año. En las columnas A a L va un número al azar por mes: si es menor que la probabilidad, ese mes hubo un incidente. En las columnas M a X va lo que costaría. En Z a AC, la pérdida del año con cada opción.

Primero poné en la fila 1 estos **valores de control**, para saber si las fórmulas están bien:

```text
A1        =1/100
B1        =2/100
C1 a L1   =1/2
M1        40000
N1        100000
O1 a X1   2000
```

Después, las cuatro fórmulas:

```text
Z1    =SUMAPRODUCTO((A1:L1<3/100)*M1:X1)       Nada
AA1   =SUMAPRODUCTO((A1:L1<15/1000)*M1:X1)     Frecuencia
AB1   =Z1/2                                    Cada pérdida
AC1   =AA1/2                                   Las dos
```

`SUMAPRODUCTO` recorre los doce meses y suma el costo solo de los meses que cumplen la condición. Con los valores de control tiene que dar **140 000, 40 000, 70 000 y 20 000**. Si no, corregí antes de seguir.

Ahora reemplazá los valores de control por los sorteos y copiá la fila 1, de A a AC, hasta la fila 1000:

```text
A1 a L1   =ALEATORIO()
M1 a X1   =ELEGIR(ALEATORIO.ENTRE(1;10);2000;3000;4000;5000;6000;8000;12000;20000;40000;100000)
```

`ALEATORIO` da un número entre 0 y 1. `ALEATORIO.ENTRE` da un entero, y `ELEGIR` toma el monto que está en ese lugar de la lista.

Por último, los resultados. Poné los nombres de las opciones en AG1 a AJ1. Escribí estas fórmulas en AG y copialas hasta AJ:

```text
AG2   =CONTAR.SI(Z$1:Z$1000;0)/10           % de años sin pérdidas
AG3   =CONTAR.SI(Z$1:Z$1000;">30000")/10    % de años con más de 30 000
AG4   =CONTAR.SI(Z$1:Z$1000;">60000")/10    % de años con más de 60 000
AG5   =PROMEDIO(Z$1:Z$1000)                 pérdida promedio de estos mil años
```

Si tu programa no reconoce un nombre, probá en inglés: `SUMPRODUCT`, `RAND`, `CHOOSE`, `RANDBETWEEN`, `COUNTIF` y `AVERAGE`. En LibreOffice en español, la primera es `SUMA.PRODUCTO`. Si marca un error en los `;`, separá con comas.

**Las cinco corridas.** Cada vez que cambiás una celda, la hoja sortea todo de nuevo. Aprovechalo: copiá el cuadro de resultados y pegalo más abajo con pegado especial, **solo valores**. Hacelo cuatro veces. Después seleccioná A1:X1000, copiá y pegá en el mismo lugar, solo valores: los sorteos quedan fijos. El cuadro que ves ahora es la **quinta corrida** y es la que vas a usar. Comprobalo: escribí algo en una celda vacía y mirá que ningún resultado cambie.

### Camino B: Python

Guardá esto como `medidas.py` y corré `python3 medidas.py`:

```python
import random

valores = [2000, 3000, 4000, 5000, 6000, 8000, 12000, 20000, 40000, 100000]


def sortear(semilla, anios=1000):
    azar = random.Random(semilla)
    return [[(azar.random(), valores[int(azar.random() * 10)]) for mes in range(12)]
            for anio in range(anios)]


opciones = {
    "nada": (0.03, lambda monto: monto),
    "frecuencia": (0.015, lambda monto: monto),
    "cada perdida": (0.03, lambda monto: monto / 2),
    "las dos": (0.015, lambda monto: monto / 2),
}

print("corrida opcion        sin perdidas  mas de 30000  mas de 60000  promedio")
for semilla in range(1, 6):
    anios = sortear(semilla)
    for nombre, (probabilidad, queda) in opciones.items():
        totales = [sum(queda(monto) for suerte, monto in anio if suerte < probabilidad)
                   for anio in anios]
        cero = sum(total == 0 for total in totales) / 10
        mas30 = sum(total > 30000 for total in totales) / 10
        mas60 = sum(total > 60000 for total in totales) / 10
        promedio = sum(totales) / 1000
        print(f"{semilla:<7} {nombre:<13} {cero:>10.1f} % {mas30:>11.1f} % {mas60:>11.1f} % {promedio:>9.0f}")
```

`sortear` arma mil años con doce pares cada uno: un número al azar y un monto. La **semilla** es el número con el que empieza el sorteo: con la misma, sale siempre igual. Cada opción tiene su probabilidad por mes y una función corta, `lambda`, que dice cuánto queda por pagar de cada pérdida. Las cuatro usan los mismos sorteos. La corrida 5 es la que vas a usar.

### Camino C: la salida ya hecha

Si no podés hacer ninguno de los dos, usá la que está al final de esta página. La corrida 5 es la tuya.

### Leer los resultados

1. **Control.** Sin hacer nada, un año sin pérdidas son doce meses seguidos sin incidentes: 0,97 elevado a 12. Calculalo. En la hoja, `=(97/100)^12`. Tu quinta corrida tiene que quedar a menos de 5 puntos. Si no, revisá las fórmulas.
2. Copiá la quinta corrida a tu tabla: años sin pérdidas, con más de 30 000 y con más de 60 000.
3. ¿Qué medida no cambia los años sin pérdidas? ¿Por qué?
4. Para cada opción, anotá el valor más bajo y el más alto de las cinco corridas en «más de 30 000». Lo que hay entre los dos es **cuánto se mueve sola**.
5. Compará de a pares: nada con frecuencia, frecuencia con cada pérdida, cada pérdida con las dos. Si la diferencia en la quinta corrida es menor que lo que se mueve sola la más movediza de las dos, no las ordenes. ¿Cuáles no podés ordenar?
6. Hacé lo mismo en «más de 60 000», solo con cada pérdida y las dos.
7. Sumale a cada promedio **sorteado** el costo de la opción y ordená. ¿Da el mismo orden que tu cuenta de la parte 3 en las cinco corridas? ¿Cuál de los dos órdenes usás y por qué?

**Para retomar:** guardá la tabla, las cinco corridas y la hoja con los sorteos fijos, o el programa.

## 5. Qué deja afuera un seguro (12 min)

Abrí [Understanding cyber insurance policies](https://www.ncsc.gov.uk/collection/cyber-insurance-what-you-need-to-know/understanding-cyber-insurance-policies#inclusions-and-exclusions), del NCSC, el centro de ciberseguridad del Reino Unido. Habla de los seguros de ese país: en otro pueden cambiar. Leé «Inclusions and exclusions» y, más abajo, «Common policy exclusions».

1. ¿Qué es una exclusión y qué pasa con una pérdida que cae en una?
2. Anotá dos clases de pérdida que la página dice que pueden quedar excluidas o limitadas.
3. ¿Qué puede hacer un seguro por la reputación y qué no cubre?

**Si la página no abre,** anotalo y usá este resumen. Una exclusión es una situación que queda fuera de la póliza: si la pérdida viene de ahí, el seguro no paga. Hay pólizas que no cubren el dinero que alguien entrega por un engaño. También pueden quedar afuera las fallas de servicios esenciales, como la electricidad, y los ataques ligados a Estados. Con la reputación, puede ayudar a comunicar qué se está haciendo, pero no cubre lo que pierde de valor la empresa.

## 6. Sumar el seguro (22 min)

La cooperativa recibe una quinta opción, **sin ninguna de las dos medidas**:

- la prima es de **4500** por año;
- tiene una franquicia de **20 000**: de cada incidente, la cooperativa paga hasta ese monto;
- el seguro paga lo que pase de ahí, y paga como mucho **80 000 por incidente**. No hay un máximo por año;
- exige que las actualizaciones de seguridad estén instaladas dentro de los 30 días. Si faltaba alguna cuando ocurrió el incidente, no paga nada.

1. Predecí: ¿baja el total del año promedio? ¿Baja la parte de años con más de 60 000?
2. Para cada uno de los diez montos, anotá cuánto paga la cooperativa y cuánto el seguro. Sacá el promedio de cada columna.
3. Calculá la pérdida promedio por año que queda y el total. ¿Cuánto devuelve el seguro en un año promedio, comparado con la prima?
4. Sumá el seguro a tus sorteos fijos:
   - **Hoja:** en AD1 poné la fórmula de abajo, copiala hasta la fila 1000 y copiá la columna de resultados AJ en AK. Probala antes en una hoja aparte con los valores de control de la parte 4: tiene que dar 40 000.

     ```text
     AD1   =SUMAPRODUCTO((A1:L1<3/100)*((M1:X1<=20000)*M1:X1+(M1:X1>20000)*20000))
     ```

     Dice: si el monto no pasa de 20 000, se paga entero; si pasa, 20 000. Sirve porque ningún monto de la ficha supera los 100 000.
   - **Python:** agregá esta línea al final de `opciones` y volvé a correr:

     ```python
         "seguro": (0.03, lambda monto: monto - min(max(monto - 20000, 0), 80000)),
     ```

   - **Salida ya hecha:** está al final de la página.
5. Con el seguro, ¿cuántos incidentes en un mismo año hacen falta para pagar más de 60 000? ¿Puede pasar? Compará con lo que dio el sorteo.
6. Al revisar un incidente, aparece que faltaba una actualización. Si eso pasa siempre, ¿cuánto es el total del año promedio? ¿Y la parte de años con más de 60 000?
7. Si el seguro pagara como mucho 30 000 por incidente, ¿cuánto pondría la cooperativa en uno de 100 000?
8. Nombrá un daño de un incidente que el seguro no repara, aunque pague.

## 7. Dos decisiones (14 min)

Armá una tabla con las cinco opciones: total, años con más de 60 000 y **de qué depende** que funcione.

Antes de decidir, calculá una condición: ¿cuánto tiene que bajar cada pérdida la segunda medida para que un incidente de 100 000 no pase de 60 000? Compará con la mitad que promete la ficha.

Decidí para dos cooperativas con este mismo riesgo:

- la **primera** tiene ahorros: puede pagar un año muy malo y seguir, y quiere gastar lo menos posible a lo largo de muchos años;
- la **segunda** cierra si en un año paga más de 60 000 por incidentes.

Para cada una escribí la opción, la razón con números y qué dato te haría cambiar. Puede ser la misma opción para las dos, si la razón vale para cada una.

## 8. La nota de la productora, sin guía (18 min)

**Caso ficticio.** Una productora de podcasts tiene, como mucho, un incidente por año, con 20 % de probabilidad. Cuesta 5000, 10 000, 15 000 o 90 000 pesos, con la misma probabilidad cada uno. Si en un año paga más de 50 000 por incidentes, cierra. Va a elegir una sola de estas opciones, o ninguna:

- una medida de 1500 por año que baja a la mitad la probabilidad de un incidente;
- un seguro de 3500 por año, con una franquicia de 10 000, que paga como mucho 30 000 por incidente. La productora cumple todo lo que pide la póliza.

Alguien escribió:

> «La medida es más barata, pero deja pasar incidentes. El seguro se hace cargo de los grandes, que son los que nos pueden cerrar. Cuesta 2000 más por año y vale la pena: con él no cerramos».

Decidí qué le conviene. Contestale con tus cuentas qué parte de la nota es cierta y cuál no. Escribí qué dato de la póliza tendría que ser distinto, y desde qué valor, para que la nota tuviera razón en que no cierra.

Antes de abrir la solución, anotá qué parte de tu cuenta te deja más dudas.

## La salida ya hecha

Es la del programa de la parte 4, en macOS con Python 3.14.3. Mirala solo si elegiste el camino C.

```text
corrida opcion        sin perdidas  mas de 30000  mas de 60000  promedio
1       nada                69.6 %         6.0 %         3.1 %      6383
1       frecuencia          82.9 %         2.7 %         1.5 %      3088
1       cada perdida        69.6 %         3.1 %         0.3 %      3192
1       las dos             82.9 %         1.5 %         0.0 %      1544
2       nada                69.4 %         7.1 %         3.3 %      7082
2       frecuencia          83.0 %         3.6 %         1.9 %      3753
2       cada perdida        69.4 %         3.3 %         0.4 %      3541
2       las dos             83.0 %         1.9 %         0.0 %      1876
3       nada                68.9 %         7.6 %         3.3 %      7121
3       frecuencia          82.2 %         3.7 %         1.3 %      3437
3       cada perdida        68.9 %         3.3 %         0.1 %      3560
3       las dos             82.2 %         1.3 %         0.0 %      1718
4       nada                69.3 %         6.4 %         3.5 %      6826
4       frecuencia          83.8 %         3.2 %         2.0 %      3592
4       cada perdida        69.3 %         3.5 %         0.2 %      3413
4       las dos             83.8 %         2.0 %         0.1 %      1796
5       nada                71.3 %         6.2 %         3.2 %      6442
5       frecuencia          84.0 %         3.4 %         2.0 %      3615
5       cada perdida        71.3 %         3.2 %         0.1 %      3221
5       las dos             84.0 %         2.0 %         0.0 %      1808
```

Para la parte 6, después de escribir tu predicción:

```text
corrida opcion        sin perdidas  mas de 30000  mas de 60000  promedio
1       seguro              69.6 %         0.6 %         0.0 %      3323
2       seguro              69.4 %         1.0 %         0.0 %      3602
3       seguro              68.9 %         0.6 %         0.0 %      3641
4       seguro              69.3 %         0.6 %         0.0 %      3386
5       seguro              71.3 %         0.6 %         0.0 %      3342
```
