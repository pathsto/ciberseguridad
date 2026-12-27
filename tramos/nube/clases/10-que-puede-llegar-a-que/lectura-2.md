# Qué regla decide (8 min)

Una red real tiene muchas reglas, y varias pueden hablar de la misma conexión. Hay que saber cuál decide.

## Las partes de una regla

| Parte | Qué dice |
| --- | --- |
| **Sentido** | De **entrada** o de **salida**, mirado desde la máquina. Una regla es de un solo sentido |
| **A quién se aplica** | Todas las máquinas, un grupo o una identidad |
| **La otra punta** | Un rango de direcciones, un grupo o una identidad |
| **Puertos** | Uno, varios o todos |
| **Acción** | Permitir o rechazar |
| **Prioridad** | Un número. **El más chico va primero** |

Entre dos máquinas tuyas se miran las dos puntas: la salida de la que empieza y la entrada de la que recibe. Las respuestas no necesitan otra regla.

## Cómo se elige

1. Juntá las reglas de ese sentido que hablan de esa máquina, esa otra punta y ese puerto.
2. Decide la de **número más chico**. No importa cuál es más específica.
3. Si empatan, gana la que rechaza.
4. Si no hay ninguna, vale lo que pasa **por defecto**.

Estos pasos son los de las reglas de Google Cloud. Ahí, por defecto, a una máquina se le rechaza la entrada y se le permite la salida.

**Cada proveedor tiene lo suyo.** En los *security groups* de AWS, las reglas solo permiten: no hay una para rechazar. Antes de leer una red, averiguá las dos cosas: cómo se elige y qué pasa si nadie habla.

## Direcciones o identidades

Una regla puede nombrar un rango: «entra `10.50.1.0/24`». También puede nombrar la **identidad** con la que corre una máquina, la misma que usa para pedirle cosas al proveedor. En Google se llama *service account*, cuenta de servicio.

Si la regla dice «a `cuentas` llega la identidad `amarras`», una máquina nueva con esa identidad también tiene permiso para entrar, aunque tenga otra dirección. Nadie tocó la regla. Es cómodo, y también una puerta: quien pueda ponerle esa identidad a una máquina consigue ese acceso. Ese permiso no está en las reglas de red. Está en las políticas de acceso.

Un **grupo** es una etiqueta que se le pone a la máquina. En Google la puede cambiar cualquiera que pueda editar la máquina; para usar una cuenta de servicio hace falta, además, un permiso sobre esa cuenta.

## La regla que no hace nada

**Caso ficticio.** En un molino, la máquina `balanza` tiene estas reglas de entrada para el puerto 22, el de administración. La oficina sale a internet por `203.0.113.70`:

| Regla | Prioridad | Acción | Desde |
| --- | --- | --- | --- |
| m-1 | 700 | rechazar | `0.0.0.0/0` |
| m-2 | 1000 | permitir | `203.0.113.70/32` |

Alguien de la oficina prueba y no entra. m-2 está bien escrita, lo nombra y no decide nunca: todo lo que alcanza ya lo decidió m-1. Completá vos: ¿qué cambiarías para que entre la oficina y nadie más? Escribilo antes de seguir.

Hay una salida tentadora: agregar m-3, con prioridad 100, que permita desde `0.0.0.0/0`, «por hoy». La oficina entra. También, todo internet.

Cuando borres una regla así, un cuidado: en Google, el cambio vale para las conexiones nuevas. **Las que ya estaban abiertas siguen.**

> **Fuentes:** las partes de una regla, la prioridad, el empate, las identidades, las etiquetas y las conexiones que siguen, de [VPC firewall rules](https://docs.cloud.google.com/firewall/docs/firewalls); lo que pasa por defecto, de [Firewall policy rule evaluation order](https://docs.cloud.google.com/firewall/docs/firewall-policies-rule-eval-order). Son de Google Cloud, en inglés, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: resumen, traducción y ejemplos propios. Que las reglas de AWS solo permiten, de [Security group rules](https://docs.aws.amazon.com/vpc/latest/userguide/security-group-rules.html), de Amazon Web Services, en inglés y solo enlazada. El molino es inventado.
