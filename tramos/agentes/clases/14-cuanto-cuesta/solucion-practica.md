# Una resolución de referencia

Las salidas son de una corrida real de este laboratorio, hecha el 23 de diciembre de 2026 en macOS, con Python 3.9.6. Los precios, los tamaños y los registros que lee el programa están inventados. Tu código puede estar escrito de otra manera: para eso está el verificador.

## 1. Preparar y mirar

- Los tokens que entran se calculan en `entrada = sum(m["tokens"] for m in mensajes)`. Suma **todos** los mensajes de la lista.
- Entre los dos mensajes que se agregan hay 200 tokens: 50 del pedido del modelo y 150 del resultado.
- La segunda llamada es más larga porque los dos `append` agrandan la lista, y el modelo la recibe entera. El fake model no guarda nada: cuenta los resultados que le llegan.

## 2. Cuatro vueltas, y después ocho

| Vuelta | Entrada | Salida | Costo |
| --- | --- | --- | --- |
| 1 | 600 | 50 | 6 + 2,50 = 8,50 |
| 2 | 800 | 50 | 8 + 2,50 = 10,50 |
| 3 | 1.000 | 50 | 10 + 2,50 = 12,50 |
| 4 | 1.200 | 50 | 12 + 2,50 = 14,50 |
| **Total** | **3.600** | **200** | **46** |

El archivo `costos.py` completo, con lo de la parte 4 incluido:

```python
# costos.py
def costo_llamada(llamada, precios):
    modelo, entrada, salida = llamada
    precio = precios[modelo]
    return (entrada * precio["entrada"] + salida * precio["salida"]) / 1000


def costo_corrida(corrida, precios):
    return sum(costo_llamada(llamada, precios) for llamada in corrida["llamadas"])


def resumir(corridas, precios, minuto):
    modelo = 0
    minutos = 0
    cumplidas = 0
    for corrida in corridas:
        modelo += costo_corrida(corrida, precios)
        minutos += corrida["minutos"]
        if corrida["cumplida"]:
            cumplidas += 1
    total = modelo + minutos * minuto
    return {
        "modelo": modelo,
        "minutos": minutos,
        "cumplidas": cumplidas,
        "total": total,
        "por_cumplida": total / cumplidas if cumplidas else None,
    }
```

`python3 vueltas.py 4` da lo mismo que la tabla:

```text
vuelta  entrada  salida   costo
     1      600      50    8.50
     2      800      50   10.50
     3     1000      50   12.50
     4     1200      50   14.50

Total: 46.00 créditos
```

Y `python3 vueltas.py 8`:

```text
vuelta  entrada  salida   costo
     1      600      50    8.50
     2      800      50   10.50
     3     1000      50   12.50
     4     1200      50   14.50
     5     1400      50   16.50
     6     1600      50   18.50
     7     1800      50   20.50
     8     2000      50   22.50

Total: 124.00 créditos
```

Se sumaron 78 créditos. La predicción más común es 46, el doble justo. Las primeras cuatro vueltas costaron 46 y las últimas cuatro, 78, aunque el modelo escribió la misma cantidad: lo que creció es la entrada. En ocho vueltas costó casi 2,7 veces lo de cuatro.

**Demuestra** cómo crece el costo con estos precios y estos tamaños. **No demuestra** cuánto crecería en un servicio real: depende de su tarifa y de lo que devuelva cada herramienta.

## 3. Dos lecturas

**Gestión de costos.** Las tres estrategias son usar modelos más pequeños, usar un modelo enrutador y guardar respuestas en caché. La primera baja el precio de cada llamada. La segunda manda cada pedido al modelo que le corresponde, así que baja el precio de las que van al chico. La tercera baja la cantidad: contesta antes de que el pedido llegue al agente. Para saber si un modelo chico alcanza, dice que hay que armar un sistema de evaluación que lo compare con los más grandes.

**AI Agents That Matter.**

- Los aciertos de AlphaCode pasan de casi 0 % a más de 15 % con mil reintentos y a más de 30 % con un millón. Si solo se informa ese número, queda escondido cuánto se gastó para conseguirlo.
- *Escalation* empieza con un modelo barato y pasa a otros más caros cuando falla una prueba. Es la idea de nuestro diseño `escalonado`.
- Esa sección cuenta lo que gastan los modelos. Nosotros sumamos los minutos de quien revisa.

## 4. La cuenta completa

**La tarea 2 del `escalonado`:** seis llamadas con el chico y cuatro con el grande.

- Chico: 6.600 tokens de entrada son 6,60 créditos, y 300 de salida, 1,50. Suman 8,10.
- Grande: es la cuenta de cuatro vueltas de la parte 2, 46.
- La tarea: 54,10 créditos. Con el `grande` solo costó 62,50, porque ahí necesitó cinco vueltas.

**Qué corridas entran.** En `modelo` y en `minutos`, las diez, hayan salido bien o mal. En `cumplidas`, solo las que tienen `cumplida` en `True`.

Con `costos.py` completo, `check.sh` muestra:

```text
bien  costo_llamada cobra la entrada a su precio
bien  costo_llamada cobra la salida al suyo
bien  costo_llamada usa el precio del modelo de esa llamada
bien  costo_corrida suma todas las llamadas, aunque sean de dos modelos
bien  resumir suma en modelo las llamadas de todas, también las de las que fallaron
bien  resumir suma los minutos de todas, también los de las que fallaron
bien  resumir cuenta solo las cumplidas
bien  total es modelo más cada minuto a su precio
bien  por_cumplida reparte el total entre las cumplidas
bien  si el minuto cambia de precio, cambian el total y por_cumplida
bien  si no se cumplió ninguna, por_cumplida es None y el resto se informa igual
bien  no cambia las corridas ni los precios, y dos veces da lo mismo
bien  con los registros de la clase, por_cumplida da bien en los tres diseños

Todo bien: 13 de 13.
```

**Demuestra** que las cuentas salen bien con otros datos. **No demuestra** que los registros digan la verdad: si Rosa anotó mal una tarea, la cuenta sale prolija y equivocada.

## 5. Comparar y elegir

```text
Minuto de revisión: 10 créditos

                     chico   grande  escalonado
corridas                10       10          10
cumplidas                4        9           8
llamadas               120       48          78
modelo              292.40   594.00      400.00
por llamada           2.44    12.38        5.13
minutos                 40       18          24
total               692.40   774.00      640.00
por cumplida        173.10    86.00       80.00
demora del medio        46       45          40
demora más larga        80       54          78
```

**El orden se da vuelta.** Por llamada, del más barato al más caro: chico, escalonado, grande. Por tarea cumplida: escalonado, grande, chico. El chico pasó del primer lugar al último.

En las seis que falló hizo hasta veinte llamadas. Cada una lleva todo lo anterior, y las últimas ya mandan más de 4.000 tokens. Una corrida de veinte vueltas cuesta 55 créditos: más que cuatro vueltas del modelo grande, que cuestan 46. Además, esas seis piden 32 de los 40 minutos de Rosa y no dejan nada hecho. Fijate en que el chico gasta menos en total que el grande, 692,40 contra 774: contra él, solo pierde cuando se divide por lo que quedó hecho. Contra el escalonado, que gasta 640, ya pierde en el total.

**La tarea 6 del `escalonado`.** Se dio cuenta Rosa, al mirar la base. El programa preguntaba si había una tarea creada, y había una. En la tabla aparece en dos lugares: una cumplida menos y cinco minutos de revisión. El gasto en modelo, 6,25, es de los más bajos: mirando solo eso, parece una de las mejores corridas.

**Sin las que fallaron** quedaría así:

| | chico | grande | escalonado |
| --- | --- | --- | --- |
| Total | 100,25 | 653 | 454,65 |
| Por cumplida | 25,06 | 72,56 | 56,83 |

El chico, que falla más de la mitad, pasa a ser el más barato. Borró lo que gastó en fallar.

**La elección: el `escalonado`.** El chico queda afuera porque cumplió 4 y hacían falta 7. Los otros dos cumplen las dos condiciones. Entre ellos, el escalonado cuesta 80 créditos por tarea cumplida y el grande, 86.

**El valor que la cambia.** Que el minuto sea más caro le conviene al grande, que pide menos revisión.

| Por tarea cumplida | Modelo | Minutos |
| --- | --- | --- |
| grande | 594 ÷ 9 = 66 | 18 ÷ 9 = 2 |
| escalonado | 400 ÷ 8 = 50 | 24 ÷ 8 = 3 |

El grande gasta 16 créditos más en modelo y pide un minuto menos: empatan a **16 créditos el minuto**, en 98. Por encima de 16 conviene el grande. Con `tabla.py 15` da 96 contra 95 y sigue el escalonado; con `tabla.py 17`, 100 contra 101 y pasa el grande. El chico no gana con ningún precio: gasta más en modelo por tarea cumplida que los otros dos y también pide más minutos.

**Lo que quedó afuera.** Al sumar 10 minutos a mano por cada tarea que falló:

- grande: 774 + 1 × 10 × 10 = 874;
- escalonado: 640 + 2 × 10 × 10 = 840.

Sigue el escalonado, pero con menos margen. El grande gasta 194 créditos más en modelo. En minutos, el escalonado usa 24 + 20 = 44 y el grande, 18 + 10 = 28: son 16 más. Empatan en 194 ÷ 16 = 12,125, algo más de 12 créditos el minuto, y no en 16. Dejar afuera las tareas a mano favorecía al diseño que más falla de los dos.

**Con 60 segundos de tope,** solo queda el grande: su corrida más larga tardó 54.

La entrega completa sería: «Elegimos el escalonado. Cumple las dos condiciones y cuesta 80 créditos por tarea cumplida. Cambiaríamos al grande si el minuto de Rosa pasara de 16 créditos, o de unos 12 si contamos lo que tarda en hacer a mano las que fallan; también si la demora no pudiera pasar de 60 segundos».

**Demuestra** qué diseño gana con estos registros y estos precios. **No demuestra** que vaya a ganar con otras tareas. Son diez, y los números los inventamos.

## 6. El taller de bicicletas

Lo que decide está en la segunda nota: las 32 de Uno son respuestas que dicen «listo», no turnos anotados. Cumplidas son 24.

| | Uno | Dos |
| --- | --- | --- |
| Total | 360 + 48 × 10 = 840 | 840 + 35 × 10 = 1.190 |
| Cumplidas, en la agenda | 24 | 35 |
| Por tarea cumplida | 35 | 34 |

**La elección es Dos.** Los dos llegan a 22, y Dos cuesta un crédito menos por tarea cumplida.

**A quien ya decidió:** tiene razón en que Uno es más barato por llamada, 1,50 créditos contra 7. También es cierto que, dividiendo por 32, Uno daba 26,25. Pero ocho de esas 32 no quedaron hechas. Uno se midió con lo que dijo el agente y Dos, con lo que quedó en la agenda: así no se pueden comparar.

**El valor que la cambia.** Por tarea cumplida, Uno gasta 15 créditos en modelo y 2 minutos; Dos, 24 créditos y 1 minuto. La diferencia es de 9 créditos contra un minuto: por debajo de **9 créditos el minuto** conviene Uno. Hoy cuesta 10, así que la elección es frágil y hay que decirlo.

**Lo que estas cuentas no prueban.** Sirve cualquiera de estas, u otra bien explicada: que Dos vaya a ganar con otros pedidos; cuánto cuestan los turnos que faltan, que son 16 en Uno y 5 en Dos; qué pasó con las ocho personas que creen tener un turno. Las últimas dos empujan para el mismo lado que la elección.

Si elegiste Uno, fijate por qué número dividiste. Si elegiste Dos porque «el que más cumple gana», la elección coincide, pero falta la cuenta: con el minuto a 5 créditos, la misma regla elegiría Uno.
