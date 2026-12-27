# El cuaderno y la nube (8 min)

Los archivos dicen lo que se quiere, el estado anota lo que se hizo y la nube tiene lo que hay. Mientras todo cambio pase por un plan, los tres coinciden. Hasta que una noche alguien entra al panel y cambia algo a mano.

A esa diferencia se la llama **desvío** (*drift*). No quiere decir que esté mal: puede ser un ataque, un descuido o el arreglo de una urgencia.

## Un caso resuelto

**Caso ficticio.** Una fundición de campanas tiene una regla para entrar a administrar su servidor. Hoy es lunes:

| | Origen permitido en `nube_regla_entrada.taller`, puerto 22 |
| --- | --- |
| Los archivos | `198.51.100.7/32` |
| El estado | `198.51.100.7/32` |
| Lo que hay | `0.0.0.0/0` |

1. **¿Qué cambió?** El origen. Los archivos y el estado coinciden, así que no entró por un plan.
2. **¿Quién y para qué?** El registro del proveedor dice que lo cambió Ema el sábado a la noche, desde el panel. Ema cuenta que tenía que entrar desde su casa. No hay ningún pedido escrito.
3. **¿Qué se decidió?** D2: el 22 no se abre a todo internet. Lo que hay rompe una decisión.
4. **Entonces se deshace**, y hoy. Los archivos ya dicen lo correcto. El plan siguiente propone volver a `198.51.100.7/32`, y alcanza con aplicarlo.
5. **Queda una pregunta aparte:** ¿entró alguien entre el sábado y hoy? Cerrar la regla no lo contesta. Se mira en los registros.

## Deshacer o escribir

| | Se deshace | Se escribe |
| --- | --- | --- |
| Cuándo | El cambio rompe una decisión, o nadie lo sostiene | El cambio está bien, y falta en los archivos |
| Qué se toca | Nada en los archivos: se aplica lo que ya dicen | Los archivos. Después se pide un plan, que no tiene que proponer nada sobre ese valor |

**No hacer nada también es elegir.** OpenTofu lleva lo que hay hacia los archivos. Si un cambio bueno quedó solo en el panel, el próximo plan propone **deshacerlo**. Va a ser un `update` más, en el medio de otro cambio, y si nadie lo lee se pierde.

Hay un atajo que confunde. OpenTofu tiene un modo que solo pone al día el estado con lo que hay, `-refresh-only`. Sirve para que el cuaderno diga la verdad. **No toca los archivos**: si siguen diciendo lo de antes, el próximo plan común va a proponer volver atrás.

## Lo que guarda el cuaderno

Para poder comparar, el estado guarda **todos los valores** de cada recurso. Eso puede incluir la contraseña inicial de una base. Guardado en tu computadora, es un archivo de texto: quien lo abre la lee.

Marcar un valor como sensible hace que la salida común del plan lo tape. **No lo saca del estado**, y el plan en JSON lo trae completo. La marca les avisa a otros programas que no lo muestren.

De ahí salen tres cuidados:

- **El estado se trata como un secreto.** Se guarda en un lugar cifrado, y su lista de lectores es corta. Preguntá quién lee **el archivo**, y no solo quién entra a la base. Una copia de seguridad del estado también cuenta.
- **El plan en JSON también.** Sirve para revisar, y no se manda por correo ni se pega en un chat.
- **Una contraseña que estuvo a la vista se cambia.** Limitar quién lee de ahora en más no borra lo que alguien ya leyó.

## Uno para completar

**Caso ficticio.** En la misma fundición, la base de pedidos guardaba 3 días de copias. En los archivos y en el estado dice 3. Lo que hay es 14: el jueves, Ema lo subió desde el panel, con un pedido escrito y aceptado. Completá en tu hoja:

- Se…, porque…
- Lo que se toca es…
- Si nadie hace nada, el próximo plan…

Para comparar: se escribe, porque hay un pedido aceptado y no rompe ninguna decisión. Se tocan los archivos, que pasan a decir 14. Y si nadie hace nada, el próximo plan propone bajarlo a 3.

## Para llevarte

- Un plan se lee antes que su resumen, y `delete` se busca adentro de la lista: un reemplazo también borra.
- Una regla contesta tres cosas: pasa, frena o no se puede saber todavía. Y se prueba con dos planes parecidos.
- Un cambio a mano se deshace o se escribe. Si no elegís, elige el próximo plan.
- El estado y el plan en JSON pueden traer contraseñas: importa quién lee esos archivos.

> **Fuentes:** que un plan propone llevar lo que hay a lo que dicen los archivos, el modo `-refresh-only` y que un plan guardado se trata como un dato sensible, de [Command: plan](https://opentofu.org/docs/cli/commands/plan/); qué guarda el estado y por qué se trata como un dato sensible, de [Sensitive Data in State](https://opentofu.org/docs/language/state/sensitive-data/); que el JSON trae los valores sensibles en texto, y que la salida común los tapa si no se pide otra cosa, de [Command: show](https://opentofu.org/docs/cli/commands/show/); para qué son las marcas `before_sensitive` y `after_sensitive`, de [JSON Output Format](https://opentofu.org/docs/internals/json-format/). Son de The OpenTofu Authors, en inglés, enlazadas y contadas con palabras propias. La fundición es inventada.
