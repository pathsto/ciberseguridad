# Quién mira lo que cambió

Para comparar con tu tabla de la lectura 2: a las 9:05 no escribe la contraseña y habla con el KDC, para pedir el ticket de `planillas`. A las 11:00, ninguna de las dos cosas: usa el que ya tiene. A las 15:00, otra vez al KDC, con el ticket inicial.

## La pregunta que sirve

Dar de baja a alguien es cambiar un dato en un lugar. Para saber si un acceso se corta, hacé dos preguntas:

1. **¿Quién decide en ese momento?** El KDC, el servicio o un programa con una sesión abierta.
2. **¿Mira el dato que cambiaste?** Si no lo mira, sigue decidiendo como antes.

Por ejemplo, con un caso que no es de Kerberos. Un club anula el carnet de una socia en su lista. La portera de la pileta mira la lista: hoy no la deja pasar. El bar mira solo la fecha impresa en el carnet: la atiende hasta fin de mes. La baja está bien hecha y los dos cumplen su regla.

## Las dos fechas de un ticket

Un ticket trae escrito cuándo empieza a valer y cuándo vence. Con el ticket inicial se puede pedir el de un servicio, y ese segundo ticket **no puede vencer después** que el primero. Pedirlo a último momento no estira nada.

Dos detalles que corren esa hora:

- **La tolerancia del reloj.** Como los relojes nunca son iguales, se acepta una diferencia, que suele ser de cinco minutos. MIT Kerberos la usa también al mirar el vencimiento: quien recibe un ticket lo puede aceptar un rato más.
- **La renovación.** Un reino puede entregar tickets que se renuevan sin contraseña, hasta una segunda fecha. Entonces la que cuenta es esa. El reino de la práctica no los entrega.

## Impedir tickets nuevos

En MIT Kerberos, `kadmin.local` administra la base del reino, desde el mismo equipo del KDC. Esta orden marca a una persona:

```text
kadmin.local modify_principal -allow_tix celia
```

`-allow_tix` quiere decir «no permitir tickets». La documentación dice que prohíbe entregar cualquier ticket **para** ese principal. En la práctica vas a medir qué alcanza eso y qué no, en tres casos separados. No lo adivines por el nombre de la opción.

## Si no se puede esperar

A veces la baja es urgente. Hay más de un lugar para cortar, y cada uno tiene su precio:

| Dónde | Qué cambia | A quién alcanza |
| --- | --- | --- |
| La lista del servicio | Sacar a la persona | A ella, en ese servicio, en el próximo pedido |
| La clave del servicio | Cambiarla y **dejar de aceptar la vieja** | A todas las personas con un ticket de ese servicio: tienen que pedir otro |
| La sesión abierta | Cerrarla en el programa | A esa sesión |

La última existe porque muchos programas comprueban el ticket una sola vez, al abrir. Después nadie lo vuelve a mirar, ni siquiera cuando vence.

La medida de fondo se toma antes: tickets que duren lo justo. Más cortos, la baja tarda menos en completarse. A cambio, la gente escribe la contraseña más seguido y una caída del KDC se nota antes.

## Otro KDC puede mirar otra cosa

Lo que midas vale para el KDC de MIT, con esa versión y esa configuración. El de Active Directory puede hacer algo más: si la opción está activada y el ticket inicial pasó cierta edad, vuelve a mirar la cuenta antes de entregar el ticket de un servicio, y si está deshabilitada lo niega. El RFC 4120 también describe una lista de tickets anulados que el KDC puede mirar en cada pedido. Aun con ella, aclara, un ticket de servicio entregado antes sigue valiendo hasta su hora, porque usarlo no pasa por el KDC.

## Para decidir sin ayuda

Caso ficticio. Un club de remo de noche usa un reino como el de la estación. Los tickets duran diez horas y no se renuevan. A Dante le quitaron los tickets nuevos a las 20:00. Había entrado a las 14:00. El programa `muelle` comprueba el ticket en cada pedido y no tiene lista propia. El programa `chat` lo comprueba solo al conectarse, y Dante está conectado.

Antes del chequeo, escribí hasta qué hora puede usar cada uno si nadie hace nada más, y qué harías a las 20:05 si no se pudiera esperar. La lectura no lo resuelve.

## Para llevarte

- Un solo lugar para la identidad hace que una baja valga en todos lados, y que un problema ahí también.
- El servicio comprueba el ticket con su propia clave. No recibe la contraseña y no le pregunta al KDC.
- Para saber qué corta una baja, mirá quién decide y si lee el dato que cambiaste.
- Lo ya entregado dura hasta que vence, salvo que el servicio tenga otra forma de cortarlo.

> **Fuente:** qué hace `-allow_tix`, de la página de [kadmin](https://web.mit.edu/kerberos/krb5-latest/doc/admin/admin_commands/kadmin_local.html); la tolerancia del reloj y su efecto sobre el vencimiento, de [krb5.conf](https://web.mit.edu/kerberos/krb5-latest/doc/admin/conf_files/krb5_conf.html); la renovación, de [Ticket management](https://web.mit.edu/kerberos/krb5-latest/doc/user/tkt_mgmt.html). Las tres, de MIT Kerberos, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.es). Cambios: resumen con palabras propias. Que la comprobación vale solo para el comienzo de la conexión, si el programa no protege lo que sigue, del §1.1 del [RFC 4120](https://www.rfc-editor.org/rfc/rfc4120.html). Que el ticket de un servicio no vence después que el inicial, de su §3.3.3; la lista de tickets anulados, del §3.3.3.1. Lo de Active Directory, de [MS-KILE, §3.3.5.7.1](https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-kile/e19be8b8-9130-40a4-9cd1-92d0cbd46a51). Estos dos solo se enlazan. Los casos son propios.
