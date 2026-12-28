# Un plan dice qué va a pasar (9 min)

Una nube se puede armar desde el panel, haciendo clic. También se puede escribir en archivos: «quiero un depósito, una base y esta regla de red». Eso es **infraestructura como código** (*infrastructure as code*). Los archivos se guardan, se comparan y se revisan como cualquier otro texto.

**OpenTofu** es un programa abierto que lee esos archivos y crea lo que dicen. Maneja tres cosas distintas:

- **Los archivos:** lo que se quiere.
- **El estado** (*state*): su cuaderno. Anota qué creó y con qué valores.
- **Lo que hay:** lo que existe de verdad en la nube.

Cada cosa que maneja es un **recurso**: una base, un depósito, una regla. Cada recurso tiene su dirección, como `nube_base.pedidos`: el tipo, un punto y un nombre.

## El plan

Antes de tocar nada, OpenTofu puede armar un **plan**. Mira lo que hay, lo compara con los archivos y propone qué hacer para que coincidan. **El plan no cambia nada.** Los cambios se hacen después, cuando alguien lo **aplica** (*apply*). Entre una cosa y la otra está tu oportunidad de leer.

Un plan se puede guardar en JSON. Cada cambio lleva una lista, `actions`, con lo que se va a hacer:

| `actions` | Qué pasa |
| --- | --- |
| `["no-op"]` | Nada. Figura, y sigue igual |
| `["create"]` | Se crea |
| `["update"]` | Se cambia en el lugar |
| `["delete"]` | Se borra |
| `["delete", "create"]` | **Reemplazo:** se borra y se crea otro |
| `["create", "delete"]` | **Reemplazo**, en el otro orden: primero se crea el nuevo |
| `["forget"]` | OpenTofu deja de ocuparse. El recurso sigue existiendo |

La documentación nombra una más, `["read"]`, que solo lee un dato. Pueden aparecer otras combinaciones: `["forget", "create"]` deja la vieja donde está, sin que OpenTofu se ocupe, y crea otra vacía.

Al lado van `before`, los valores de antes, y `after`, los de después. En un borrado, `after` queda vacío.

**Un reemplazo borra.** Si es una base, la nueva empieza vacía, aunque se llame igual. Tampoco la salva crear primero la nueva: por un rato hay dos, y nadie pasó los datos de una a otra. Por eso conviene buscar `delete` adentro de la lista, y no un plan que diga «borrar» en el título.

## Un caso resuelto

**Caso ficticio.** Una sombrerería guarda sus pedidos en una base. Alguien ordena los archivos y manda un cambio. Lo resume así: «Solo le puse un nombre más claro». El plan, recortado, trae tres recursos:

```json
[
  { "address": "nube_deposito.moldes",
    "change": { "actions": ["update"],
      "before": { "publico": false, "etiquetas": {} },
      "after":  { "publico": false, "etiquetas": { "area": "taller" } } } },
  { "address": "nube_base.pedidos",
    "change": { "actions": ["delete"],
      "before": { "nombre": "pedidos" }, "after": null } },
  { "address": "nube_base.encargos",
    "change": { "actions": ["create"],
      "before": null, "after": { "nombre": "pedidos" } } }
]
```

1. **`actions` primero, uno por uno.** Se cambia `moldes`, se borra `pedidos` y se crea `encargos`.
2. **`before` contra `after`.** En `moldes` cambia una etiqueta y nada más. Sigue privado.
3. **Los borrados, con más cuidado.** Se borra una base. La que se crea tiene el mismo nombre adentro, y es otra: empieza vacía.
4. **El resumen, al final.** «Un nombre más claro» es lo que la persona quiso. Lo que escribió es un borrado.

¿Por qué pasa? OpenTofu reconoce cada recurso por su dirección. Si en los archivos `nube_base.pedidos` pasa a llamarse `nube_base.encargos`, entiende que uno se fue y otro llegó. Se arregla diciéndoselo: un bloque `moved` anota que es el mismo recurso con otra dirección. Con eso, el plan siguiente no trae el borrado.

Hay otra forma de llegar a lo mismo. A veces el recurso conserva su dirección, y lo que cambia es un valor que el proveedor no deja modificar. Ahí figura **un solo** recurso con las dos acciones, y `replace_paths` dice qué valor obligó. Un `moved` no arregla ese caso: la salida es no cambiar ese valor, o mudar los datos a propósito, con una copia probada.

## Un plan también envejece

El plan compara con lo que había **cuando se hizo**. Si entre la revisión y la aplicación alguien cambió otra cosa, el resultado puede ser distinto. Si el plan estaba guardado y otra persona aplicó un cambio, OpenTofu lo rechaza, porque el estado ya es otro. Lo que se revisa tiene que ser lo que se aplica. Si pasó algo en el medio, se pide otro plan y se vuelve a leer.

Antes del chequeo, tapá la tabla y decí de memoria qué tres listas de `actions` borran.

> **Fuentes:** qué hace un plan y por qué se vuelve a mirar el final, de [Command: plan](https://opentofu.org/docs/cli/commands/plan/); las acciones, `before`, `after` y `replace_paths`, de [JSON Output Format](https://opentofu.org/docs/internals/json-format/); qué pasa al cambiar una dirección y qué hace `moved`, de [Refactoring](https://opentofu.org/docs/language/modules/develop/refactoring/); qué es el estado y qué es olvidar un recurso, de [State](https://opentofu.org/docs/language/state/). Son de The OpenTofu Authors, en inglés, y acá van enlazadas y contadas con palabras propias. La combinación `["forget", "create"]` y el rechazo del plan guardado salen de una prueba propia con OpenTofu 1.13.2. La sombrerería es inventada, y también el proveedor «nube»: sus tipos y sus campos existen solo en esta clase.
