# Las reglas que lo frenan (8 min)

Leer cada plan a mano sirve, y cansa. Con el décimo del día, un `delete` se pasa. Por eso las decisiones que no cambian se escriben como **reglas**: un programa lee el plan y lo frena si rompe alguna.

## Cuatro decisiones

Una regla no decide nada nuevo. Comprueba algo que alguien ya decidió:

| Decisión | De dónde viene, en una frase | Qué mira la regla |
| --- | --- | --- |
| **D1.** Un depósito es privado, salvo que tenga su excepción escrita | Clase 5: lo público se hace a propósito, y se anota por qué | `publico` y el nombre |
| **D2.** Los puertos de administración, 22 y 3389, no se abren a todo internet | Por ahí se entra a manejar una máquina. Un **puerto** es el número que distingue cada servicio | Los puertos y el origen |
| **D3.** Una política nombra cada acción y cada depósito, sin `*`, el **comodín**. Adentro de un depósito, el `*` vale | Clase 3: cada programa recibe solo lo que su tarea necesita | Las acciones y las rutas |
| **D4.** Ninguna base ni depósito se borra en un cambio común. Si hay que borrar, va aparte, con una copia que ya se probó recuperar | Un borrado no se deshace con otro plan | El tipo y `actions` |

«Todo internet» se escribe `0.0.0.0/0`, o `::/0` en las direcciones más nuevas, las de IPv6. `203.0.113.10/32` es una sola dirección.

Las tres primeras miran `after`, lo que va a quedar. La cuarta mira `actions`, porque lo que se borra no queda en ningún `after`.

## Tres respuestas, no dos

Algunos valores no existen todavía. Si el plan crea una dirección de internet, el número lo da el proveedor **al aplicar**. En el plan, ese campo falta en `after`, y figura con `true` en `after_unknown`.

Supongamos que una regla abre el puerto 22 a esa dirección. ¿Rompe D2? Con el plan solo, no hay forma de saberlo. Entonces la regla contesta una tercera cosa: **«no se puede saber todavía»**.

- Si contestara «pasa», aprobaría algo que no miró.
- Si contestara «frena», diría que rompe una decisión, y no lo sabe.

Con esa respuesta, **el plan no se aplica todavía** y lo mira una persona. ¿Dónde? En los archivos, que dicen de dónde va a salir el valor. Si no alcanza, se crea primero la dirección, y se pide un plan nuevo con el número ya puesto.

## Lo que falta importa si puede cambiar la respuesta

Casi todo recurso nuevo trae `"id": true` en `after_unknown`. Si eso alcanzara para no saber, nada pasaría nunca. La pregunta es si **ese valor** decide:

| Cambio | Qué no se sabe | Respuesta |
| --- | --- | --- |
| Depósito con `publico: false` | `id` | Pasa: el `id` no decide nada |
| Puerto 22 | El origen | No se puede saber todavía |
| Puerto 443, la página | El origen | Pasa: con cualquier origen, D2 se cumple |
| Puerto 22 a `0.0.0.0/0` | `id` | Frena: ya se sabe |

La tercera fila acepta otra respuesta. Una regla más prudente también puede decir ahí «no se puede saber todavía»: hace mirar de más, y no deja pasar nada malo.

Para el plan entero, se juntan las respuestas. **Una sola que frena, frena.** Si ninguna frena y alguna no sabe, no se sabe. Si todas pasan, pasa.

## Una regla también se prueba

Una regla que frena todo frena los planes malos. También frena los buenos, y a la semana alguien la apaga. Por eso cada regla se prueba con **dos planes parecidos**: uno que tiene que frenar y otro que tiene que pasar. Cuanto más se parecen, más dice la prueba. El puerto 22 a todo internet, y el 22 a una sola dirección.

## Uno para completar

**Caso ficticio.** Un criadero de caracoles tiene estas mismas cuatro decisiones y ninguna excepción. Un plan trae dos cambios. Completá en tu hoja:

- `nube_regla_entrada.balanza`, `create`, puertos 3000 a 4000, origen en `after_unknown`: contesta…, porque entre 3000 y 4000…
- `nube_politica.planilla`, `update`, de `criadero-ejemplo-ventas/*` a `criadero-ejemplo-*/*`: contesta…, porque…
- El plan entero:…

Para comparar: no se puede saber todavía, porque está el 3389 y falta el origen. Frena, porque el `*` quedó en el nombre del depósito y alcanza a todos los que empiecen igual. Y el plan entero frena.

## Lo que «pasa» no dice

«Pasa» quiere decir que **ninguna de estas reglas lo frena**. No dice que el cambio sea el que se pidió, ni que sea bueno. Un permiso nuevo para borrar fotos pasa las cuatro: si nadie lo pidió, igual está mal. Por eso el pedido se lee también.

> **Fuentes:** qué es `after_unknown`, y que un reemplazo se reconoce buscando `delete`, de [JSON Output Format](https://opentofu.org/docs/internals/json-format/), de The OpenTofu Authors, en inglés, enlazada y contada con palabras propias. Las cuatro decisiones, las tres respuestas y el criadero son propios de esta clase.
