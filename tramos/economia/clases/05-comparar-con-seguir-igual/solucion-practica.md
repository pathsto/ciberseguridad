# Una resolución de referencia

Tus frases pueden ser otras. Los números de las partes 2 a 7 tienen que coincidir, salvo el último decimal.

## 1. La fuente

1. Porque la gente y la organización van a seguir actuando para lograr lo suyo con lo que tienen. Eso cuesta, da algo y tiene riesgos.
2. Los costos suelen ser más altos, los beneficios más bajos y los tiempos más largos que lo previsto. Las tres hacen ver la propuesta mejor de lo que va a ser.
3. De los errores que tuvo la propia organización al calcular trabajos parecidos. Si no hay datos, de los valores generales de otra guía del mismo gobierno.
4. Qué valor haría que la opción que va ganando sea peor que otra, y qué valor haría que su saldo pase a ser negativo.

## 2. Seguir igual o automatizar

- **Seguir igual:** 300 por 12 son 3600 minutos, 60 horas por mes.
- **Automatizar:** revisar, 20 horas; corregir 18 pedidos por 45 minutos, 13,5; mantener, 10. Son 43,5.
- **Ahorro neto:** 16,5 horas por mes.
- **Recuperar:** 160 dividido 16,5, 9,7 meses.
- **Saldo a 12 meses:** 198 menos 160, 38 horas.

La automatización se lleva 16,5 de 60 horas, poco más de una cuarta parte. Si predijiste mucho más, es lo habitual: revisar, corregir y mantener no se ven cuando se dice «lo automatizamos».

## 3. La construcción se alarga

Los tres trabajos llevaron un 30 % más. 160 pasa a 208. Se recupera en 12,6 meses y el saldo es de 10 horas en contra. Corregida así, no cumple la regla 3.

## 4. Un dato por vez

**Fallas para 12 meses.** Hay que ahorrar 160 dividido 12, 13,33 horas por mes. De las 60 se van 20 en revisar, 10 en mantener y 13,33 de ahorro. Quedan 16,67 horas, 1000 minutos, para corregir. A 45 cada uno son 22,22 pedidos: **7,4 %**. En B6 va `=1000/45/300*100`.

**Fallas para no recuperar nunca.** Con ahorro cero quedan 30 horas para corregir: 1800 minutos, 40 pedidos, **13,3 %**. En B6 va `=1800/45/300*100`. No es que tarde mucho: cada mes se gasta lo mismo que antes, y las 160 horas no vuelven.

22,22 pedidos no existen en un mes, pero sí como promedio de muchos meses.

| Dato | Ficha | Límite a 12 meses | Cuenta |
| --- | --- | --- | --- |
| Horas para construir | 160 | 198 | 16,5 por 12 |
| Mantenimiento por mes | 10 | 13,17 | 60 − 20 − 13,5 − 13,33 |
| Minutos para revisar | 4 | 4,63 | 60 − 13,5 − 10 − 13,33 son 23,17 horas; en minutos, dividido 300 |
| Minutos por pedido, hoy | 12 | 11,37 | 43,5 + 13,33 son 56,83 horas; en minutos, dividido 300 |

Mirá la última fila: si hoy cada pedido llevara unos 40 segundos menos de lo que creen, ya no se recuperaría en el año.

**5.** No. Mientras se ahorre algo cada mes, cualquier cantidad de horas se recupera alguna vez. Las horas de construcción mueven la fecha; las fallas pueden llevar el ahorro a cero.

**6.** Con 208 horas hay que ahorrar 17,33 por mes. Quedan 12,67 para corregir, 760 minutos: 16,89 pedidos, **5,6 %**. La estimación, 6 %, ya se pasa. Cada límite vale con los demás datos quietos. Si cambia uno, los otros límites se mueven.

## 5. Pedir menos aprobaciones

Quedan 225 pedidos, 45 horas, más 3 de mirar las listas: 48 por mes.

| | Seguir igual | Automatizar | Pedir menos aprobaciones |
| --- | --- | --- | --- |
| Horas invertidas | 0 | 160 | 30 |
| Horas por mes | 60 | 43,5 | 48 |
| Ahorro neto por mes | — | 16,5 | 12 |
| Meses para recuperar | — | 9,7 | 2,5 |
| Total en 12 meses | 720 | 682 | 606 |
| Saldo | — | 38 | **114** |

Ahorra menos por mes y deja mejor saldo, porque pide mucho menos al empezar.

**4.** 30 más un 30 % son 39 horas. Se recupera en 3,25 meses y deja 105. Automatizar, corregida, queda 10 en contra. El orden no cambia.

**5.** Ahora la comparación es otra: lo que queda por hacer son 45 horas, no 60. Automatizar 225 pedidos usa 15 de revisión, 10,125 de correcciones y 10 de mantenimiento: 35,125. Ahorra 9,875 por mes y se recupera en 16,2 meses. No llega: quita 41,5 del saldo. Las dos cosas juntas dejan 72,5, menos que las 114 de pedir menos aprobaciones sola.

**6.** De los otros 225 se rechazaron 31 en seis meses, y hay pedidos para ver sueldos y datos de clientes. Esas aprobaciones frenan algo. La cuenta mide el tiempo de aprobar y no el daño de dar un acceso que no correspondía.

Que en seis meses no se haya rechazado ninguno de los 75 tampoco prueba que nadie los mire de más. Ayuda que sean tres cosas que usa todo el personal, que se saquen cuando la persona se va y que alguien revise las listas.

## 6. Qué conviene averiguar

**1.** Pedir menos deja 114. Para igualarlo, automatizar tiene que ahorrar (114 + 160) dividido 12, 22,83 por mes. Quedan 7,17 horas para corregir, 430 minutos: 9,56 pedidos, **3,2 %**. En B6 va `=430/45/300*100` y B13 tiene que dar 114.

**3.**

| Dato | Rango | Límite a 12 meses | Empate | Cruza |
| --- | --- | --- | --- | --- |
| Horas para construir | 160 a 208 | 198 | 84 | El de 12 meses |
| Mantenimiento | 9 a 12 | 13,2 | 3,7 | Ninguno |
| Minutos para revisar | 3,5 a 4,5 | 4,63 | 2,7 | Ninguno |
| Minutos para corregir | 40 a 50 | 55,6 | 23,9 | Ninguno |
| Minutos por pedido, hoy | 11,5 a 12,5 | 11,37 | 13,7 | Ninguno |
| Pedidos que salen mal | 2 a 15 % | 7,4 % | 3,2 % | Los dos |

**4.** El porcentaje de pedidos que salen mal. Es el único que puede cambiar qué opción gana. También puede hacer que automatizar no se recupere nunca. Las horas de construcción cruzan un límite, pero en ningún punto de su rango automatizar le gana a pedir menos.

Los minutos por pedido, hoy, tienen el límite más cercano a la estimación. No es el dato elegido porque está bien medido: su rango no llega.

**5.** Son pocos pedidos y los eligieron porque eran claros. Los difíciles quedaron afuera, así que el porcentaje real puede ser más alto. Una prueba mejor: sortear pedidos viejos entre todos los de los últimos meses, aplicar las mismas reglas en papel sin mirar qué se decidió, y después comparar. No se da ningún acceso. Escribir antes: por debajo de 3,95 %, sacar los 75 pedidos y automatizar los 225 que quedan, si la construcción no se alarga; entre 3,95 y 7,4 %, solo pedir menos, aunque automatizar todavía le gane a seguir igual; por encima de 7,4 %, también solo pedir menos: automatizar no se recupera en el año.

El 3,95 % sale de volver a la cuenta de las dos cosas juntas. Con 6 % no convenía. Para que automatizar los 225 se recupere en 12 meses hay que ahorrar 13,33 por mes: 45 menos 15 de revisión, 10 de mantenimiento y 13,33 deja 6,67 horas para corregir, 400 minutos, 8,89 pedidos de 225. Si tu regla usa 3,2 %, está bien para comparar automatizar sola con pedir menos sola. Entre 2 y 3,95 %, hacer las dos deja más que cualquiera de ellas por separado.

**6.** Con 2 %, automatizar ahorra 25,5 por mes y deja 146: 32 más que pedir menos. Hacer las dos cosas deja 153,5: 39,5 más. Averiguarlo no puede costar más que eso, y conviene que cueste bastante menos, porque 2 % es el mejor caso. Además, si se corrigen las horas de preparación un 30 %, con 2 % automatizar deja 98 y las dos cosas juntas, 96,5: menos que los 105 de pedir menos.

Por eso hay dos cierres válidos: pedir menos aprobaciones ya, sin averiguar nada, o hacer antes una prueba corta con una regla escrita. Lo que no vale es elegir automatizar porque ahorra más por mes, ni averiguar otro dato antes que las fallas.

## 7. Las actualizaciones

**No conviene:** deja 15 horas en contra.

| | Meses 1 a 5 | Meses 6 a 12 | Ponerla a funcionar | Total |
| --- | --- | --- | --- | --- |
| Seguir igual | 5 × 10 = 50 | 7 × 2,5 = 17,5 | 0 | 67,5 |
| Herramienta | 5 × 4 = 20 | 7 × 2,5 = 17,5 | 45 | 82,5 |

Con 10 computadoras, a mano son 2,5 horas. Con la herramienta son 2 de mantenimiento más media hora de fallas: 2,5. Desde el mes 6 no ahorra nada.

**Qué es cierto en la nota.** Hoy son 10 horas por mes y con la herramienta serían 4. **Qué no.** Ese ahorro de 6 dura 5 meses, así que las 45 horas nunca se recuperan. No hacer nada cuesta 67,5 y no 120. En lugar de ganar 27 se pierden 15.

**Qué daría vuelta la decisión.** Estos valen, con los demás quietos. Puede haber otros: sirven si, con tu valor, el saldo da cero.

- que las computadoras nuevas lleguen después de 7,5 meses: 7,5 por 6 son 45;
- que ponerla a funcionar lleve menos de 30 horas: 5 por 6 son 30;
- que hoy cada computadora lleve más de 18,33 minutos por mes.

El que decide acá no es un dato de la herramienta: es la fecha en que el trabajo desaparece solo.

## Comprobarlo con un programa

Es optativo. Este programa de Python hace la cuenta de la hoja con la ficha y con cada límite:

```python
def automatizar(pedidos=300, hoy=12, construir=160, mantener=10,
                revisar=4, fallas=6, corregir=45, meses=12):
    igual = pedidos * hoy / 60
    nuevo = (pedidos * revisar + pedidos * fallas / 100 * corregir) / 60 + mantener
    ahorro = igual - nuevo
    return ahorro, ahorro * meses - construir

casos = {
    "ficha": {},
    "construir 208": {"construir": 208},
    "fallas 12 meses": {"fallas": 1000 / 45 / 300 * 100},
    "fallas nunca": {"fallas": 1800 / 45 / 300 * 100},
    "construir 198": {"construir": 198},
    "mantener 13,17": {"mantener": 26.5 - 160 / 12},
    "revisar 4,63": {"revisar": 4 + 190 / 300},
    "hoy 11,37": {"hoy": 12 - 190 / 300},
    "empate con pedir menos": {"fallas": 430 / 45 / 300 * 100},
}
for nombre, cambio in casos.items():
    ahorro, saldo = automatizar(**cambio)
    print(f"{nombre}: ahorro {ahorro:.2f}, saldo {saldo:.2f}")
```

Guardalo como `cuenta.py` y corré `python3 cuenta.py`. Esta es la salida que dio en macOS, con Python 3.14.3:

```text
ficha: ahorro 16.50, saldo 38.00
construir 208: ahorro 16.50, saldo -10.00
fallas 12 meses: ahorro 13.33, saldo 0.00
fallas nunca: ahorro 0.00, saldo -160.00
construir 198: ahorro 16.50, saldo 0.00
mantener 13,17: ahorro 13.33, saldo 0.00
revisar 4,63: ahorro 13.33, saldo 0.00
hoy 11,37: ahorro 13.33, saldo 0.00
empate con pedir menos: ahorro 22.83, saldo 114.00
```
