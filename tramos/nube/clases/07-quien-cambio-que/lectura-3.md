# Lo que el registro calla (8 min)

Un registro muestra lo que alguien decidió anotar. Antes de decir «no pasó», hay que saber si habría quedado escrito.

## Cambiar se anota; leer, muchas veces no

Google separa sus registros por tipo. Dos importan acá:

- **Los de actividad administrativa** anotan los cambios de configuración. Se escriben siempre: no se pueden apagar.
- **Los de acceso a datos** anotan, entre otras cosas, las lecturas. Salvo en un servicio, BigQuery, vienen apagados, porque pueden ser muchísimos y se cobran.

En AWS pasa algo parecido. Las lecturas de archivos son *data events*, eventos de datos: un registro de CloudTrail no los guarda si nadie lo pidió, y tienen un costo aparte.

## Lo público, según el proveedor

Alguien sin cuenta abre un archivo público. ¿Queda anotado?

- **En Google**, los recursos que se pueden abrir sin una cuenta no generan registros de auditoría.
- **En AWS**, si el registro de lecturas de ese depósito está encendido, sí: los pedidos sin cuenta figuran. En `userIdentity` no hay una persona; `accountId` dice `anonymous`.

La misma pregunta tiene dos respuestas. Hay que mirar la página del proveedor que uno usa, y no recordar la del otro. Los dos tienen además otros registros de uso, aparte del de auditoría.

## Tres veredictos

Ante cada afirmación, hay tres salidas:

| Veredicto | Cuándo |
| --- | --- |
| **La muestra un campo** | Podés señalar el evento y el campo que dicen eso, y no algo más chico |
| **La contradice un campo** | Podés señalar uno que dice otra cosa |
| **No se puede saber con esto** | Ningún campo lo dice ni lo desmiente. Escribí qué dato haría falta |

El tercero no es «es falso» ni «es probable». «No hay lecturas anotadas» es un hecho. «Nadie leyó» es otra frase, y necesita que las lecturas se estuvieran anotando.

Una ausencia prueba algo solo si se cumplen dos cosas: ese pedido se habría anotado, y tenés el registro completo de ese rato.

## Que siga ahí mañana

Quien administra la cuenta puede, en general, apagar el registro o borrar sus archivos. Apagarlo también es un pedido, y se busca. Para lo ya guardado hay dos caminos:

- **Otra cuenta**, que administre otra persona. AWS lo recomienda: una cuenta aparte para los registros.
- **Una retención** que no deje borrar antes de una fecha. En AWS hay dos modos. En *governance*, alguien con un permiso especial la saltea. En *compliance*, nadie borra ese archivo antes de la fecha, tampoco quien administra; la única salida es cerrar la cuenta entera.

Los dos cuidan lo que ya se guardó. Ninguno impide que alguien apague lo que se iba a guardar: para eso hace falta un aviso.

## Un caso para decidir

**Caso ficticio.** Una mutual abrió un depósito por error el lunes, de 10 a 12. Su registro anota los cambios; las lecturas, no. Alguien escribe en el informe: «No hubo accesos indebidos». Anotá qué veredicto le das y con qué frase la reemplazarías.

## Para llevarte

- Que un pedido figure no quiere decir que se cumplió: mirá `errorCode`.
- La identidad es con qué se pidió, no quién estaba detrás.
- El silencio solo prueba algo si ese pedido se habría anotado.
- «No se puede saber» es una respuesta completa cuando dice qué dato falta.

> **Fuentes:** los tipos de registro y qué pasa con lo que se abre sin cuenta, de [Cloud Audit Logs overview](https://docs.cloud.google.com/logging/docs/audit), de Google Cloud, en inglés, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: resumen, traducción y ejemplos propios. De Amazon Web Services, en inglés y solo enlazadas: las lecturas apagadas si nadie las pide, y su costo, de [Logging data events](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/logging-data-events-with-cloudtrail.html); los pedidos sin cuenta, de [Logging options for Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/logging-with-S3.html); `anonymous`, de [Identifying Amazon S3 requests using CloudTrail](https://docs.aws.amazon.com/AmazonS3/latest/userguide/cloudtrail-request-identification.html); la cuenta aparte y quién puede apagar el registro, de [Security best practices in AWS CloudTrail](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/best-practices-security.html); los dos modos de retención, de [Locking objects with Object Lock](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html). La mutual es inventada.
