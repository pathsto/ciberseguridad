# Todas las reglas que tocan un archivo (8 min)

Un archivo en la nube no es público ni privado por sí solo. Lo decide el proveedor cada vez que alguien lo pide, y mira varias reglas juntas. Acá las vas a leer en el formato de Amazon Web Services, AWS. Su servicio de archivos es S3. Otros proveedores usan otros nombres.

Un **depósito** (*bucket*) es el lugar donde se guardan archivos. La pregunta de hoy es siempre la misma: ¿le llega este archivo a alguien de afuera?

## Tres lugares donde mirar

**1. La política del depósito.** Es una lista de líneas. Cada una dice si permite (`Allow`) o prohíbe (`Deny`), a quién (`Principal`), qué cosa (`Action`), sobre qué (`Resource`) y, a veces, con qué condición (`Condition`). Todo empieza denegado: hace falta un `Allow` que coincida, y un `Deny` que coincida gana siempre.

Para alguien de afuera cuentan las líneas donde `Principal` es `"*"`, que quiere decir cualquiera. También se escribe `{"AWS": "*"}`.

**2. La lista de acceso** (*access control list*, ACL). Es más vieja y más simple: una lista de permisos que tiene cada archivo, aparte de la política. Da permisos a cuentas o a grupos, y no puede prohibir. El permiso `READ` sobre un archivo deja leerlo. En los depósitos nuevos de AWS las listas vienen desactivadas, pero en los que ya existían pueden seguir contando. En los casos de esta clase están activadas.

El depósito tiene además su propia lista. Ahí, `READ` deja ver los nombres de lo que hay adentro, no abrirlo.

**3. El bloqueo general** (*Block Public Access*). Es un interruptor de la cuenta entera: mientras está prendido, lo que la política o la lista le abren al público no cuenta. En AWS son cuatro opciones; en esta clase, «prendido» quiere decir las cuatro. También se puede prender en un solo depósito. Acá usamos nada más el de la cuenta.

## En qué orden decidir

1. ¿Algún `Deny` alcanza a quien pide? Entonces **está prohibido**: no le llega, aunque la lista lo abra.
2. ¿Algo lo abre, en la política **o** en la lista? Con uno alcanza. Si nada lo abre, **no hay permiso**: no le llega.
3. Si algo lo abre, ¿el bloqueo está prendido? Entonces hoy está tapado.

## Un caso resuelto

**Caso ficticio.** Un club de remo guarda todo en `remo-ejemplo-club`. El bloqueo general está apagado. La política tiene tres líneas:

```json
"Statement": [
  {
    "Sid": "Secretaria",
    "Effect": "Allow",
    "Principal": { "AWS": "arn:aws:iam::111122223333:role/secretaria" },
    "Action": "s3:GetObject",
    "Resource": "arn:aws:s3:::remo-ejemplo-club/*"
  },
  {
    "Sid": "Calendario",
    "Effect": "Allow",
    "Principal": "*",
    "Action": "s3:GetObject",
    "Resource": "arn:aws:s3:::remo-ejemplo-club/carreras/*"
  },
  {
    "Sid": "ActasNo",
    "Effect": "Deny",
    "Principal": "*",
    "Action": "s3:GetObject",
    "Resource": "arn:aws:s3:::remo-ejemplo-club/carreras/actas/*"
  }
]
```

`Sid` es la etiqueta de cada línea. `s3:GetObject` es leer un archivo. `Resource` lleva el nombre completo, y `*` es «cualquier cosa que siga». Un **rol**, como `role/secretaria`, es una identidad que alguien usa mientras trabaja.

Una persona sin cuenta pide tres archivos:

| Archivo | Su lista de acceso | ¿Le llega? | Qué decidió |
| --- | --- | --- | --- |
| `carreras/marzo.pdf` | Solo la cuenta del club | Sí | `Calendario` |
| `carreras/actas/marzo.pdf` | Solo la cuenta del club | No | `ActasNo`: gana aunque `Calendario` coincida |
| `inscripciones.csv` | `READ` para todos | **Sí** | La lista de acceso |

En el tercero es donde más se falla. La política nombra solo a la secretaría, y quien lee la política sola contesta que está cerrado. Lo abrió la lista.

Si mañana prenden el bloqueo general, los tres quedan cerrados para afuera, también el calendario.

Antes del chequeo, tapá la tabla y decidí los tres.

> **Fuentes:** el bloqueo general y sus cuatro opciones, de [Blocking public access to your Amazon S3 storage](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html); los permisos de una lista sobre un depósito y sobre un archivo, de [Access control list (ACL) overview](https://docs.aws.amazon.com/AmazonS3/latest/userguide/acl-overview.html); las listas desactivadas en depósitos nuevos, de [Controlling ownership of objects and disabling ACLs for your bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/about-object-ownership.html); que una prohibición de la política corta antes de mirar la lista, de [How Amazon S3 authorizes a request for an object operation](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-auth-workflow-object-operation.html). Son de Amazon Web Services, en inglés, solo enlazadas y con palabras propias. El club es inventado.
