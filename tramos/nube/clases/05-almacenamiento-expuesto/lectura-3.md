# Un enlace que abre solo, y dos defensas que no alcanzan (8 min)

A veces hay que pasarle un archivo privado a alguien sin cuenta, una sola vez. Abrir el depósito para eso es demasiado. Para ese caso existe el **enlace firmado** (*signed URL*; AWS le dice *presigned URL*).

## Qué lleva adentro

Quien ya tiene permiso arma un enlace con cuatro cosas: qué archivo, hasta cuándo, con qué clave se firmó y la **firma**.

En esta clase la firma es un **HMAC**: un código que se calcula con un texto y un secreto. Sin el secreto no se puede armar uno que coincida, y si cambia una letra del texto, el código es otro. Cada proveedor tiene su propio formato; la idea es la misma.

Cuando alguien abre el enlace, el servicio hace tres preguntas:

1. ¿La clave con la que se firmó sigue vigente?
2. ¿La firma coincide con lo que dice el enlace? Si alguien cambió el archivo o la fecha, no.
3. ¿Ya venció?

Fijate lo que **no** pregunta: quién sos.

## Lo que se deduce de ahí

- **Quien lo tiene, entra.** Si lo reenvían, funciona igual. El enlace no sabe para quién era.
- **El bloqueo general no lo frena.** No abre el archivo al público: es un pedido con el permiso de quien firmó. Google lo dice así en su página.
- **Deja de servir cuando vence o cuando se retira la clave.** Retirarla corta **todos** los enlaces firmados con ella, también los que estaban bien. También se corta si borrás el archivo o si quien firmó pierde el permiso: el enlace puede lo mismo que quien lo firmó.

Por eso conviene que dure lo justo, que sea para un solo archivo y que se mande por un canal que controles. En un chat de cien personas, lo tienen cien personas.

## Dos defensas que acá no alcanzan

**Cifrar el disco.** Protege si alguien se lleva el disco o lo lee sin pasar por el servicio. Pero el servicio tiene la clave, y descifra el archivo para quien las reglas dejan pasar. Si las reglas dejan pasar a cualquiera, le llega a cualquiera, legible. Así funciona el cifrado que S3 trae puesto. La excepción: si el archivo se cifra con una clave del servicio de claves de AWS, KMS, el pedido necesita también permiso sobre esa clave. Ahí lo que frena es ese permiso, que es otra regla, no el disco cifrado.

**Cerrar puertos en tu red.** El pedido de alguien de afuera no pasa por tu red. Va de la computadora de quien pide a los servidores del proveedor. Tu firewall cuida tus máquinas y no se entera.

Las dos sirven para otras cosas. Un depósito abierto se cierra donde se abrió: en la política, en la lista o en el bloqueo.

## Un caso para decidir

**Caso ficticio.** Un estudio contable le manda a una clienta un enlace firmado a su balance. Vence a las 18. A las 15, ella lo pega en el grupo de la empresa. Anotá quién puede abrirlo a las 16 y qué harías si te enterás a esa hora. El chequeo empieza por ahí.

## Para llevarte

- Mirá la política, la lista y el bloqueo. Con que una lo abra, alcanza; un `Deny` gana.
- «Cualquiera con una cuenta» es cualquiera.
- El bloqueo tapa y no borra: preguntá qué pasa si se apaga.
- Un enlace firmado es una llave: abre para quien la tiene, hasta que vence o se retira la clave.
- Cifrar el disco y cerrar puertos no cambian a quién dejan pasar las reglas.

> **Fuentes:** qué es un enlace firmado, quién lo puede usar y cuándo deja de servir, de [Signed URLs](https://docs.cloud.google.com/storage/docs/access-control/signed-urls); que el bloqueo no lo frena, de [Public access prevention](https://docs.cloud.google.com/storage/docs/public-access-prevention). Son de Google Cloud, en inglés, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: resumen, traducción y ejemplos propios. Que el enlace puede lo mismo que quien lo firmó, de [Download and upload objects with presigned URLs](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-presigned-url.html); el cifrado que hace el servicio, de [Protecting data with server-side encryption](https://docs.aws.amazon.com/AmazonS3/latest/userguide/serv-side-encryption.html); el permiso sobre la clave de KMS, de [Using server-side encryption with AWS KMS keys](https://docs.aws.amazon.com/AmazonS3/latest/userguide/UsingKMSEncryption.html). Son de Amazon Web Services, en inglés, solo enlazadas. El estudio contable es inventado.
