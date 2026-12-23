# Quién le pregunta a quién

## Un nombre no lleva a ningún lado

Caso ficticio. La cooperativa de bicicletas atiende los turnos en `turnos.bicis.test`. Cuando alguien abre esa página, su computadora no puede mandar un paquete a un nombre: necesita una dirección IP. Para conseguirla usa el **DNS** (*Domain Name System*), un sistema de servidores que guardan, repartidos, qué dato le corresponde a cada nombre.

Ningún servidor los tiene todos. Por eso hay tres roles, y casi toda falla se entiende mejor si primero se sabe cuál de los tres habló:

- **El programa**, como el navegador, no recorre nada. Le pide la dirección a su sistema, que manda **una** consulta al resolver que tiene configurado. Esa dirección suele llegar con el resto de la configuración de la red.
- **El resolver** (*recursive resolver*) hace el trabajo: pregunta a los servidores que haga falta, arma la respuesta final y la guarda un tiempo.
- **Los servidores con autoridad** (*authoritative servers*) tienen los datos. Cada uno contesta por su parte y no busca nada por nadie.

Las consultas viajan en mensajes UDP o por TCP, al puerto 53. Y un detalle que después confunde: antes de usar el DNS, el sistema puede mirar el archivo `/etc/hosts`. Si el nombre está ahí, no hay consulta.

## Un árbol repartido en zonas

Los nombres se leen de derecha a izquierda. `turnos.bicis.test.` está dentro de `bicis.test.`, que está dentro de `test.`, que está dentro de la **raíz**, el punto del final. Ese punto casi nunca se escribe, pero está.

Una **zona** (*zone*) es la parte del árbol que administra alguien. Sus datos son registros (*resource records*) con cuatro partes que importan acá:

| Nombre | TTL | Tipo | Valor |
| --- | --- | --- | --- |
| `turnos.bicis.test.` | 300 | `A` | `203.0.113.20` |

`A` es una dirección IPv4 y `AAAA`, una IPv6. El TTL lo vas a usar en el bloque que sigue.

## Delegar es decir a quién preguntarle

La zona `test.` no tiene los nombres de la cooperativa. Tiene dos registros que dicen quién los tiene:

```text
bicis.test.      86400  NS  ns.bicis.test.
ns.bicis.test.   86400  A   203.0.113.53
```

El registro **NS** delega: «por `bicis.test.` preguntale a `ns.bicis.test.`». Trae un nombre, no una dirección. Una zona puede poner varios NS, y conviene: si un servidor no contesta, el resolver prueba con otro.

El segundo registro es una **dirección de ayuda** (*glue record*). ¿Por qué hace falta? Porque `ns.bicis.test.` está **adentro** de lo que se delega. Sin esa línea, para saber la dirección del servidor habría que preguntarle al mismo servidor. Si el NS nombrara a uno de afuera, por ejemplo `dns-bicis.test.`, su dirección se podría averiguar aparte.

¿Y si a un servidor le preguntan por un nombre que no está en ninguna de sus zonas? Lo habitual es que **rechace** la consulta (`REFUSED`). No dice que el nombre no exista: dice que no es asunto suyo.

## Un recorrido resuelto

Esta raíz es de prueba, propia de la clase. El resolver arranca sin nada guardado. Lo único que sabe de antemano es la dirección de un servidor raíz: `192.0.2.53`. Busca `turnos.bicis.test`, tipo `A`:

| | El resolver le pregunta a | Contesta | Por qué |
| --- | --- | --- | --- |
| 1 | `192.0.2.53`, la raíz | «No lo sé. De `test.` se ocupa `ns.test.`, en `198.51.100.53`» | Su zona solo tiene esa delegación |
| 2 | `198.51.100.53`, `test.` | «No lo sé. De `bicis.test.` se ocupa `ns.bicis.test.`, en `203.0.113.53`» | Igual, un nivel más abajo |
| 3 | `203.0.113.53`, `bicis.test.` | «`203.0.113.20`, TTL 300» | El registro está en su zona |

Mirá tres cosas:

- **La pregunta fue siempre la misma**, con el nombre entero. Cambió a quién se la hizo. Es la forma más simple: hay resolvers que le muestran a cada servidor solo la parte del nombre que necesita. El recorrido es el mismo.
- **«No lo sé, preguntale a» no es un error.** Es una **derivación** (*referral*), y es la respuesta correcta de un servidor que delegó esa parte.
- **La computadora no hizo ese recorrido.** Mandó una consulta y recibió un resultado. Si algo sale mal en el paso 2, ella solo ve que su resolver no pudo.

Al terminar, el resolver no guarda solo la dirección. Guarda también las dos derivaciones. Si enseguida le piden otro nombre de `bicis.test.`, empieza directo por el paso 3.

> **Fuente:** el árbol, las zonas, los registros y el recorrido de servidor en servidor, del §9.3.1 de [Computer Networks: A Systems Approach](https://book.systemsapproach.org/applications/infrastructure.html), de Larry Peterson y Bruce Davie. La diferencia entre buscar por otro y derivar, y para qué sirven las direcciones de ayuda, de los §§4.2.1 y 4.3.1 de [RFC 1034](https://www.rfc-editor.org/rfc/rfc1034.html), y que el resolver prueba con otro servidor, del §5.3.3 del mismo RFC. Los nombres de cada rol, de [RFC 9499](https://www.rfc-editor.org/rfc/rfc9499.html). El rechazo, del §2.2 de [RFC 9520](https://www.rfc-editor.org/rfc/rfc9520.html). Que un resolver puede mostrar solo una parte del nombre, de la opción `qname-minimization` de la [referencia de BIND](https://bind9.readthedocs.io/en/stable/reference.html). El puerto 53, del §4.2 de [RFC 1035](https://www.rfc-editor.org/rfc/rfc1035.html). `/etc/hosts`, del §5.1.1 de la [Referencia de Debian](https://www.debian.org/doc/manuals/debian-reference/ch05.es.html). Que `.test` está reservado para pruebas, del §6.2 de [RFC 6761](https://www.rfc-editor.org/rfc/rfc6761.html). Todo eso solo se enlaza. El caso, las zonas y las tablas son propios.
