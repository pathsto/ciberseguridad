# Una lista para todos los equipos

## El problema de las copias

Caso ficticio. Una estación de mareas mide la altura del agua en la costa. Tiene ocho computadoras y dos servicios: `planillas`, donde se cargan las mediciones, y `boyas`, que muestra el estado de cada boya. Trabajan Celia, Omar y siete personas más.

En Linux, una cuenta común es un renglón guardado **en ese equipo**. Con ocho computadoras, Celia tiene ocho cuentas y ocho contraseñas que alguien tiene que crear, cambiar y cerrar. Cuando se va, basta con olvidar una.

La salida es decidir la identidad en un solo lugar. Hacen falta dos piezas, que suelen ir juntas y contestan preguntas distintas:

| Pieza | Qué pregunta contesta | En la clase |
| --- | --- | --- |
| **Directorio** (*directory*) | ¿Quién existe, cómo se llama, en qué grupos está? | Una base central que los equipos consultan. El protocolo habitual es **LDAP** |
| **Autenticación central** | ¿Es de verdad esta persona? | **Kerberos**: comprueba la contraseña en un lugar y entrega pruebas que sirven en los demás |

Active Directory, lo que usan muchas redes con Windows, trae las dos. En la práctica vas a armar solo la segunda.

## Qué se gana y qué se arriesga

| Se gana | Se arriesga |
| --- | --- |
| Un alta y una baja valen para todos los equipos | Quien controla ese lugar puede hacerse pasar por cualquiera, en todos |
| Una sola regla de contraseñas y de segundo factor | Una contraseña robada abre más puertas |
| Un registro central de quién pidió entrar y a qué | Si ese lugar no responde, nadie nuevo entra |

Los dos lados salen del mismo hecho. Por eso el equipo central se cuida más que ningún otro: pocas personas lo administran, no hace otras tareas, se copia en otro equipo y se registra lo que pasa en él.

Centralizar tampoco borra lo que quedó afuera. Una cuenta local o una clave de SSH que alguien dejó en un equipo siguen funcionando, porque ese equipo no le pregunta a nadie.

## Un caso resuelto

Celia deja la estación. Omar tiene que dar la baja. ¿Qué hace en cada modelo?

1. **Con ocho cuentas locales.** Va equipo por equipo. En cada uno vence la cuenta: le pone una fecha pasada, y ya no se puede entrar por ningún camino que mire esa fecha. No alcanza con bloquear la contraseña, porque una clave de SSH seguiría entrando.
2. **Con identidad central.** Cambia una sola cuenta. Desde ese momento, el lugar central no le acepta más la contraseña.
3. **Lo que revisa igual.** Si quedaron cuentas locales o claves sueltas: la baja central no las ve.
4. **Lo que todavía no sabe.** Celia entró hoy a las 9. ¿Qué pasa con lo que ya le entregaron a esa hora?

El punto 4 es el centro de la clase. La cuenta vencida tiene el mismo límite: frena los ingresos nuevos y no corta una sesión que ya estaba abierta.

Antes del chequeo, tapá la segunda tabla y decí de memoria una cosa que se gana y su riesgo.

> **Fuente:** que un servidor LDAP permite centralizar las cuentas y los permisos, y que se replica, del §11.7 de [El manual del Administrador de Debian](https://debian-handbook.info/browse/es-ES/stable/sect.ldap-directory.html), de Raphaël Hertzog y Roland Mas, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.es). Cambios: resumen con palabras propias. Que los servidores de Kerberos guardan una base de personas y servicios con sus claves y van en equipos físicamente seguros, y que quien roba una clave puede hacerse pasar por su dueño, de los §§1.1 y 1.6 del [RFC 4120](https://www.rfc-editor.org/rfc/rfc4120.html). Que Active Directory guarda las cuentas y hace también de servidor de Kerberos, de [Microsoft Learn](https://learn.microsoft.com/en-us/windows-server/security/kerberos/kerberos-authentication-overview). Estos dos solo se enlazan. El caso y la tabla de riesgos son propios.
