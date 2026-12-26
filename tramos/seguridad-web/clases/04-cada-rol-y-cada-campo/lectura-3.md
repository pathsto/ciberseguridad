# El permiso llega hasta el campo

## Guardar todo lo que llega

Los tres roles pueden editar una reparación, cada uno por un motivo distinto. Alma corrige el título, Tere anota que terminó y Cora pone el costo. Es la misma ruta, y la matriz de rutas tiene «sí» en las tres columnas. Está bien, y no alcanza.

Así guarda la copia del taller:

```python
def editar(numero):
    la_reparacion(numero)
    guardar("reparaciones", numero, request.form.to_dict())
```

`request.form.to_dict()` es un diccionario con **todos** los campos que llegaron. `guardar` recorre ese diccionario y cambia una columna por cada uno. Es cómodo: si mañana el formulario suma un campo, no hay que tocar nada.

El formulario de Alma muestra dos campos, título y detalle. El pedido puede traer otros. Si trae `costo=1`, se guarda el costo. En su perfil pasa lo mismo: junto con el teléfono puede venir `rol=coordinacion`.

Se llama **asignación masiva** (*mass assignment*): el programa toma nombres de campos del pedido y los usa como nombres de columnas, sin una lista de cuáles aceptar.

## Un valor correcto no es un permiso

`guardar` comprueba los valores: el costo es un número entero, el rol es uno de los tres que existen. `coordinacion` es un rol que existe, así que lo acepta.

La validación contesta si el **valor** sirve. Falta otra pregunta: si **esta persona** puede poner un valor en ese campo.

## Una lista de lo que sí

La decisión se escribe otra vez como datos, por tabla y por rol. Este ejemplo es de otra parte del taller, el pedido de repuestos:

```python
EDITABLES = {
    "repuestos": {
        "tecnico": {"pieza", "cantidad"},
        "coordinacion": {"pieza", "cantidad", "proveedor", "aprobado"},
    },
}

permitidos = EDITABLES["repuestos"].get(rol, set())
```

Una lista de lo permitido se llama **allowlist**. `.get(rol, set())` devuelve un conjunto vacío si ese rol no figura: tampoco ahí el olvido deja pasar.

La alternativa es anotar lo prohibido: «todo menos `aprobado`». Funciona hasta que alguien suma la columna `pagado`. Nadie toca la lista de prohibidos, y la columna nueva nace abierta. Con la lista de permitidos nace cerrada.

## Rechazar o ignorar

Si llega un campo que no está permitido hay dos salidas seguras:

- **Rechazar el pedido entero** con un código 400 o 403. Se nota enseguida, también cuando el que se equivocó es un programa propio.
- **Ignorar ese campo** y guardar los demás. No rompe a quien manda campos de más sin mala intención, pero contesta que todo salió bien cuando una parte no se guardó.

Elegí una y usala en todos lados. En las dos, la prueba mira **la base**: el campo prohibido tiene que quedar como estaba.

## El mismo campo por otra puerta

El técnico asignado se guarda en la columna `tecnico_id`. La ruta para asignar es `/reparaciones/1/asignar`, y con `REGLAS` ya es solo de coordinación.

Pero `editar` también escribe en esa tabla. Si acepta `tecnico_id`, Alma asigna por ahí. La ruta protegida sigue protegida, y el dato cambió igual. Cuando cierres una función, buscá qué otra ruta escribe lo mismo.

## Decidí vos

El taller quiere sumar `nota_interna` a las reparaciones. La escribe quien repara, la lee quien coordina y los clientes no la tienen que ver. Antes del chequeo pensá qué líneas cambiarías, qué pasa si alguien suma la columna y se olvida de avisarte, y qué parte de este pedido **no** resuelve una lista de campos editables.

## Para llevarte

- La pantalla sugiere; la ruta decide. Cada pedido se comprueba en el servidor.
- La decisión va escrita como datos, en un solo lugar, y lo que nadie anotó se niega.
- El permiso sobre la función, sobre el dato y sobre el campo son tres preguntas. Contestar una no contesta las otras.
- La matriz de las pruebas sale de las reglas del taller, no del código. Se prueban los sí y los no.

> **Fuente:** qué es la asignación masiva y por qué conviene una lista de campos permitidos y no una de prohibidos, adaptado de «Definition», «Example» y «Solutions» en [Mass Assignment Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Mass_Assignment_Cheat_Sheet.html), de OWASP. Que el permiso se define también por campo, de V8.1 y V8.2 en [ASVS 5.0](https://github.com/OWASP/ASVS/tree/master/5.0/en), de OWASP. Los dos, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen, traducción y ejemplos propios. El caso y los programas son propios.
