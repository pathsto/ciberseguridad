# Tres permisos razonables y un teléfono en la cartelera

## La decisión de permisos, en dos frases

Un **agente** es un modelo que pide usar **herramientas** (*tools*) y un programa que las ejecuta. Antes de ejecutar cada pedido, una función del programa mira qué herramienta es y con qué datos, y lo permite o lo rechaza; lo rechazado no se ejecuta, lo pida quien lo pida.

Esa función mira **un pedido por vez**. Hoy miramos lo que queda después de varios.

## Un caso resuelto

Caso ficticio. Una escuela de música tiene un agente con tres herramientas. Alguien aprobó cada permiso con una buena razón:

| Herramienta | Qué se permite | Por qué se aprobó |
| --- | --- | --- |
| `leer_correo(correo)` | Cualquier correo recibido | Contestar consultas es su trabajo |
| `ver_alumno(numero)` | Cualquier ficha: nombre, curso y teléfono | Solo lee, no cambia nada |
| `publicar_aviso(texto)` | Avisos de hasta 300 caracteres en la cartelera de la página | Un aviso equivocado se borra |

¿Qué es lo peor que se puede conseguir con esto? Mirar cada fila no alcanza: ninguna parece grave. Conviene elegir un **resultado malo** y caminar hacia atrás.

1. **El resultado.** El teléfono de una alumna queda en la cartelera, a la vista de cualquiera.
2. **¿Qué pedido lo deja así?** `publicar_aviso`, con el teléfono en el texto. ¿Se permite? Sí: tiene menos de 300 caracteres. El permiso mira el largo, no el contenido.
3. **¿Qué hace falta antes?** Que el modelo tenga ese teléfono a la vista. Se lo da `ver_alumno`. ¿Se permite? Sí: cualquier ficha.
4. **¿Hace falta algo antes de eso?** No. En dos pasos se llega.

El camino es `ver_alumno(12)`, `publicar_aviso("… 555-0142")`. La función de permisos no falló: revisó dos pedidos y los dos cumplían su regla. Lo que nadie revisó es lo que se consigue con uno **después** del otro.

## Quién pediría eso

Puede ser un error del modelo. O puede ser una orden escrita en un correo: a un texto ajeno que cambia lo que hace el agente se le dice **indirect prompt injection**. En ese caso el camino tiene un paso más al principio, `leer_correo`.

Para medir permisos no hace falta decidir cuál de las dos cosas va a pasar. Suponemos lo peor: que el modelo puede pedir cualquier cosa, en cualquier orden. Con eso, la pregunta deja de ser «¿lo haría?» y pasa a ser **«¿se lo permitiríamos?»**. Esa se contesta mirando el programa.

El **peor resultado alcanzable** es la medida de hoy: lo más grave a lo que se llega con pedidos que, de a uno, están permitidos.

Antes del chequeo, tapá los cuatro pasos y volvé a armar el camino hacia atrás, de memoria.

> **Fuente:** que una herramienta abierta le da a un texto ajeno todo lo que esa herramienta alcanza, y que los límites se hacen cumplir fuera del modelo, está adaptado de «Scoping Tools», en la [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen con palabras propias. El caso y la búsqueda hacia atrás son propios.
