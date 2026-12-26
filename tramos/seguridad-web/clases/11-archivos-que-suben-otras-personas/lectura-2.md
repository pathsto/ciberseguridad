# Qué dice ser y qué es

## Tres pistas sobre el tipo

El taller decidió recibir fotos PNG y JPEG, y presupuestos en PDF. Llega un archivo. ¿Es uno de esos? Hay tres pistas:

| Pista | Ejemplo | Quién la escribe | Qué muestra |
| --- | --- | --- | --- |
| La extensión del nombre | `.png` | Quien sube | Cómo se llama |
| El tipo declarado | `image/png` | Quien sube | Qué dice ser |
| Los primeros bytes | `89 50 4E 47…` | Quien sube, en el contenido | Cómo empieza de verdad |

Muchos formatos empiezan siempre igual. Esos bytes se llaman **firma**, en inglés *signature* o *magic bytes*:

- PNG: `89 50 4E 47 0D 0A 1A 0A`. En Python, `b"\x89PNG\r\n\x1a\n"`.
- JPEG: `FF D8 FF`. En Python, `b"\xff\xd8\xff"`.
- PDF: el texto `%PDF-`.

La `b` adelante de las comillas quiere decir que son bytes y no letras, y `\x89` es un byte escrito en hexadecimal.

Un texto llamado `notas.png` cumple con la primera pista y puede cumplir con la segunda. Con la tercera, no: empieza con letras.

## La regla: una lista y dos pistas que coincidan

```python
PERMITIDOS = {
    ".png": ("image/png", b"\x89PNG\r\n\x1a\n"),
    ".pdf": ("application/pdf", b"%PDF-"),
}
```

El archivo entra si su extensión **está en la lista** y su contenido **empieza con la firma de esa extensión**. Lo demás se rechaza. Es una lista de lo que se permite: un formato en el que nadie pensó queda afuera.

Dos detalles:

- Muchas cámaras escriben `IMG_0001.JPG`. La extensión se pasa a minúsculas antes de buscarla. Si no, se rechaza una foto legítima.
- Lo que se anota en la base es el tipo **de la lista**. El declarado no se usa para decidir. Se puede mirar para avisar de una equivocación.

## Cuánto entra

Un archivo permitido también puede ser un problema por su tamaño, o por la cantidad.

- **Máximo por pedido.** En Flask, `MAX_CONTENT_LENGTH` corta el pedido que se pasa y contesta 413 (*Content Too Large*).
- **Cupo por cuenta.** Cien archivos chicos pasan el máximo de a uno y llenan el disco entre todos. Se suma lo que cada cuenta ya subió, en archivos y en bytes. Si el cupo fuera uno solo para todo el taller, quien lo llena dejaría a las demás personas sin lugar.

## El orden importa

1. ¿Entró, y la reparación es suya?
2. ¿El pedido entra en el máximo?
3. ¿El tipo está permitido?
4. ¿Queda cupo?
5. Recién ahora, guardar.

El permiso va primero. En Flask, el archivo se lee recién cuando el programa usa `request.files`: si cortás antes, no leés nada de quien no podía subir. Y guardar va al final. Si se guarda antes, un «no» deja el archivo en el disco igual.

Por eso una prueba de rechazo mira **dos** cosas: el código de la respuesta y que en el disco no haya aparecido nada.

## Para completar

La lista tiene `.png`, `.jpg` y `.pdf`. La primera fila está resuelta. Completá las otras, y decí qué parte de la regla decide:

| Nombre | Empieza con | ¿Entra? ¿Qué lo decide? |
| --- | --- | --- |
| `frente.png` | `<!doctype` | No. La extensión está; la firma no coincide |
| `frente.png.html` | la firma de PNG | … |
| `hoja.pdf` | la firma de PNG | … |
| `IMG_0001.JPG` | la firma de JPEG | … |

> **Fuente:** permitir por lista, no confiar en el tipo declarado, mirar la firma y poner límites, de «File Upload Protection» en [File Upload Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html), de OWASP Cheat Sheets Series Team. El cupo por persona, en bytes y en archivos, del requisito 5.2.4 de [ASVS 5.0](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x14-V5-File-Handling.md), de OWASP. Las dos, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Las firmas, de las tablas del [MIME Sniffing Standard](https://mimesniff.spec.whatwg.org/), de WHATWG, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: resumen con palabras propias. `MAX_CONTENT_LENGTH`, de [Uploading Files](https://flask.palletsprojects.com/en/stable/patterns/fileuploads/), de Flask, que solo se enlaza. El código es propio.
