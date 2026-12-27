# Quién es «cualquiera», y qué está tapado (8 min)

Tres frases que se escuchan seguido, y qué hay que mirar en cada una.

## «Pide una cuenta, así que está cerrado»

AWS trae dos grupos ya hechos para las listas de acceso:

| Grupo | Quién entra |
| --- | --- |
| `AllUsers` | Cualquier persona, con cuenta o sin ella |
| `AuthenticatedUsers` | Cualquiera que tenga una cuenta de AWS, de cualquier parte |

El segundo se confunde con «la gente de mi organización». No lo es: es toda persona que tenga una cuenta del proveedor, y hacerse una no depende de vos. Por eso AWS cuenta los dos grupos como públicos. Google tiene el mismo par: `allUsers` y `allAuthenticatedUsers`.

## «Dice asterisco, así que está abierto»

Un `Principal` con `"*"` puede llevar una condición que achica a quién le llega. Hoy vas a ver dos datos:

- **`aws:PrincipalOrgID`**: a qué organización pertenece quien pide. Si la línea exige la tuya, alguien de afuera no cumple.
- **`s3:ExistingObjectTag/estado`**: una **etiqueta** del archivo. Sirve para marcar qué está publicado.

¿Y si el dato no está? Quien no tiene cuenta no trae organización, y un archivo puede no tener etiqueta. Entonces:

- `StringEquals`, «es igual a», **no se cumple**: no hay nada que comparar.
- `StringNotEquals`, «es distinto de», **se cumple**: lo que no está también es distinto.

Con `Allow`, la primera deja afuera lo que nadie marcó. La segunda lo deja salir.

## «Está cerrado, lo probé»

El bloqueo general **tapa y no borra**. La línea abierta sigue escrita. Si alguien lo apaga, aunque sea para otra cosa, vuelve a contar.

Por eso cada depósito tiene dos respuestas: a quién le llega hoy, y a quién le llegaría sin el bloqueo. Dos depósitos que hoy están cerrados pueden no tener nada en común:

| | Hoy | Sin el bloqueo |
| --- | --- | --- |
| Nada lo abre | Nadie de afuera | Nadie de afuera |
| Una línea lo abre y el bloqueo la tapa | Nadie de afuera | Cualquiera |

El bloqueo es una buena segunda defensa: conviene tenerlo prendido y, además, sacar la línea que sobra.

Como es de la cuenta entera, con el bloqueo prendido tampoco se ve lo que sí querés mostrar. Una salida es poner lo público en una cuenta aparte, sin bloqueo, y no guardar ahí nada más.

## Un caso para completar

**Caso ficticio.** Una cooperadora escolar guarda tres archivos en una cuenta con el **bloqueo general prendido**. Completá la última fila en tu hoja:

| Archivo | Qué dicen la política y la lista | Hoy | Sin el bloqueo |
| --- | --- | --- | --- |
| `rifa.pdf` | `Allow`, `"*"`, sin condición | Nadie de afuera: lo tapa el bloqueo | Cualquiera |
| `cuotas.csv` | `Allow` solo para `role/tesoreria` | Nadie de afuera: nada lo abre | Nadie de afuera |
| `becas.csv` | `Allow` solo para `role/tesoreria`. En la lista, `READ` para `AuthenticatedUsers` | … | … |

«Hoy… porque… Sin el bloqueo le llegaría a… porque…».

Para comparar: hoy, nadie de afuera, porque el bloqueo también tapa las listas. Sin él, le llegaría a cualquiera que tenga una cuenta del proveedor. A alguien sin cuenta, no.

> **Fuentes:** los dos grupos, de [Access control list (ACL) overview](https://docs.aws.amazon.com/AmazonS3/latest/userguide/acl-overview.html); qué cuenta como público, y que sacar el bloqueo vuelve a abrir lo que tapaba, de [Blocking public access to your Amazon S3 storage](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html); quién trae el dato de la organización, de [AWS global condition context keys](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html); qué da una condición cuando falta el dato, de [Condition operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html). Son de Amazon Web Services, en inglés, solo enlazadas. Los grupos de Google y la idea de separar lo público, de [Public access prevention](https://docs.cloud.google.com/storage/docs/public-access-prevention), de Google Cloud, en inglés, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: resumen, traducción y ejemplos propios. La cooperadora es inventada.
