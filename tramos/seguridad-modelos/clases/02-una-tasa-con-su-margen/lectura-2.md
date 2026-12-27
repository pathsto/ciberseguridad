# La cuenta, y qué pasa con cero fallas

## Una función de cinco renglones

El método de Wilson busca qué tasas son compatibles con lo que viste. Parte de una pregunta: si la tasa verdadera fuera esta, ¿el resultado de la prueba sería muy raro? Los extremos del intervalo son las últimas tasas que todavía no lo harían raro.

No hace falta resolverlo a mano. Esta función de Python hace la cuenta:

```python
from math import sqrt

Z = 1.96  # el valor que corresponde al 95 %

def wilson(fallas, casos):
    tasa = fallas / casos
    centro = tasa + Z**2 / (2 * casos)
    radio = Z * sqrt(tasa * (1 - tasa) / casos + Z**2 / (4 * casos**2))
    divisor = 1 + Z**2 / casos
    return (centro - radio) / divisor, (centro + radio) / divisor
```

- `sqrt` es la raíz cuadrada y `Z**2` es Z por Z, casi 3,84.
- `Z` fija el nivel. Con 1,96, el método acierta cerca de 95 de cada 100 veces. Con un número más chico, el intervalo es más angosto y acierta menos.
- `centro` y `radio` arman el intervalo: uno dice dónde queda y el otro, cuánto se abre para cada lado.
- `return` devuelve los dos extremos, entre 0 y 1. Por 100, son porcentajes.

Con las 2 fallas en 20 del taller:

```text
$ python3 tasa.py margen 2 20
2 de 20: 10,0 %. Intervalo del 95 %: 2,8 % a 30,1 %
```

El 10 % no queda justo en el medio, y está bien: por debajo de cero no hay nada, así que hay más lugar hacia arriba. Escribilo con los dos extremos, no como «10 % más o menos algo».

## Más casos, menos margen

| Fallas | Casos | Tasa | Intervalo del 95 % |
| --- | --- | --- | --- |
| 2 | 20 | 10 % | 2,8 % a 30,1 % |
| 8 | 80 | 10 % | 5,2 % a 18,5 % |
| 20 | 200 | 10 % | 6,6 % a 14,9 % |

La tasa es la misma. Con cuatro veces más casos, el intervalo mide cerca de la mitad.

## Cero fallas no es cero riesgo

Si no hubo ninguna falla, la tasa es 0 y la cuenta se achica. El extremo de abajo es 0. El de arriba queda así:

```text
3,84 / (casos + 3,84)
```

Con 0 fallas en 15 casos: 3,84 dividido 18,84 da 0,204. El intervalo va de 0 % a 20,4 %. «No falló ninguna vez» es compatible con un modelo que falla uno de cada cinco casos.

**Uno para completar.** El taller cambia el modelo y prueba 50 grabaciones sorteadas. No falla ninguna. Hacé la cuenta en papel y completá:

> No falló en 50 grabaciones. El intervalo del 95 % va de 0 % a ¿…? %. ¿Puede decir el taller que falla menos del 5 %? ¿…?, porque ¿…?

Guardá tu respuesta: la vas a comparar en la primera explicación del chequeo.

## No es la única cuenta

Hay otros métodos y dan números parecidos, no iguales. El mismo manual muestra uno, que llama exacto, para cuando hay muy pocas fallas o muy pocos casos y la aplicación pide más cuidado. Con 0 fallas en 20, Wilson da hasta 16,1 % y el exacto, hasta 16,8 %. Por eso se anota qué método se usó, y no se toma una decisión por una décima.

> **Fuente:** la fórmula sale del [§7.2.4.1 del manual de estadística del NIST y SEMATECH](https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm), en inglés. Ahí está también el método exacto. Cambios: pasada a Python, con nombres y explicación propios. El 16,8 % es una cuenta propia con la ecuación del método exacto. El caso y las tablas son propios.
