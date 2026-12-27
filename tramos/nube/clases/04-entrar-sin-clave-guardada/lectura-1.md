# Tres preguntas para una credencial (8 min)

Para entrar a la nube hay que mostrar algo: una contraseña, una clave, un token. Eso es una **credencial**. Quien la muestra entra con la identidad y los permisos que tenga detrás, sea quien sea.

Una **clave de acceso** (*access key*) es la credencial que se le suele dar a un programa: un identificador y un texto secreto. Queda escrita en un archivo y, en general, vale hasta que alguien la retire. La copia sirve igual que el original.

Una **credencial temporal** se pide en el momento y trae su vencimiento. Quien la copia también puede entrar, pero por un rato. Nadie tiene que enterarse de la copia para que deje de servir.

Ante cualquier credencial, preguntá:

1. **¿Cuánto dura?** «Hasta que alguien la retire» también es una respuesta.
2. **¿Quién más la puede usar si se copia?** Mirá dónde está escrita, quién llega a ese lugar y qué permite.
3. **¿Qué la reemplaza?** Depende de quién entra y desde dónde.

## Qué reemplaza a cada una

| Quién entra | Con qué conviene que entre |
| --- | --- |
| Una persona | Con su propia cuenta y un segundo factor, en un solo lugar de ingreso. De ahí recibe una credencial temporal |
| Un programa que corre **en** la nube | Con el **rol** de la máquina o del contenedor donde corre. El proveedor le entrega una credencial temporal y la renueva solo |
| Un programa que corre **afuera**, en una plataforma que emite tokens | Con el token de esa plataforma, que la nube cambia por una credencial temporal |
| Un programa que no puede con nada de eso | Con una clave larga, cuidada y con fecha de cambio. Es la excepción, y se escribe por qué |
| Un agente | Igual que un programa, según dónde corra. Con identidad propia, aunque trabaje para una persona u otro programa |

Un **rol** es una identidad sin contraseña ni clave propias: alguien o algo autorizado la toma por un rato.

En AWS, una sesión pedida con un token de otra plataforma dura una hora si no se dice otra cosa. Se puede elegir desde 15 minutos hasta el máximo del rol, que va de 1 a 12 horas.

## Un caso resuelto

**Caso ficticio.** En una cooperativa de imprenta, el programa «presupuestos» corre en una máquina virtual de la nube. Su clave está en un archivo de la máquina, desde 2023.

- **¿Cuánto dura?** No vence: vale hasta que alguien la retire.
- **¿Quién más la puede usar?** Cualquiera que copie ese archivo, o una copia de seguridad que lo incluya, desde cualquier lugar.
- **¿Qué la reemplaza?** El programa corre en la nube, así que puede usar el rol de su máquina. Se borra la clave, y no queda nada que guardar.

¿Y cambiarla cada mes? Mejora la primera respuesta y deja las otras igual: sigue habiendo un archivo para copiar.

## Dos programas en la misma máquina

El rol es de la **máquina**. Si «presupuestos» y otro programa corren juntos y los dos le piden la credencial a ella, reciben la misma. Entonces no se le puede dar menos a uno, y el registro no los separa. Para que cada uno tenga su rol, se corren por separado: en otra máquina, o en contenedores a los que el proveedor les dé un rol a cada uno.

## La cuenta de emergencia

Si falla el lugar de ingreso, nadie entra. Por eso se guarda una **cuenta de emergencia**, que no depende de ese sistema. Su contraseña dura mucho, a propósito. Se compensa con otras cosas: segundo factor, guardada fuera de línea, un aviso cada vez que alguien entra, y un ensayo para saber que funciona. No se usa para el trabajo diario.

Antes del chequeo, tapá la tabla y decí de memoria qué reemplaza a una clave en un programa de la nube y en uno de afuera.

> **Fuentes**, en inglés y solo enlazadas: personas y programas con credenciales temporales, de [Security best practices in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html); qué es una credencial temporal, de [Temporary security credentials in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp.html); el rol de una máquina, de [Retrieve security credentials from instance metadata](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-metadata-security-credentials.html); cuánto dura la sesión, de [AssumeRoleWithWebIdentity](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRoleWithWebIdentity.html); la cuenta de emergencia, de [Establish emergency access process](https://docs.aws.amazon.com/wellarchitected/latest/security-pillar/sec_permissions_emergency_process.html). Son de Amazon Web Services. La imprenta, la tabla y la explicación son propias.
