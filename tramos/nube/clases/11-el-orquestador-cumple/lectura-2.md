# Quién puede escribirlo (8 min)

Si lo escrito manda, importa quién puede escribir. En Kubernetes eso se decide con **RBAC**, permisos por rol (*role-based access control*).

## Las piezas

- **Espacio de nombres** (*namespace*): una división del clúster, con un nombre. Los Pods, los secretos y los roles viven en uno.
- **Cuenta:** quien pide. Puede ser una persona o una **cuenta de servicio** (*ServiceAccount*), la que usa un programa. Cada cuenta de servicio vive en un espacio.
- **Secret:** un objeto que guarda una clave o una contraseña. Acá le decimos **secreto**.
- **Role:** una lista de permisos en un espacio. Dice qué verbos (`get`, `list`, `create`, `delete`) sobre qué recursos (`pods`, `secrets`).
- **RoleBinding:** la **atadura** que le da un rol a una cuenta, en un espacio.
- **ClusterRole** y **ClusterRoleBinding:** lo mismo, sin espacio propio.

Lo que decide **dónde** vale un permiso es la atadura:

| Atadura | Rol que nombra | Dónde vale |
| --- | --- | --- |
| RoleBinding | Role | En el espacio de la atadura |
| RoleBinding | ClusterRole | **También solo en el espacio de la atadura** |
| ClusterRoleBinding | ClusterRole | En todos los espacios |

## Acá los permisos solo se suman

En la clase 2 de este tramo, un `Deny` que coincidía ganaba siempre. **En RBAC no hay reglas que prohíban.** Lo que ningún rol da se rechaza, y alcanza con que un rol lo dé. Un rol llamado «solo-lectura» no le saca nada a nadie: suma leer. Para achicar un acceso hay que encontrar todas las ataduras de esa cuenta y sacar la que sobra.

## Un caso resuelto

**Caso ficticio.** Un taller de vitrales tiene el espacio `vitrales`, con el secreto `clave-planos`. La cuenta `pintura` tiene un solo rol: `get`, `list` y `create` sobre `pods`, y `get` sobre `pods/log`, el registro de lo que un Pod escribe. Alguien dice: «No puede leer secretos, así que la clave está a salvo».

1. **¿La API le acepta leer el secreto?** No. Ningún rol le da `get` sobre `secrets`.
2. **¿Qué puede crear?** Pods en `vitrales`, con el contenido que quiera.
3. **¿Qué puede tener un Pod?** Un secreto de su mismo espacio, **montado** como un archivo. Quien crea el Pod no necesita permiso para leer ese secreto.
4. **Entonces:** `pintura` crea un Pod que monta `clave-planos` y lo escribe en el registro. Después lee el registro. **Llega a la clave.**

Hay un segundo camino. Cada Pod corre con una cuenta de servicio, y quien lo crea elige cuál, entre las del mismo espacio. El programa de adentro pide con los permisos de **esa** cuenta. Si en `vitrales` hay una cuenta que puede leer algo en otro espacio, `pintura` también llega hasta ahí.

Por eso hay dos preguntas distintas, y conviene escribirlas separadas:

- **¿La API le acepta este pedido?** Se contesta mirando roles y ataduras.
- **¿Hasta dónde puede llegar?** Se contesta siguiendo lo que puede crear.

## Otro permiso que dice menos de lo que da

`list` sobre `secrets` parece «ver los nombres». No: la respuesta trae también el contenido. Lo mismo pasa con `watch`, que avisa cada cambio.

## Qué se cambia

Sacarle `create` a `pintura` corta su trabajo. Lo que se cambia es **qué hay al lado**. La documentación dice que los límites adentro de un mismo espacio son débiles, y recomienda espacios distintos para lo que pide distinta confianza. El secreto y la cuenta que lo usa se van a otro espacio, donde `pintura` no crea nada.

## Uno para completar

**Caso ficticio.** En el mismo taller, `soldadura` tiene en `vitrales` un solo rol: `list` sobre `secrets`, «para controlar que no falte ninguno». No crea Pods.

Completá en tu hoja:

- Si pide `get` de `clave-planos`, la API…
- El contenido de `clave-planos`…, porque la respuesta a `list`…
- Si se manda la cuenta que usa `clave-planos` a otro espacio y el secreto se queda, `soldadura`…

Para comparar: la rechaza, porque ningún rol le da `get`. Lo conoce igual, porque `list` trae el contenido. Y sigue igual: lo que hay que mudar es el secreto.

> **Fuentes:** los roles, las ataduras y que los permisos solo se suman, adaptado de [Using RBAC Authorization](https://kubernetes.io/docs/reference/access-authn-authz/rbac/); qué da crear un Pod, qué muestra `list` y para qué separar espacios, de [Role Based Access Control Good Practices](https://kubernetes.io/docs/concepts/security/rbac-good-practices/); que quien crea un Pod puede leer los secretos de su espacio, de [Secrets](https://kubernetes.io/docs/concepts/configuration/secret/). Son de The Kubernetes Authors, en inglés, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción, resumen y ejemplos propios. El taller es inventado.
