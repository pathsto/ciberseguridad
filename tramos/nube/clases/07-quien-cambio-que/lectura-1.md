# Un pedido, seis preguntas (8 min)

En la nube, cambiar algo es hacer un pedido a la **API** del proveedor, la puerta por la que entran los programas. Da igual si alguien apretó un botón de la página o corrió un comando: por detrás hay un pedido. Por eso los cambios suelen quedar anotados.

El **registro de auditoría** (*audit log*) es esa lista de pedidos. Cada anotación es un **evento**. Acá lo vas a leer en el formato de Amazon Web Services, AWS: su registro se llama CloudTrail. Otros proveedores usan otros nombres para lo mismo.

Dos palabras más. Un **depósito** (*bucket*) es el lugar donde se guardan archivos. Un **rol** es una identidad que alguien autorizado toma por un rato: recibe una credencial que vence y pide con los permisos del rol. A ese rato se le dice **sesión**, y tiene un nombre.

## Las seis preguntas

| Pregunta | Campo |
| --- | --- |
| ¿Cuándo? | `eventTime`, en hora universal, UTC |
| ¿Quién? | `userIdentity`, sobre todo `arn`, que es el nombre completo |
| ¿Desde dónde? | `sourceIPAddress` |
| ¿Qué pidió? | `eventName`, el nombre del pedido |
| ¿Sobre qué y con qué valores? | `requestParameters` |
| ¿Salió bien? | `errorCode`: aparece si el pedido devolvió un error |

La última es la que más se saltea. **Que un pedido figure no quiere decir que haya cambiado algo.** Los rechazados también se anotan, con el mismo `eventName` y los mismos valores. La diferencia es un campo.

## Un caso resuelto

**Caso ficticio.** Una peña de folclore guarda archivos en la nube. Alguien dice: «A las 18:40, Tadeo borró la política del depósito de socios». Una **política** es la lista de reglas que dice quién puede hacer qué. Este es el evento, con algunos campos:

```json
{
  "eventTime": "2027-02-09T18:40:12Z",
  "userIdentity": {
    "type": "AssumedRole",
    "arn": "arn:aws:sts::111122223333:assumed-role/sistemas/tadeo"
  },
  "eventName": "DeleteBucketPolicy",
  "sourceIPAddress": "203.0.113.8",
  "errorCode": "AccessDenied",
  "requestParameters": { "bucketName": "pena-ejemplo-socios" }
}
```

1. **Cuándo:** 18:40:12, en UTC. En la Argentina eran las 15:40:12.
2. **Quién:** la sesión `tadeo` del rol `sistemas`. En un rol tomado, el `arn` termina en el rol y la sesión.
3. **Desde dónde:** `203.0.113.8`. Es una dirección de internet. No es una persona ni un lugar: detrás puede haber una oficina entera.
4. **Qué pidió:** borrar la política de `pena-ejemplo-socios`.
5. **Salió bien:** no. `AccessDenied` es «acceso denegado».

La frase es falsa: a las 18:40 se **pidió** borrar la política, y se rechazó. Lo que sí se puede escribir es: «A las 18:40:12, la sesión `tadeo` pidió borrar la política y no pudo».

Fijate también qué **no** dice el evento: por qué lo pidió, y si era Tadeo quien usaba esa sesión.

## El orden no viene dado

Los archivos de CloudTrail no traen los eventos ordenados. Antes de contar una historia, ordenalos por `eventTime`. Y cada hecho de la historia se escribe con el campo que lo muestra: así, quien la lea puede ir a buscarlo.

Antes del chequeo, tapá la tabla y decí las seis preguntas con su campo.

> **Fuentes:** qué dice cada campo, de [CloudTrail record contents](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-event-reference-record-contents.html); la forma de `userIdentity`, de [CloudTrail userIdentity element](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-event-reference-user-identity.html); que los eventos no vienen en orden, de [CloudTrail log file entries for Amazon S3 and S3 on Outposts](https://docs.aws.amazon.com/AmazonS3/latest/userguide/cloudtrail-logging-understanding-s3-entries.html); qué es un rol, de [IAM roles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html). Son de Amazon Web Services, en inglés, solo enlazadas y con palabras propias. La peña es inventada.
