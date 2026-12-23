# De dónde sale la lista

## Dos papeles que no dicen lo mismo

Para escribir la lista hay dos fuentes. La **lista de tareas** dice qué hace falta. El **registro** dice qué pasó. Ninguna alcanza sola:

| Está en… | Qué puede ser | Qué se hace |
| --- | --- | --- |
| las dos | algo necesario, con su nombre y su puerto exactos | se permite |
| solo en el registro | un programa que avisa cómo se lo usa, algo que nadie anotó, algo que no debería estar | no se permite; se pregunta |
| solo en las tareas | algo que no tocó hacer en esos días | se permite; cero apariciones no prueba que sobre |

El error más cómodo es copiar a la lista todo lo que aparece en el registro. Así se aprueba lo que haya, incluido lo que querías encontrar.

Cada línea lleva al lado la tarea que la necesita. Si mañana la tarea no está, la línea tampoco.

## Exacto

Un comodín como `*.barnices.example` permite todos los nombres que terminan así. Si el proveedor tiene además un foro donde escribe cualquiera, también entra. Lo mismo con el puerto: permitir `precios.barnices.example` en el 8443 no pide permitirlo en el 443. La guía del NIST pide reglas tan específicas como se pueda, a partir de lo que necesitan las aplicaciones aprobadas.

Lo exacto tiene un costo: si el proveedor cambia un nombre, la tarea se corta y alguien tiene que mirar por qué. Con un registro de rechazos se encuentra rápido. Si los nombres cambian sin aviso y el proveedor no ofrece uno fijo, un comodín puede aceptarse: con el motivo anotado y después de averiguar quién puede crear nombres ahí debajo.

## Por qué no alcanza la dirección

Un router puede filtrar por dirección sin ayuda de un proxy. ¿Para qué complicarse? Mirá tres pedidos del taller de barriletes:

| Día | Nombre | Dirección ese día |
| --- | --- | --- |
| lunes | `telas.example` | `203.0.113.40` |
| miércoles | `telas.example` | `203.0.113.41` |
| miércoles | `encuestas.example` | `203.0.113.40` |

El lunes alguien anota en el filtro «permitir `203.0.113.40`, puerto 443, para bajar el catálogo de telas». El miércoles pasan dos cosas:

- **La dirección cambió.** El catálogo está en otra y el filtro lo corta, sin que la tarea haya cambiado. El dueño de un nombre puede cambiar su dirección cuando quiera, y el DNS está para eso.
- **La dirección se comparte.** `encuestas.example` atiende en la dirección permitida, y el filtro lo deja pasar. Muchos sitios de dueños distintos usan los servidores de una misma empresa.

Falla para los dos lados: corta lo necesario y abre lo que nadie aprobó. Permitir todas las direcciones de esa empresa arregla lo primero y empeora lo segundo.

La dirección sí sirve cuando la controlás vos y no la comparte nadie, como la del proxy y la del DNS del taller.

## El nombre tampoco lo dice todo

El proxy cree en el nombre que le pidieron y se conecta a ese servidor. Lo que se diga adentro del túnel no lo ve. Si ese servidor atiende también otros sitios, el proxy no puede asegurar con cuál habló el programa. La lista de nombres es más precisa que la de direcciones, pero no comprueba qué se hizo del otro lado.

## Para completar: las telas

El taller escribe su lista. La tarea dice: «Los lunes, bajar el catálogo de `telas.example`, puerto 443». Completá la última columna:

| En el registro de la semana | Veces | ¿Va en la lista? |
| --- | --- | --- |
| `telas.example:443` | 1, el lunes | sí: la tarea lo pide |
| `encuestas.example:443` | 1, el miércoles | … |
| `telas.example:8080` | 1, el martes | … |

> **Fuente:** reglas específicas a partir de lo que necesitan las aplicaciones, y un comentario por regla, del §5.2.2 de [SP 800-41](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-41r1.pdf), del NIST, dominio público. Que un mismo servidor puede atender varios nombres, del §7.2 de [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html), y que el proxy reenvía sin interpretar lo que va por el túnel, de su §9.3.6; solo se enlaza. Los casos y las tablas son propios.
