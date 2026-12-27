# Hasta dónde llega un comodín (8 min)

Nadie escribe una línea por archivo. Se usan **comodines** (*wildcards*):

- `*` es cualquier cantidad de caracteres, también ninguno, y también barras `/`;
- `?` es exactamente un carácter.

Un comodín no entiende de carpetas ni de intenciones: compara letras. Para saber hasta dónde llega, escribí el nombre completo del recurso debajo del patrón y compará de principio a fin.

## Tres formas parecidas

**Caso ficticio.** Una escuela de música tiene tres depósitos: `musica-ejemplo-partituras`, `musica-ejemplo-partituras-privadas` y `musica-ejemplo-sueldos`.

| `Resource`, después de `arn:aws:s3:::` | Alcanza a | No alcanza a |
| --- | --- | --- |
| `musica-ejemplo-partituras` | El depósito mismo: por ejemplo, para listar qué hay | Sus objetos |
| `musica-ejemplo-partituras/*` | Sus objetos, en cualquier carpeta | El depósito mismo, y todo lo de `-privadas` |
| `musica-ejemplo-partituras*` | El depósito, sus objetos **y todo `musica-ejemplo-partituras-privadas`** | `musica-ejemplo-sueldos` |

La tercera se escribe para no poner dos renglones, y anda: todo lo que tenía que funcionar funciona. Lo que sobra no da ningún error. Un depósito que se cree mañana y empiece igual también entra.

Por eso listar lo que hay (`s3:ListBucket`) se pide sobre el depósito, sin barra, y leer un objeto (`s3:GetObject`), sobre lo de adentro.

## También en un `Deny`

Un comodín amplio en un `Deny` corta de más. Si a la directora le prohíben `*sueldos*`, tampoco puede abrir `musica-ejemplo-partituras/cancion-de-los-sueldos.pdf`. Y como el `Deny` gana siempre, sumarle un `Allow` con el nombre exacto de ese archivo no lo arregla. Hay que cambiar el `Deny`.

## Un caso para completar

La escuela tiene estas dos líneas en la política de `user/hilda`, que da clases de piano:

| Línea | Efecto | Acción | Recurso |
| --- | --- | --- | --- |
| `VerPartituras` | `Allow` | `s3:GetObject` | `musica-ejemplo-partituras/*` |
| `ExamenesNo` | `Deny` | `s3:*` | `musica-ejemplo-partituras/202?/examen*` |

| Pedido de Hilda | ¿Coincide `VerPartituras`? | ¿Coincide `ExamenesNo`? | Resultado |
| --- | --- | --- | --- |
| Leer `musica-ejemplo-partituras/2026/vals.pdf` | Sí | No: después de `2026/` no sigue `examen` | Permitido |
| Leer `musica-ejemplo-partituras/2026/examen-final.pdf` | Sí | Sí: `?` es el `6`, y `*` es `-final.pdf` | Está prohibido |
| Leer `musica-ejemplo-partituras/2026-bis/examen-final.pdf` | … | … | … |

Completá la última en tu hoja: «`VerPartituras`… porque… `ExamenesNo`… porque después de `202` y un carácter el patrón pide…».

Para comparar: está permitido. `VerPartituras` coincide. `ExamenesNo` no, porque después del `6` pide una barra y hay un guion. Si la escuela quería tapar todos los exámenes, a esa línea se le escapó uno.

> **Fuente:** qué hacen `*` y `?` en un recurso, y que `*` pasa por encima de las barras, de [IAM JSON policy elements: Resource](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_resource.html), de Amazon Web Services, en inglés. Solo enlace, con palabras propias. La escuela y sus depósitos son inventados.
