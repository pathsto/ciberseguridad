# Quién, qué y sobre qué (8 min)

En la nube, casi todo se hace pidiéndole algo al proveedor: guardar un archivo, leerlo, borrarlo. Cada **pedido** (*request*) se acepta o se rechaza según lo que dicen las **políticas** (*policies*): textos cortos que alguien de tu organización escribió.

Acá las vas a leer en el formato de Amazon Web Services, AWS. Otros proveedores usan otros formatos y otras reglas.

## Las palabras que hacen falta

- **Identidad:** quien pide. Puede ser una persona con su usuario, `user/nora`, o un programa. Un programa usa un **rol** (*role*), una identidad sin contraseña propia que se le presta mientras trabaja: `role/turnos`.
- **Depósito** (*bucket*): el lugar donde se guardan archivos. Cada archivo es un **objeto**.
- **ARN:** el nombre completo de algo en AWS. `arn:aws:s3:::veterinaria-ejemplo-fichas/toby.json` es el objeto `toby.json` de un depósito. S3 es el servicio de archivos de AWS.

## Una política por dentro

**Caso ficticio.** Una veterinaria tiene esta política puesta en `role/turnos`, el programa que da los turnos:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "LeerFichas",
      "Effect": "Allow",
      "Action": "s3:GetObject",
      "Resource": "arn:aws:s3:::veterinaria-ejemplo-fichas/*"
    },
    {
      "Sid": "CirugiasNo",
      "Effect": "Deny",
      "Action": "s3:*",
      "Resource": "arn:aws:s3:::veterinaria-ejemplo-fichas/cirugias/*"
    }
  ]
}
```

`Statement` es una lista de **sentencias**. A cada una también se le dice **regla**. En esta clase le decimos **línea**, y la nombramos por su `Sid`, que es solo una etiqueta. `Version` es la del idioma en que está escrita la política, no la fecha en que se escribió.

| Elemento | Pregunta | En `LeerFichas` |
| --- | --- | --- |
| `Effect` | ¿Permite o prohíbe? | `Allow`, permite. La otra opción es `Deny`, prohíbe |
| `Principal` | ¿Quién? | No está: la política ya está puesta en `role/turnos` |
| `Action` | ¿Qué? | Leer un objeto. `s3:PutObject` es guardar; `s3:DeleteObject`, borrar |
| `Resource` | ¿Sobre qué? | Todo lo que hay adentro del depósito. `*` quiere decir «cualquier cosa» |

## Cómo se decide

1. **Todo empieza denegado.** Lo que ninguna línea nombra se rechaza.
2. **Hace falta un `Allow` que coincida** en quién, qué y sobre qué.
3. **Un `Deny` que coincida gana siempre.** No importa el orden ni cuántos `Allow` haya.

Tres pedidos de `role/turnos`, resueltos:

| Pedido | Líneas que coinciden | Resultado |
| --- | --- | --- |
| Leer `veterinaria-ejemplo-fichas/toby.json` | `LeerFichas` | **Permitido** |
| Leer `veterinaria-ejemplo-fichas/cirugias/toby.json` | `LeerFichas` y `CirugiasNo` | **Está prohibido.** Decide `CirugiasNo` |
| Guardar `veterinaria-ejemplo-fichas/toby.json` | Ninguna: `LeerFichas` habla de leer | **No hay permiso** |

El segundo es donde más se falla: se encuentra un `Allow` y se deja de leer. Leé siempre todas las líneas.

## Dos lugares donde puede estar

Una política se pone **en una identidad** y dice qué puede hacer ella, o **en un depósito** y dice quién puede hacer qué ahí. Esa segunda lleva `Principal`, con el nombre de quien pide, o `"*"`, que es cualquiera.

Dentro de una misma cuenta se juntan las dos. **Alcanza con un `Allow` en una**, y un `Deny` en cualquiera gana. Por eso alguien puede tener acceso sin que su propia política lo diga.

Antes del chequeo, tapá la última tabla y decidí los tres pedidos.

> **Fuentes:** la regla de decisión, de [How AWS enforcement code logic evaluates requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic_policy-eval-denyallow.html), y los dos lugares, de [Policy evaluation for requests within a single account](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic_policy-eval-basics.html), de Amazon Web Services, en inglés. No tienen licencia abierta: van solo enlazadas y explicadas con palabras propias. AWS nombra excepciones que no usamos: el usuario raíz de la cuenta, que empieza con acceso completo, y algunos recursos donde el permiso tiene que estar en su propia política. La veterinaria es inventada.
