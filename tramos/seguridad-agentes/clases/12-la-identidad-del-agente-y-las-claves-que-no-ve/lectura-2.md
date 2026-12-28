# Una credencial para cada puerta

## La misma clave en dos puertas

Vuelve la orquesta, un caso ficticio. La clave de Bea se había emitido para el archivo de partituras. El programa la llevó también al servicio de cuotas, y cuotas la aceptó: miró que existiera y nada más.

Con eso, quien consiga la clave en el archivo, donde se prestan papeles, puede anotar cobros en el otro servicio.

Un token se emite **para un destinatario** (*audience*). Cada servicio tiene que hacer dos preguntas:

1. ¿Este token existe y todavía vale?
2. **¿Se emitió para mí?**

La segunda la puede contestar solo el servicio que lo recibe, cada vez que lo recibe.

## Pasar el token de largo

MCP, un protocolo para ofrecerle herramientas a un agente, le pone nombre a esta falla: ***token passthrough***. Es un servidor que acepta un token sin comprobar que se haya emitido para él, y se lo pasa tal cual al servicio que sigue. Su documentación lo prohíbe, y da dos razones que sirven fuera de MCP:

- **Se saltean controles.** Los límites y las validaciones suelen depender de para quién es el token.
- **El registro deja de servir.** El servicio de atrás ve una identidad que no es la de quien le habla.

El intermediario evita las dos cosas si guarda **una credencial por servicio**, emitida a nombre del agente:

| Servicio | Credencial | A nombre de |
| --- | --- | --- |
| partituras | `t-81…` | agente-orquesta |
| cuotas | `t-c4…` | agente-orquesta |

Si se filtra la de partituras, con ella se entra a partituras. A cuotas, no.

El principio 04 del NIST pide algo más: que los permisos sean **cortos**, para un destinatario y fáciles de retirar, en vez de una clave fija que sirve para siempre. En el laboratorio de hoy los tokens no vencen, para no sumar otra pieza. En un sistema de verdad, tienen que vencer.

## Los errores también hablan

El intermediario llama a cuotas y algo sale mal. El servicio contesta:

```text
cuotas: no hay un músico 212 (token recibido: t-c4…)
```

Si el intermediario le pasa ese texto al modelo, la credencial vuelve a la charla por la puerta de atrás. Y si lo anota, queda en el registro.

Al modelo le va un error propio, corto: «no existe». Pierde algo de detalle. El detalle queda para quien mantiene el sistema, en un lugar aparte y también sin la credencial.

## Un caso para completar

Nico le pide al agente que preste la partitura 90. El modelo pide `prestar_partitura(numero=90)`. Se permite, y el archivo contesta: `la 90 ya está prestada (token recibido: t-81…)`. Completá en tu hoja:

```text
credencial que agrega el intermediario: ______
lo que lee el modelo:                   ______
los dos nombres que van al registro:    ______ y ______
```

Lo comparás al empezar la próxima lectura.

> **Fuentes:** la definición de *token passthrough* y sus riesgos se resumen de «Token Passthrough», en [Security Best Practices](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices), de Model Context Protocol, en inglés, solo enlace. Lo de los permisos cortos y para un destinatario está adaptado del principio 04 de [Design Tenets for Agent Identity Management Systems](https://www.nist.gov/blogs/cybersecurity-insights/design-tenets-agent-identity-management-systems), del NIST, en inglés, dominio público en Estados Unidos. Cambios: resumen con palabras propias. Los casos y las tablas son propios.
