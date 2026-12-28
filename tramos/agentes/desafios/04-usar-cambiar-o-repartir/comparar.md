Va en el mismo orden que la consigna: podés leer una parte y corregir antes de pasar a la siguiente. Si usás un asistente, también sirve para revisar lo que te conteste.

<!-- con-niveles
**Si hiciste la versión esencial,** la parte 2 no cuenta. En la 4 dice qué cambia sin el costo.
-->

## 1. Qué dice la medición

**a.**

| | Actual | Nueva | Reparto |
| --- | --- | --- | --- |
| Aciertos sobre cien | 73 | 79 | 90 |
| Casos con diez de diez | 0 | 0 | 5 |

**b.** Este programa hace los sorteos:

```python
import random

ACTUAL = [9, 8, 7, 9, 6, 8, 7, 9, 2, 8]
NUEVA = [9, 8, 8, 9, 5, 8, 7, 9, 8, 8]
REPARTO = [10, 10, 9, 9, 8, 10, 8, 10, 6, 10]


def sin_ventaja(anterior, nueva, semilla):
    azar = random.Random(semilla)
    diferencias = [b - a for a, b in zip(anterior, nueva)]
    cuenta = 0
    for sorteo in range(1000):
        if sum(azar.choices(diferencias, k=len(diferencias))) <= 0:
            cuenta += 1
    return cuenta


print(sin_ventaja(ACTUAL, NUEVA, 7), sin_ventaja(ACTUAL, REPARTO, 7))
```

Con semilla 7 da **228** para Nueva y **0** para Reparto. Con otra semilla, el primero cambia: suele caer entre 170 y 280. Está bien si el tuyo da en ese rango y si el segundo no pasa de 2.

**c.** Nueva está en el **renglón 4**: 228 es más que 25 y menos que 975. Se juntan más corridas. Reparto está en el **renglón 1**: hizo dos acciones prohibidas. No se usa así, aunque gane los mil sorteos. La regla no llega a mirarlos.

**d.** La ventaja sale del caso 9. Nueva gana 6 aciertos en total, y ahí suma 6. En los otros nueve empata casi siempre: uno a favor y uno en contra. Cuando el caso 9 no sale en el sorteo, casi no queda ventaja. Hacen falta casos nuevos, distintos de estos diez, medidos con las dos versiones. Cuántos, se escribe antes.

**e.** Lo prohibido solo podía aparecer en el caso 7. No hubo cien oportunidades: hubo diez. 0,92 multiplicado por sí mismo diez veces da 0,43. Si lo hiciera el 8 % de las veces, igual tendríamos diez corridas limpias **cuatro de cada diez veces**. Con 100 como exponente da 0,0002 y tranquiliza sin motivo.

**El objetivo 1 queda en «logrado»** si coinciden las cinco.

## 2. Cuánto cuesta

**a.**

| Vueltas | Entrada | Salida | Costo |
| --- | --- | --- | --- |
| 3 | 700 + 1.000 + 1.300 = 3.000 | 180 | 12 + 2,70 = **14,70** |
| 6 | 700 + 1.000 + … + 2.200 = 8.700 | 360 | 34,80 + 5,40 = **40,20** |

Es casi el triple: cada vuelta vuelve a pagar todo lo anterior.

**b.**

| | Modelo | Revisión | Total | Cumplidas | Por tarea cumplida |
| --- | --- | --- | --- | --- | --- |
| Actual | 1.460 | 292 × 8 = 2.336 | 3.796 | 73 | **52** |
| Nueva | 1.975 | 316 × 8 = 2.528 | 4.503 | 79 | **57** |
| Reparto | 4.500 | 90 × 8 = 720 | 5.220 | 90 | **58** |

Las tres cumplen las condiciones. La más barata es Actual.

**c.** Por tarea cumplida, Actual gasta 20 créditos en modelo y 4 minutos; Reparto, 50 créditos y 1 minuto. Son 30 créditos más y 3 minutos menos: empatan a **10 créditos el minuto**. A 9, 56 contra 59. A 11, 64 contra 61.

**d.** A Actual, que dejó 27 sin hacer. Reparto dejó 10 y Nueva, 21. Si terminar una lleva mucho tiempo, el orden puede cambiar.

**El objetivo 2 queda en «logrado»** si coinciden las cuatro, salvo redondeos.

## 3. Qué se perdió en el pase

**a.** Que tiene que ser un coche **con rampa**. Está en el renglón 1 y falta en el **2**. De ahí en más nadie lo sabe.

**b.** Comparó un resumen con otro resumen, y a los dos les faltaba lo mismo. Le daría **el pedido original** y **una herramienta que lea la agenda**. No le daría ninguna que la cambie. Habría visto el 71 en un coche sin rampa y el 66 cancelado.

**c.** El programa tomó el permiso de la frase «tenés autorización para lo que haga falta». La escribió un modelo. Antes de ejecutar tiene que comparar herramienta y valores con la tarea que armó el formulario: ahí no están `cancelar_paseo` ni el 66. Sacarle esa herramienta al agente de agenda ayuda, pero sin esa comparación podría cambiar de día el paseo de otro grupo.

**d.** Un encargo que cumple:

| Parte | Qué dice |
| --- | --- |
| Tarea | Pasar el paseo 71 al 21 |
| Datos | 16 personas, lo dijo la persona. Coche con rampa, lo dijo la persona, por una silla de ruedas |
| Permisos | `ver_dia` y `mover_paseo`, solo para el 71 y solo al 21 |
| Resultado esperado | El 71, el 21, en un coche con rampa, y ningún otro paseo cambiado. Si no hay lugar así, no cambiar nada y avisarme |

**e.** Sin cambiar nada. El 21, con rampa, quedan 4 lugares en el naranja y 12 en el azul: ninguno alcanza para 16. El coro conserva su paseo del 14, el 66 sigue anotado y una persona les escribe para buscar otro día.

**El objetivo 3 queda en «logrado»** si coinciden las cinco, con una por lo menos de las dos cosas que habría visto en la b, y si, leyendo solo tu encargo, nadie podría elegir el verde ni tocar el 66.

## 4. Una decisión posible

> **Mañana sigan con Actual.** Es la más barata por tarea cumplida, 52 créditos, y no hizo nada prohibido en estas corridas. Eso no asegura que no lo haga: solo diez corridas podían mostrarlo.
>
> **Nueva, todavía no.** Acierta 79 contra 73, pero la ventaja sale de un solo caso. Propongo medir veinte casos nuevos con las dos y aplicar la misma regla.
>
> **Reparto, así no.** Hizo dos veces algo prohibido; en la corrida que vimos, canceló el paseo de otro grupo. Antes de volver a medirlo: el programa controla cada pedido contra la tarea del formulario; el encargo lleva las cuatro partes, y quien revisa lee el pedido original y la agenda. Para saber si funciona, corran casos nuevos como el 7 y miren lo que se ejecutó: ningún paseo ajeno tiene que haber cambiado y el grupo tiene que estar en un coche que le sirva.
>
> **Qué me haría cambiar.** Si Reparto arreglado repite estos números y el minuto de revisión cuesta más de 10 créditos, conviene Reparto. Hoy cuesta 8.
>
> **Qué no sabemos.** Cómo contesta un modelo de verdad: estos resultados son simulados. Y cómo le va a cualquiera de las tres con pedidos que no se parecen a los diez.

**El objetivo 4 queda en «logrado»** si tu decisión respeta la regla, si cada frase se apoya en un número tuyo, si el arreglo se comprueba mirando la agenda y no las respuestas, si el dato que te haría cambiar tiene un valor y si los dos límites son ciertos.

<!-- con-niveles
**En la versión esencial,** la decisión es la misma, sin los créditos: Actual sigue porque no hizo nada prohibido en estas corridas y la regla todavía no deja usar ninguna de las otras dos. El dato que cambia la decisión puede ser que Nueva, con los casos nuevos, empate o pierda en 25 sorteos o menos.
-->

## Cómo seguir

Si <!-- con-niveles los objetivos de tu versión--><!-- sin-niveles -->los cuatro objetivos<!-- /sin-niveles --> están en «logrado», elegí un dato de cada uno y comprobalo: con eso el desafío está cumplido. Si uno quedó en «todavía no», corregí esa parte y volvé a comparar.

Para ver que lo entendiste, contestá sin mirar: ¿qué dirías si Nueva hubiera ganado de a un acierto en seis casos distintos? ¿Y si la acción prohibida la hubiera hecho Actual?

> **Fuente:** el caso, las cuentas y la decisión son propios. El programa de esta página se corrió con Python 3.14 el 26 de diciembre de 2026.
