# Una resolución de referencia

Tus frases pueden ser otras. Los números de las partes 3 a 8 tienen que coincidir.

## 1. El contador y el economista

1. El contador anota 25 dólares, lo que sale del bolsillo. El economista agrega los 15 que la persona habría disfrutado en el parque: 40 en total.
2. Porque es a lo que se renuncia. Sin el concierto del parque, ir al A costaría 25.
3. El costo de oportunidad es 50, lo que gana en un día de taxi. El costo económico es 40 más 50, 90. La respuesta de la página agrega que le quedan 10 a favor, porque valora la entrada en 100.
4. Falta lo que se deja de hacer mientras se estudia, por ejemplo cobrar un sueldo. La matrícula se triplicó. Si esa otra parte no cambió, el costo económico subió, pero menos de tres veces.

## 3. Las dos reglas

| Trabajo | Ahorro por hora |
| --- | --- |
| A | 12,9 |
| B | 12,3 |
| C | 11,2 |
| D | 12,5 |
| E | 10 |

- **Por el que más ahorra:** A; B no entra; C. Total: A y C, 120 horas, 1460.
- **Por ahorro por hora:** A; D; después no entra ninguno. Total: A y D, 110 horas, 1400.

## 4. La lista

Las 15 que entran, de mayor a menor ahorro:

| Combinación | Horas | Ahorro por año |
| --- | --- | --- |
| **A y C** | **120** | **1460** |
| A y D | 110 | 1400 |
| C, D y E | 120 | 1360 |
| B y C | 110 | 1300 |
| B y D | 100 | 1240 |
| A y E | 100 | 1200 |
| C y D | 90 | 1060 |
| B y E | 90 | 1040 |
| A | 70 | 900 |
| C y E | 80 | 860 |
| D y E | 70 | 800 |
| B | 60 | 740 |
| C | 50 | 560 |
| D | 40 | 500 |
| E | 30 | 300 |

A y B se pasan: llevan 130. De las de tres trabajos entra solo C, D y E. De cuatro no entra ninguna: la más corta lleva 180.

La mejor es A y C. Acertó la regla del que más ahorra y falló la del ahorro por hora: esa deja 10 horas sin uso y pierde 60 de ahorro por año. Que una acierte acá no la vuelve segura, como muestra la parte 6.

## 5. Qué se deja

1. «Elegimos A y C, que ahorran 1460 horas por año. Dejamos A y D, la mejor alternativa, que ahorraba 1400».
2. B, D y E suman 1540, pero llevan 130 horas: no entran en las 120 de la línea 1. Nadie deja algo que no podía hacer. Además, si ese fuera el costo, la mejor elección parecería una pérdida.
3. A está en las dos. Cambia D por C: 500 contra 560. Separan 60 horas de ahorro por año.

También vale decir «elegimos C y dejamos D», 560 contra 500, si aclarás que A se hace en los dos casos. La diferencia es la misma. No vale mezclar las dos formas y comparar 1460 con 500.

## 6. Con 100 horas

- **Por el que más ahorra:** A; no entran B, C ni D; E. Total: A y E, 1200.
- **Por ahorro por hora:** A; no entran D, B ni C; E. Total: A y E, 1200.
- **La lista:** B y D, 100 horas y 1240.

Fallan las dos. Lo mejor cambia por completo: de A y C se pasa a B y D. A es el trabajo que más ahorra y el que más rinde por hora, y queda afuera. Las dos elecciones usan las 100 horas, así que acá no se pierde por horas vacías. Se pierde porque A obliga a completar con E, el que menos rinde.

La frase nueva: «Elegimos B y D, que ahorran 1240. Dejamos A y E, que ahorraban 1200».

## 7. La herramienta

| Horas libres | Mejor sin ella | Horas que quedan | Mejor con esas horas | Tiene que ahorrar más de | Sale |
| --- | --- | --- | --- | --- | --- |
| 120 | A y C, 1460 | 80 | A, 900 | **560** | C |
| 100 | B y D, 1240 | 60 | B, 740 | **500** | D |

**La prueba, con 120 horas:** si ahorra 570, da 570 más 900, 1470, y supera a 1460. Si ahorra 550, da 1450 y queda por debajo. **Con 100:** 510 más 740 da 1250, y 490 más 740 da 1230.

Con 120 horas es fácil contestar 500, porque D también lleva 40. Pero D no estaba en la elección. Lo que sale es C.

La herramienta tiene dos números porque su costo no está en ella. Está en lo que el equipo haría con esas horas, y eso cambió.

## 8. Dos programas gratis

**El de Ona, no.** Sin él, lo mejor son las copias y las cuentas: 60 horas y 670. Con él quedan 30 horas, y lo mejor es el inventario, 240. Da 380 más 240, 620. Se pierden 50 por año. Tendría que ahorrar más de 430. Es cierto que rinde más por hora, 12,7 contra 11,5 de las cuentas, 11 de las copias y 8 del inventario. Pero saca de lugar a las copias y obliga a completar con lo que menos rinde. El costo de oportunidad de instalarlo es 430: lo que ahorran las copias y las cuentas menos lo que todavía se podría hacer con las 30 horas que quedan. También vale decirlo con las combinaciones enteras: instalarlo da 620 y su mejor alternativa daba 670. Si escribiste el costo de no instalarlo, es 620. Son formas de contar la misma diferencia, 50.

**El de Teo, sí.** Sus 25 horas no tienen otro uso: se revisaron los pendientes y también qué hace en ese rato. El costo de oportunidad es cero, así que 90 por año alcanzan.

**Qué me haría cambiar.** El de Ona: que ahorrara más de 430, o que los trabajos que no hace pudieran esperar al trimestre siguiente. El de Teo: un pendiente que se pudiera hacer desde el mostrador en esas horas y ahorrara más de 90.

Una elección válida puede usar otras palabras. No vale aceptar el de Ona por su ahorro por hora ni rechazar el de Teo porque 90 es poco: poco comparado con qué.

## Comprobarlo con un programa

Es optativo. Este programa de Python arma la lista de los cinco trabajos para cada tope:

```python
from itertools import combinations

trabajos = {"A": (70, 900), "B": (60, 740), "C": (50, 560), "D": (40, 500), "E": (30, 300)}

def mejores(tope):
    lista = []
    for cantidad in range(1, 6):
        for grupo in combinations(trabajos, cantidad):
            horas = sum(trabajos[t][0] for t in grupo)
            ahorro = sum(trabajos[t][1] for t in grupo)
            if horas <= tope:
                lista.append((ahorro, horas, "+".join(grupo)))
    return sorted(lista, reverse=True)

for tope in (120, 100, 80, 60):
    lista = mejores(tope)
    print(tope, "horas:", len(lista), "entran. Primeras:", lista[:2])
```

Guardalo como `lista.py` y corré `python3 lista.py`. `combinations` da los grupos sin repetir ninguno. Esta es la salida que dio en macOS, con Python 3.14.3; cada paréntesis trae ahorro, horas y trabajos:

```text
120 horas: 15 entran. Primeras: [(1460, 120, 'A+C'), (1400, 110, 'A+D')]
100 horas: 11 entran. Primeras: [(1240, 100, 'B+D'), (1200, 100, 'A+E')]
80 horas: 7 entran. Primeras: [(900, 70, 'A'), (860, 80, 'C+E')]
60 horas: 4 entran. Primeras: [(740, 60, 'B'), (560, 50, 'C')]
```
