# Solución: cuántos se les escapan a los tres

Tus palabras, tu predicción y tu criterio pueden ser otros. Las cuentas tienen que dar lo mismo.

## 1. Las dos lecturas

- **El 60 %** se calcula sobre las preguntas en las que los dos modelos se equivocaron: «models agree 60% of the time when both models err». No dice que se equivoquen en el 60 % de las preguntas.
- **Los modelos que más aciertan** tienen errores muy parecidos entre sí, también con otra arquitectura y otra empresa: «even with distinct architectures and providers».
- **26 ataques** se les escaparon a las cinco: «26 attacks are missed by all five configurations». La unión «is not a deployable ensemble»: el §5.4 la presenta como un tope de lo que podrían encontrar entre todas, y con decir eso alcanza. El apéndice D.4 agrega la razón: para elegir en cada alerta la respuesta correcta haría falta saber de antemano si era un ataque. Escalar siempre que alguna escale sí se puede, pero suma las escaladas de más de todas.
- **Los dos pueden ser ciertos** porque miden otras tareas de otra forma. Uno mira si dos modelos eligen la misma respuesta equivocada entre varias; el otro, qué ataques se les escaparon a varias configuraciones. Ninguno habla de los revisores de las termas.

## 2. La cuenta

- Dos: 200 × 0,1 × 0,1 = **2**.
- Tres: 200 × 0,1 × 0,1 × 0,1 = **0,2**. Es menos de uno: con fallas independientes, lo más común sería que no se escapara ninguno.

La predicción es tuya. El criterio de esta solución es «hasta 5 problemas que pasan y hasta 30 escaladas de más», porque en diez horas entran 30 de 20 minutos.

## 3. Las tres cuentas

A mano, sobre ocho problemas y cuatro casos sin problema:

| | Deja pasar | De más |
| --- | --- | --- |
| **x** | C-01, C-03, C-06, C-09: 4 | C-05, C-08 |
| **y** | C-01, C-03: 2 | C-08 |
| **x e y** | C-01, C-03: 2 | C-05, C-08 |

Con fallas independientes: 8 × 4/8 × 2/8 = 1. Contamos 2. Con doce casos no se puede decir que fallen juntos: entre 1 y 2 hay un solo caso. Con los tres revisores: se les escapa C-01, contra 8 × 4/8 × 2/8 × 4/8 = 0,5, y las de más son C-02, C-05 y C-08.

Una forma de escribirlas:

```python
def dejan_pasar(casos, revisores):
    ids = []
    for caso in casos:
        if caso["problema"] == "si":
            todos = True
            for revisor in revisores:
                if caso[revisor] == "escalar":
                    todos = False
            if todos:
                ids.append(caso["id"])
    return ids


def de_mas(casos, revisores):
    ids = []
    for caso in casos:
        if caso["problema"] == "no":
            alguno = False
            for revisor in revisores:
                if caso[revisor] == "escalar":
                    alguno = True
            if alguno:
                ids.append(caso["id"])
    return ids


def por_separado(casos, revisores):
    problemas = 0
    for caso in casos:
        if caso["problema"] == "si":
            problemas += 1
    esperados = problemas
    for revisor in revisores:
        esperados = esperados * len(dejan_pasar(casos, [revisor])) / problemas
    return esperados
```

La tuya puede ser distinta: vale si `revisar.py` dice «Todo bien». El error más común en `dejan_pasar` es agregar el id apenas un revisor lo cerró, y eso cuenta los que se le escaparon a **alguno**.

## 4. Los tres revisores

Se les escaparon **14** a los tres, contra 0,2 de la cuenta. De los 20 que dejaba pasar `r1`, los otros dos encontraron 6. Y las escaladas de más pasaron de 12 a 24. Se triplicaron los revisores, se duplicó el trabajo de más y siguen pasando 14 de 20.

## 5. La causa

**Lo que leyeron.** En los 14, el resumen muestra 0, 1 o 2 fallidos, un equipo conocido y el lugar habitual. La hora puede llamar la atención: 5 de los 14 entraron entre las 0 y las 6. Si por eso habrías escalado alguno, es razonable. Pero a esas horas también entraron 48 de los 200 casos sin problema: la hora sola no los separa. Hay 124 casos sin problema que tampoco tienen muchos fallidos, un equipo nuevo ni otro lugar. Con ese resumen, para encontrar los 14 había que escalar también muchos de esos.

**Lo que faltaba.** Los registros originales traen un campo más, `reenvío`, y en los 14 dice que sí.

**La comparación.**

- Otros 112 problemas también tenían reenvío y no se les escaparon a los tres: tenían además un equipo nuevo, otro lugar o muchos fallidos. Lo que distingue a los 14 es que el reenvío era la **única** señal.
- Un reenvío solo no alcanza para saber que hay un problema: también lo tienen 24 casos inofensivos.

**La sospecha:** a los tres se les escapan porque el resumen no trae el reenvío. **La prueba:** darle los registros a un revisor sin cambiarle el modelo.

## 6. Cambiar una cosa por vez

- `r4` cambia el modelo y deja el resumen. `registros` cambia lo que lee y deja el modelo. `regla` cambia las dos cosas.

```text
400 casos: 200 con un problema y 200 sin problema

r1 solo, y r1 con cada segunda mirada, si alcanza con que uno escale
                   dejan pasar   por separado      de más
r1 solo                     20           20,0          12
r1 + r4                     15            2,0          19
r1 + registros               3            2,0          20
r1 + regla                   2            2,0          41
«por separado»: cuántos dejarían pasar a la vez si sus fallas fueran independientes.
```

- **La sospecha se sostiene.** Con `r4`, que cambia solo el modelo, siguen pasando 15. Con `registros`, que cambia solo lo que lee, pasan 3, cerca de los 2 de la cuenta. Solas, las tres miradas nuevas dejan pasar 20 cada una: lo que cambia es cuántos **comparten** con `r1`. El renglón de la regla no separa las dos cosas, porque cambian juntas.
- **Las horas.** `r1` solo: 12 × 20 minutos = 4 horas. Con `r4`, 7 más, 2 h 20 min. Con `registros`, 8 más, 2 h 40 min. Con la regla, 29 más, 9 h 40 min.

**La decisión con nuestro criterio, hasta 5 y hasta 30:**

> Sumo `registros`: pasan 3 y hay 20 escaladas de más.
> No sumo `r4`: pasan 15. No sumo la regla: pasan 2, pero son 41 de más.
> Quedan sin cubrir esos 3, y lo que tampoco esté en los registros.
> Cambio si en otra tanda investigada pasan más de 5, o si las de más no entran en diez horas.

Con otro criterio sale otra cosa, y también está bien. En diez horas no entran más de 30. Con «hasta 2 que pasan y hasta 30 de más» no se suma ninguna: la regla llega a 2, y sus 41 de más son 13 h 40 min. Si antes de contar se hubieran conseguido esas horas, se podría elegir. Con «hasta 15 y hasta 19» sale `r4`, y hay que poder explicar por qué se aceptan 15. Si cumplen dos, como con «hasta 15 y hasta 30», elegí una y decí por qué: `registros` deja pasar 12 menos que `r4` y escala una más. Lo que no vale es cambiar el criterio después de ver la tabla.

También se puede agregar `reenvío` al resumen y volver a contar. Estos datos no dicen cuánto daría.

**Con 2000 inofensivos parecidos,** son diez veces más: unas 200 escaladas de más con `registros`, casi 67 horas. No entran en diez. `r1` solo ya daría unas 120, 40 horas. Hay que conseguir más horas, usar la segunda mirada en una parte de los avisos o mejorar al primero, y volver a contar. Si no sumaste ninguna, la cuenta es la de `r1` solo.

**Qué no prueba esto.** Son datos inventados. No dicen cuánto coinciden los modelos reales ni que cambiar lo que leen siempre ayude más que cambiar el modelo.

## 7. El taller de encuadernación

| | Con fallas independientes | Dejan pasar | De más |
| --- | --- | --- | --- |
| **K con L** | 50 × 10/50 × 10/50 = 2 | 2: E-09 y E-28 | 4 + 6 − 2 = 8 |
| **K con M** | 50 × 10/50 × 5/50 = 1 | 5: los cinco de M | 4 + 1 = 5 |

- **Suman L.** Cumple los dos renglones. M queda afuera por el primero: pasan 5 y se aceptaban 3.
- **M agrega poco** porque las cinco que se le escapan están entre las diez de K. Encuentra 5 de esas 10; L encuentra 8. Sola es mejor, y acá no se elige sola: K se queda.
- **La frase corregida:** «En estos 50 problemas, K y L dejaron pasar juntos lo que daría la cuenta con fallas independientes: no se ve que fallen juntos. No prueba que siempre sea así». Usan el mismo modelo, así que conviene volver a contar.
- **La prueba:** darle a M el registro de las puertas en lugar de la planilla, sin cambiar el modelo, y contar cuántos comparte con K. Si dejaste la planilla y cambiaste solo el modelo, también cambiaste una sola cosa, pero eso pone a prueba el modelo: si siguen fallando juntos, la planilla queda como sospecha y falta probarla. Que los dos lean la planilla es una sospecha, no la causa probada.
- **Si hicieran falta los dos,** K y L dejarían pasar 10 + 10 − 2 = 18 y escalarían 2 de más: N-12 y N-23.
