# Tres recortes: acción, recurso y condición (8 min)

Con la tabla escrita, la política se achica por tres lados. Usamos el formato de AWS, que es JSON: texto con llaves, corchetes y comillas.

```json
{
  "Sid": "LeerTurnos",
  "Effect": "Allow",
  "Action": "s3:GetObject",
  "Resource": "arn:aws:s3:::vet-archivos/turnos/*"
}
```

Es una regla de «recordatorios». `Sid` es un nombre para reconocerla. `vet-archivos` es el depósito. El texto que empieza con `arn` es el **ARN**, el nombre completo de un recurso en AWS. Esta política está puesta sobre la identidad del programa, así que no hace falta decir de quién es.

## La acción, con nombre

| Acción | Qué permite |
| --- | --- |
| `s3:GetObject` | Leer o bajar un archivo |
| `s3:PutObject` | Guardar un archivo, también arriba de uno que ya existe |
| `s3:DeleteObject` | Borrar un archivo |
| `s3:ListBucket` | Pedir la lista de los archivos de un depósito |
| `s3:PutObjectAcl` | Cambiar quién puede usar un archivo |

El asterisco `*` es un **comodín** (*wildcard*): reemplaza cualquier cantidad de caracteres. Hay otro, `?`, que reemplaza uno solo. `s3:Put*` parece «guardar», y también alcanza a `s3:PutObjectAcl`. Por eso conviene nombrar cada acción.

## El recurso, con su barra

En un ARN, el comodín no se detiene en las barras. `turnos/*` alcanza a `turnos/hoy.csv` y también a `turnos/2025/marzo/hoy.csv`: para el almacenamiento, la barra es un carácter más del nombre.

Mirá qué cambia si falta:

| Recurso en la regla | `turnos/hoy.csv` | `turnos-cirugia/luna.pdf` |
| --- | --- | --- |
| `…:vet-archivos/turnos/*` | sí | no |
| `…:vet-archivos/turnos*` | sí | **sí** |

Los dos nombres empiezan igual. La barra antes del comodín deja afuera al vecino.

## La condición, cuando el recurso no alcanza

Pedir una lista es distinto: se pide **sobre el depósito**, y no sobre un archivo. En una regla para `s3:ListBucket`, el recurso es `arn:aws:s3:::vet-archivos`, sin nada después. Y así, esa regla muestra los nombres de todo.

El recorte se hace con una **condición** sobre un dato del pedido. Cuando un programa pide una lista puede decir con qué tienen que empezar los nombres. Ese dato se llama `s3:prefix`:

```json
"Condition": { "StringEquals": { "s3:prefix": "turnos/" } }
```

`StringEquals` pide que el dato sea igual. `StringLike` hace lo mismo, y acepta comodines. **Si el pedido no trae el dato, ninguna de las dos se cumple**, y la regla no permite nada. Así, quien pide la lista sin prefijo, para ver todo, queda afuera.

Una condición no va siempre. Va cuando la acción y el recurso solos dejan pasar algo que la tabla rechaza.

## Un caso para completar

«recordatorios» también guarda el resumen del día 1, en `resumenes/`. Completá la regla en tu hoja:

```json
{
  "Sid": "GuardarResumen",
  "Effect": "Allow",
  "Action": "…",
  "Resource": "arn:aws:s3:::vet-archivos/…"
}
```

La acción es… porque la tarea… El recurso termina en… para que no alcance a…

Para comparar: `s3:PutObject` y `resumenes/*`. No lleva `s3:GetObject`, porque los guarda y no los lee. Tampoco lleva condición: no pide listas.

> **Fuentes**, en inglés y solo enlazadas: hasta dónde llega un comodín, de [Resource](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_resource.html); qué pasa si el pedido no trae el dato, de [Condition operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html); la condición sobre el prefijo, de [Bucket policy examples using condition keys](https://docs.aws.amazon.com/AmazonS3/latest/userguide/amazon-s3-policy-keys.html); guardar arriba de un archivo, de [PutObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObject.html). Son de Amazon Web Services. Los ejemplos son propios.
