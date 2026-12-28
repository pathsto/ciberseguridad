# Actuar como otra identidad (8 min)

Un permiso puede no nombrar ningún dato y servir igual para llegar a los datos. Alcanza con que permita **actuar como otra identidad** que sí los lee. A eso se le dice **escalar privilegios** (*privilege escalation*): conseguir más permisos de los que te dieron.

## Lo que hace falta recordar

Tres frases sobre las políticas. Todo pedido empieza rechazado. Se acepta si una línea `Allow` coincide con quién pide, qué y sobre qué, y un `Deny` que coincide gana siempre. Un `*` al final de un nombre alcanza a todo lo que empiece igual, también a lo que se cree mañana.

Y dos palabras. Una **identidad** es quien pide: una persona o un programa con su usuario, `user/hugo`, o un **rol**, `role/pista`, que alguien autorizado toma por un rato. Quién puede tomar un rol lo dice su **confianza** (*trust policy*), una política aparte. Puede nombrar a una persona, a otro rol o a un servicio del proveedor, como el que corre máquinas.

## Cinco pasos

Si una identidad puede actuar como otra, dibujamos una **flecha**. En esta clase miramos cinco maneras, con los nombres de Amazon Web Services, AWS:

| Paso | Qué permite | Qué hace falta |
| --- | --- | --- |
| **tomar** | Pedir una credencial del rol | Que la confianza del rol te nombre |
| **abrir** | Cambiar la confianza de un rol, sumarte y tomarlo | `iam:UpdateAssumeRolePolicy` sobre ese rol |
| **clave** | Crear una clave de acceso de otro usuario, y entrar con ella | `iam:CreateAccessKey` sobre ese usuario. Los roles no tienen claves |
| **maquina** | Crear una máquina con un rol puesto. Lo que corre ahí pide con ese rol | Tres cosas: `ec2:RunInstances`, que crea máquinas; `iam:PassRole` sobre ese rol, hacia EC2; y que la confianza del rol nombre a EC2, el servicio de máquinas |
| **escribir** | Ponerle a una identidad los permisos que quieras | `iam:PutUserPolicy` o `iam:PutRolePolicy`, o `iam:AttachUserPolicy` o `iam:AttachRolePolicy`, que adjuntan una política ya escrita |

`iam:PassRole` se lee «pasar un rol»: dárselo a un servicio para que trabaje con él. Quien crea la máquina también elige qué programa corre al arrancar. Por eso no necesita entrar a ella.

Ninguno de los cinco dice «leer datos». Todos son trabajos comunes: renovar claves, publicar un sitio, ordenar permisos.

## Un caso resuelto

**Caso ficticio.** Una sala de esgrima tiene cuatro identidades:

| Identidad | Sus líneas |
| --- | --- |
| `user/hugo` | Permite `iam:CreateAccessKey` sobre `user/*` |
| `user/delia` | Permite leer las fichas médicas |
| `role/pista` | Confianza: EC2. Permite `iam:PassRole` sobre `*` |
| `role/fichas` | Confianza: EC2. Permite leer las fichas médicas |

1. **¿Hugo llega a Delia?** Sí, con **clave**: `user/*` la incluye. Hugo no tiene ningún permiso sobre las fichas. Con la clave nueva pide como Delia, y ella sí.
2. **¿Hugo llega a `role/fichas`?** No con ese paso. Un rol no tiene claves, y su confianza nombra a EC2, no a Hugo.
3. **¿`role/pista` llega a `role/fichas`?** No. Parece que sí, porque puede pasar cualquier rol y `role/fichas` confía en EC2. Falta una de las tres cosas: ninguna línea le deja crear una máquina.

El tercero enseña a no asustarse por un `*`. El primero, a no tranquilizarse porque el permiso habla de claves.

Antes del chequeo, tapá la tabla y decí los cinco pasos, con lo que pide cada uno.

> **Fuentes:** las maneras de escalar actuando como otra cuenta, adaptadas de «Protect against privilege-escalation threats», en [Best practices for using service accounts securely](https://docs.cloud.google.com/iam/docs/best-practices-service-accounts), de Google Cloud, en inglés, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción, resumen y pasaje a los nombres de AWS. Lo demás, en inglés, solo enlazado y con palabras propias, es de Amazon Web Services: pasar un rol, de [Grant a user permissions to pass a role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_passrole.html); qué hace falta para crear una máquina con un rol, de [Use an IAM role to grant permissions to applications](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_switch-role-ec2.html); qué corre al arrancar, de [Run commands when you launch an EC2 instance](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/user-data.html); la confianza, de [AssumeRole](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRole.html); las claves, de [CreateAccessKey](https://docs.aws.amazon.com/IAM/latest/APIReference/API_CreateAccessKey.html); cambiar permisos y confianza, de [PutRolePolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_PutRolePolicy.html). La lista de cinco es un recorte de esta clase. La sala es inventada.
