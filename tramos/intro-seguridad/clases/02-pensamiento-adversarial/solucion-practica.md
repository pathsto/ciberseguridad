# Cómo revisar tu parte

**Imprenta ficticia.** Los nombres se sortean. Compará el razonamiento con tus salidas.

## Dos hipótesis que admiten corrección

- Alguien interno pudo querer desacreditar al nuevo responsable para recuperar influencia. D1 da contexto para esa sospecha, pero D2 pide dinero, no un cambio de funciones. Una prueba independiente de que la nota vino de afuera sin intervención interna debilitaría esa explicación.
- Alguien externo pudo enterarse de la confusión y querer cobrar sin conocer las listas. D2 encaja con el lucro. No sabemos cómo se enteró; una constancia confiable de que la nota salió exclusivamente de mesa descartaría esa versión externa.

D3 también admite que mesa cargó dos veces un lote por error. Ninguna hipótesis explica por sí sola la otra acción. Haría falta vincular la edición con quien redactó la nota.

## Las cuatro filas

| Frente al cierre | Frente al registro posterior | Decisión |
|---|---|---|
| Coincide en dos archivos | No figuran | Mantener ambos |
| Difiere en uno | Figura y coincide | Anotar ese nombre en aprobado |
| Difiere en otro | No figura | Anotarlo en pendiente y consultar antes de despachar |

D4 permite decir que el último cambio carece de aprobación registrada. No reviertas el primero. Podés corroborar dos diferencias de contenido, no que hayan aumentado las cantidades: faltan las filas anteriores. Tampoco hay una firma del autor en el hash.

## El permiso que sobra en cada caso

Por D5, mesa necesita `rw-`, despacho `r--` y feria `---`. Usá los nombres de tu ronda:

- Donde viste `-rw-r--r--`, aplicá `chmod o-r nombre.csv`.
- Donde viste `-rw-rw----`, aplicá `chmod g-w nombre.csv`.
- Las otras dos listas ya tienen `-rw-r-----`.

Al repetir el listado, las cuatro quedan con ese último modo. Compará los cuatro hashes SHA-256 completos de `antes.txt` con los de `despues.txt`, por nombre. Cada par debe coincidir. Desde `trabajo/copias`, `sha256sum -c ../antes.txt` (o `shasum -a 256 -c ../antes.txt`) debe dar cuatro resultados `OK`.

Los controles contra el cierre y el registro posterior responden otra pregunta. Si volvieras a editar la lista pendiente, seguiría dando `FAILED` frente al cierre y seguiría fuera del registro posterior. Solo al comparar con el hash previo al ajuste detectarías esa segunda edición. La lectura posible de feria antes del ajuste tampoco demuestra que haya leído.

Si el verificador acepta, todavía falta justificar el parte. Por ejemplo: «Conserven la actualización que coincide con el registro posterior. Separen la otra lista modificada y soliciten confirmación a la oficina. No hay evidencia que permita atribuirle la nota al turno anterior». Reemplazá las descripciones por tus nombres de archivo.
