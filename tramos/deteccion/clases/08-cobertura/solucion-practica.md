# Solución: de seis reglas a cincuenta y cinco filas

## 1. Lo que dice el informe

La página pide mirar **cuánto del comportamiento** se puede detectar (*Implementation Coverage*) y **qué tan buena** es la detección (*Detection Quality*). Dice que el objetivo no es simplemente sumar la mayor cantidad posible de técnicas con una regla asociada. Contar equipos, datos y pruebas lo agrega esta clase.

`alcance` tiene **55 filas**. Hay seis reglas, pero R4 y R5 buscan la misma hipótesis, H06. Con al menos una regla hay **cinco de diez**: H01, H02, H04, H06 y H08. El 60 % divide reglas por hipótesis, que son cosas distintas. Con doce reglas para H06 daría más de 100 %.

## 2. Quince filas a mano

En `ingresos`, `movil-2` tiene 24 filas y 23 horas: falta la señal de las 13 y la de las 6 está repetida. `movil-3` no aparece, y eso se nota solo si comparás con la lista de equipos.

| Hipótesis | Equipo | Estado | Qué lo decide |
| --- | --- | --- | --- |
| H01 | `catalogo` | probada | P03 |
| H01 | `archivos` | probada | P04 |
| H01 | `respaldo` | probada | P05 |
| H01 | `puesto-1` | probada | P06 |
| H01 | `puesto-2` | con regla sin probar | P02 es de la versión 1 y hoy corre la 2 |
| H01 | `puesto-3` | con regla sin probar | P08 es un caso permitido: no avisó, y estaba bien |
| H01 | `movil-1` | con regla sin probar | No hay ninguna prueba |
| H01 | `movil-2` | sin dato | 23 horas; P07 salió bien y no alcanza |
| H01 | `movil-3` | sin dato | No manda ingresos |
| H06 | `catalogo` | probada | P17 y P18 |
| H06 | `respaldo` | sin dato | No manda el registro de su base |
| H08 | `catalogo` | probada | P19 |
| H08 | `puesto-1` | probada | P20 |
| H08 | `puesto-2` | con regla sin probar | P21: tenía que avisar y no avisó |
| H08 | `puesto-3` | sin dato | No manda desde el día anterior, aunque P22 salió bien |

En `movil-1`, las últimas seis señales llegaron el 10 a la madrugada. Cuentan igual: los datos están. Lo que pase ahí se vería, pero tarde.

**H01: cuatro de nueve equipos y una de tres formas.** R1 avisa con «intentos» y no con las otras dos, por motivos distintos. «A-la-primera» deja un ingreso correcto en el registro: el dato está y R1 no lo busca. «Sesion-abierta» no deja ningún ingreso: no hay regla sobre esa fuente que lo arregle.

## 3. La consulta

Esta es una. Hay otras que dan lo mismo.

```sql
WITH con_dato AS (
    SELECT e.fuente, e.equipo
    FROM eventos AS e, periodo AS p
    WHERE e.accion = 'señal' AND e.hora >= p.desde AND e.hora < p.hasta
    GROUP BY e.fuente, e.equipo
    HAVING COUNT(DISTINCT substr(e.hora, 1, 13)) = 24
)
SELECT a.hipotesis, a.equipo,
    CASE
        WHEN NOT EXISTS (SELECT 1 FROM con_dato AS d WHERE d.fuente = h.fuente AND d.equipo = a.equipo)
            THEN 'sin dato'
        WHEN NOT EXISTS (SELECT 1 FROM reglas AS r WHERE r.hipotesis = a.hipotesis)
            THEN 'con dato y sin regla'
        WHEN NOT EXISTS (SELECT 1
                         FROM reglas AS r
                         JOIN pruebas AS t ON t.regla = r.regla AND t.version = r.version
                         WHERE r.hipotesis = a.hipotesis AND t.equipo = a.equipo
                           AND t.esperado = 'avisa' AND t.salio = 'avisa')
            THEN 'con regla sin probar'
        ELSE 'probada'
    END AS estado
FROM alcance AS a
JOIN hipotesis AS h ON h.hipotesis = a.hipotesis
ORDER BY a.hipotesis, a.rowid;
```

Errores probables, y qué filas los muestran:

| Si… | Sale mal… |
| --- | --- |
| Contás filas en lugar de horas distintas | `movil-2`, que parece completo |
| Usás `BETWEEN` con `desde` y `hasta` | Los equipos completos dan 25 horas, y `movil-2` llega a 24 con la medianoche del 10 |
| No comparás la versión | H01 en `puesto-2` |
| Pedís `esperado = salio` | H01 en `puesto-3`, que acertó al callarse |
| Mirás solo `salio = 'avisa'` | H02 en `puesto-3`: P16 avisó en un caso permitido |
| Preguntás por la prueba antes que por el dato | H01 en `movil-2` y H08 en `puesto-3` |
| Unís con `reglas` y `pruebas` sin agrupar | H06 en `catalogo` y `respaldo`, y H02 en `catalogo`, repetidas |

## 4. Sacar un equipo

Sin `archivos` cambian cinco filas, una por cada hipótesis que lo tiene en su alcance:

```text
En una copia, borré las 108 filas de archivos en eventos. Las reglas y las pruebas siguen igual.
hipotesis | equipo   | antes                | ahora
--------- | -------- | -------------------- | --------
H01       | archivos | probada              | sin dato
H02       | archivos | probada              | sin dato
H04       | archivos | con regla sin probar | sin dato
H05       | archivos | con dato y sin regla | sin dato
H10       | archivos | con dato y sin regla | sin dato
(5 filas)
sin dato: 16 -> 21
con dato y sin regla: 15 -> 13
con regla sin probar: 12 -> 11
probada: 12 -> 10
```

El informe del 60 % seguiría igual: seis reglas y diez hipótesis.

Con `movil-3` no cambia nada, y ahí está bien que así sea: ya no mandaba registros y sus filas ya decían `sin dato`. La tabla falla cuando un equipo **que mandaba** se calla y ella no se entera.

El resumen, en la primera tabla:

```text
hipotesis | equipos | probada | sin probar | sin regla | sin dato
--------- | ------- | ------- | ---------- | --------- | --------
H01       | 9       | 4       | 3          | 0         | 2
H02       | 9       | 5       | 2          | 0         | 2
H03       | 4       | 0       | 0          | 2         | 2
H04       | 9       | 0       | 6          | 0         | 3
H05       | 9       | 0       | 0          | 6         | 3
H06       | 2       | 1       | 0          | 0         | 1
H07       | 2       | 0       | 0          | 1         | 1
H08       | 4       | 2       | 1          | 0         | 1
H09       | 4       | 0       | 0          | 3         | 1
H10       | 3       | 0       | 0          | 3         | 0
total     | 55      | 12      | 12         | 15        | 16
(11 filas)
```

H02 parece la mejor de todas, con cinco equipos. La segunda tabla muestra que «sudo» se vio en cinco y «grupo», solo en `catalogo`.

Un reemplazo posible: «En 12 de 55 combinaciones de hipótesis y equipo hay datos completos y una regla que ya avisó en una prueba. Aun ahí se ve una parte: de tres formas anotadas de usar una cuenta ajena, R1 ve una. La tabla no dice cuánto avisan de más las reglas ni qué formas no se nos ocurrieron».

## 5. Diez horas

Una elección razonada es **T3 y T4**, que suman diez:

- **El daño** es para los lectores: su dirección y lo que leen. No se deshace.
- **De otra manera no se nota.** Una lista copiada no falta de ningún lado.
- **Van juntos.** La lista está en `catalogo` y también en `respaldo`. Cuidar una sola deja la otra puerta.

Su costo queda a la vista al simular:

```text
T3 (5 h): escribir una regla para H07 y probarla en catalogo
T4 (5 h): que respaldo mande lo que se lee y se cambia en su base
Son 10 horas de 10. Así quedaría si todo sale bien:
hipotesis | equipo   | antes                | ahora
--------- | -------- | -------------------- | --------------------
H06       | respaldo | sin dato             | con regla sin probar
H07       | catalogo | con dato y sin regla | probada
H07       | respaldo | sin dato             | con regla sin probar
(3 filas)
sin dato: 16 -> 14
con dato y sin regla: 15 -> 14
con regla sin probar: 12 -> 14
probada: 12 -> 13
H07 «de-una-vez»: se veía en 0 de 2 equipos y ahora en 1.
```

Diez horas para **una** fila más en `probada`. T1 y T6 llevan siete y suman seis. Si el criterio fuera pintar la tabla, ganarían.

Otras elecciones se defienden igual de bien:

- **T3 y T6**, si suponés que sin copias la biblioteca no puede volver a funcionar y que nadie las revisa.
- **T5 y T1**, si el agente lee textos de afuera todos los días y puede cambiar muchas fichas.
- **T7 y T2**, si ya hubo contraseñas filtradas.

Lo que no se defiende es «porque suma más filas», o elegir sin decir qué se supone.

**T7 solo** no mueve ningún estado: esos cuatro equipos ya estaban en `probada`. Cambia la segunda tabla: «a-la-primera» pasa de 0 a 4 equipos. Quien mire solo los estados va a creer que fueron seis horas perdidas.

Un hueco bien aceptado, para T2: «Lo que pase con las cuentas en `movil-3` no se va a ver ni se va a poder investigar. Se deja porque ese bibliobús está en el taller hasta febrero, según supongo. Se revisa el 2027-02-01, o antes si vuelve a salir».

## 6. La fábrica de barriletes

**A.** Tres probadas, dos sin probar, una sin regla y dos sin dato.

| Hipótesis | Equipo | Estado | Qué lo decide |
| --- | --- | --- | --- |
| K1 | `corte` | probada | Prueba 1 |
| K1 | `costura` | con regla sin probar | La prueba 2 es de un caso permitido |
| K1 | `planos` | con regla sin probar | La 3 es de otra versión y la 4 falló |
| K1 | `caja` | probada | Prueba 5 |
| K1 | `portatil` | sin dato | 10 horas de 24 |
| K2 | `caja` | probada | Prueba 7. V3 no tiene pruebas, y para el estado alcanza con una regla |
| K3 | `planos` | con dato y sin regla | |
| K3 | `caja` | sin dato | 0 horas |

**B.**

1. **Equivocada.** Las tres reglas se reparten entre K1 y K2. K3 no tiene ninguna.
2. **Equivocada.** En la prueba 4, con la versión de hoy, copiar de a poco no dio aviso.
3. **Equivocada.** Mostró que se calla ante un caso permitido.
4. **Se sostiene.** Prueba 5.
5. **Falta evidencia.** Es posible, y nadie anotó cuándo se apaga. Si estuvo prendido, son 14 horas en las que pudo pasar algo sin que se viera.
6. **Falta evidencia.** De `caja` no llegó ningún registro de ingresos. Que no haya eventos ahí no dice que no haya pasado nada.

La 5 y la 6 no están «equivocadas»: los datos no las contradicen. Pueden ser ciertas, y con esto no se sabe.

**C.** Una respuesta posible: probar V1 en `planos` y averiguar lo de `portatil`, que suman cuatro. En `planos` están los diseños, la regla ya falló con una forma y la otra no se probó con la versión de hoy. `portatil` es el que sale de la fábrica. También se defiende la regla para K3, si explicás qué daño puede hacer «facturas» de noche. Volver a probar en `costura` es barato, y ser barato no alcanza como motivo.

Un hueco aceptado: «En `costura` no sabemos si V1 avisa. Se deja para después porque las horas van a los equipos que tienen los diseños y salen de la fábrica. Se revisa el 1 de marzo».
