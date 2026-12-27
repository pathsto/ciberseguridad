# Cambiar sin cortar (8 min)

Ya sabés qué credenciales están expuestas. Cambiarlas parece fácil: una nueva por cada vieja. Dos cosas salen mal seguido: el servicio se para, o la puerta queda abierta igual.

## Una clave o un token: tres pasos

| Paso | Qué pasa |
| --- | --- |
| **Crear** (*create*) | Hay una nueva, y la vieja todavía sirve |
| **Entregar** (*deliver*) | El programa o la persona empieza a usar la nueva. Se prueba que funcione |
| **Anular** (*revoke*) | La puerta deja de aceptar la vieja |

En ese orden, nadie se queda afuera. Mientras las dos sirven, quien copió la vieja también entra: esos minutos son el costo.

Si se **anula primero**, quien entró queda afuera enseguida. También el servicio, hasta que reciba la nueva.

GitHub, donde muchos equipos guardan su código, recomienda priorizar la anulación inmediata cuando el riesgo es alto. Y agrega que, si preocupa cortar el servicio, se puede crear la nueva, hacer que la aplicación la use y **después** anular la vieja. Son dos caminos, y hay que elegir. En la próxima lectura está cómo.

## Una contraseña: un paso, y no alcanza

Al cambiar una contraseña, la vieja deja de servir en el momento. Pero no todo lo que se abrió con ella se cierra.

Cuando entrás a una página, el sitio te da una **sesión** (*session*): una credencial aparte, que el navegador guarda para no pedirte la contraseña a cada rato. En muchos sistemas sigue sirviendo aunque la contraseña cambie. Quien la copió no necesita saber la nueva.

En la documentación de Microsoft Entra ID, el sistema de cuentas de Microsoft, se ve lo mismo: cada aplicación entrega su propia sesión, y el sistema de cuentas no la puede anular directamente. La tiene que cortar la aplicación.

Entonces son dos cosas, **y en este orden**:

1. Cambiar la contraseña.
2. Cerrar todas las sesiones de esa cuenta.

Al revés queda un hueco: con la contraseña vieja todavía viva, quien entró abre otra sesión después del cierre.

Con SSH pasa algo parecido: la clave se comprueba al entrar. Sacarla del servidor no cierra lo que ya estaba abierto con ella.

## Un caso resuelto

**Caso ficticio.** En una veterinaria quedó expuesta la contraseña de Joel para la agenda, y su sesión. Mirá dos órdenes:

| Hora | Orden A | Orden B |
| --- | --- | --- |
| 9:00 | Cierra las sesiones | Cambia la contraseña |
| 9:05 | Quien entró usa la contraseña vieja y abre otra | Quien entró todavía usa la sesión que tenía |
| 9:10 | Cambia la contraseña | Cierra las sesiones |
| 9:15 | **La sesión de las 9:05 sigue abierta** | No le queda nada |

Los dos hicieron las mismas dos cosas.

Antes de cerrar una sesión, mirá si el sistema muestra desde qué dirección se usa, y anotala. Lleva segundos y después puede no estar.

## Para completar

**Caso ficticio.** Una casa de té tiene tres credenciales expuestas:

| Credencial | Qué hago | Por qué así |
| --- | --- | --- |
| La clave con la que un programa manda los pedidos al proveedor, todo el día | Crear, entregar, anular | El programa no para |
| La contraseña de Selva para la página, con sesiones abiertas | Cambiarla y después cerrar las sesiones | … |
| La clave de un programa que ya nadie usa | Anularla | No hay a quién darle una nueva |

Completá el motivo que falta en tu hoja, en una frase. La respuesta está al final de la solución de la práctica.

> **Fuente:** anular enseguida lo que tiene riesgo alto, y crear la nueva antes si preocupa el corte, del paso 3 de [Remediating a leaked secret in your repository](https://docs.github.com/en/code-security/tutorials/remediate-leaked-secrets/remediating-a-leaked-secret), de GitHub; probar los servicios con la nueva, del paso 5. Que la sesión de una aplicación la corta la aplicación, de «Session tokens», en [Revoke user access in Microsoft Entra ID](https://learn.microsoft.com/en-us/entra/identity/users/users-revoke-access), de Microsoft. Los dos, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: paráfrasis en español. Los dos órdenes, la veterinaria y la casa de té son propios.
