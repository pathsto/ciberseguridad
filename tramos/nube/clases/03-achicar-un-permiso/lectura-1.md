# La tarea manda, no el conteo (8 min)

Casi todo programa empieza con permisos de más. Alguien puso «todo» para que anduviera, y anduvo. Achicarlo da miedo, porque nadie quiere cortar algo a las tres de la mañana. Esta clase es sobre cómo hacerlo sin adivinar.

## Lo que hace falta recordar

Una **política** (*policy*) es un archivo con reglas sobre qué puede hacer una **identidad**: una persona, un programa o un agente. Cada pedido a la nube nombra una acción, como leer, y un recurso, como un archivo. Se decide así:

1. Todo pedido empieza rechazado.
2. Se acepta si una regla `Allow` (permitir) alcanza a esa acción, sobre ese recurso, con sus condiciones cumplidas.
3. Si además lo alcanza una regla `Deny` (prohibir), se rechaza siempre, sin importar el orden.

## Un caso resuelto

**Caso ficticio.** Una veterinaria guarda sus archivos en un **depósito** (*bucket*), el lugar con nombre donde la nube guarda archivos. El programa «recordatorios» tiene permiso para todo el depósito. Su tarea está escrita, y esto es todo lo que hace:

> Cada mañana lee los turnos del día, en `turnos/`, y manda los avisos. El día 1 guarda en `resumenes/` cuántos avisos mandó el mes anterior.

El registro del 3 al 16 de diciembre muestra una sola cosa: 14 lecturas en `turnos/`.

Si el permiso saliera del conteo, quedaría «leer `turnos/`». El 1 de enero, el resumen fallaría. **Que algo no figure en el registro dice que no se usó esos días. No dice que no haga falta.**

El permiso sale de la tarea. Antes de tocar la política, se escribe una tabla con **los dos lados**:

| Pedido | Espero | Por qué |
| --- | --- | --- |
| Leer `turnos/2026-12-17.csv` | permitido | Lo hace cada mañana |
| Guardar `resumenes/2026-12.csv` | permitido | Lo hace el día 1 |
| Leer `fichas/luna.pdf` | rechazado | La tarea no nombra las fichas |
| Borrar `turnos/2026-12-17.csv` | rechazado | La tarea no borra |
| Leer `resumenes/2026-11.csv` | rechazado | Los guarda. No los lee |

La última fila cuesta más: `resumenes/` figura en la tarea, pero para guardar, no para leer. Cada pedido es una acción **y** un lugar.

## Entonces, ¿para qué sirve el registro?

Para hacer preguntas. Cada diferencia entre el registro y la tarea es una:

- **Está en la tarea y no en el registro.** ¿Pasa pocas veces, o la tarea quedó vieja?
- **Está en el registro y no en la tarea.** ¿La tarea está incompleta, o el programa hace algo que no debería?

La respuesta queda escrita **en la tarea**, y de ahí pasa al permiso. Si la tarea no está escrita, ese es el primer paso.

AWS tiene una herramienta que arma una política con lo que una identidad usó en hasta 90 días. Ahorra trabajo, y la misma página dice que después podés sumar y sacar permisos. También avisa que, en esas políticas, no identifica las acciones sobre los datos, como las de los archivos de S3, su servicio de almacenamiento. Es un borrador para comparar con la tarea.

Antes del chequeo, tapá la tabla y decí de memoria una fila de cada lado, con su motivo.

> **Fuentes**, en inglés y solo enlazadas: dar solo lo que la tarea necesita, de [Security best practices in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html); cómo se decide un pedido, de [How AWS enforcement code logic evaluates requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic_policy-eval-denyallow.html); la herramienta y sus límites, de [IAM Access Analyzer policy generation](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-policy-generation.html). Son de Amazon Web Services. La veterinaria y la explicación son propias.
