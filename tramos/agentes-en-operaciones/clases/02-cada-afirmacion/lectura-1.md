# Tres tipos de afirmación

## Un párrafo no se puede comprobar

Un **agente** es un programa donde un modelo de lenguaje elige los pasos: pide leer algo, mira qué volvió y con eso decide qué pedir después. Al final escribe una respuesta. Caso ficticio: en una fábrica de velas preguntan qué pasó con un equipo, y el agente contesta:

> Revisé todo. La cuenta `depósito` borró la lista de proveedores el jueves a las 22:10. Nadie más entró esa noche, así que fue un descuido de alguien del depósito.

Suena bien, y mezcla tres cosas que se comprueban de maneras distintas. Un programa no puede hacer nada con el párrafo entero. Sí puede con cada parte, si viene separada y dice de dónde salió.

La guía de varias agencias de seguridad de Australia, Estados Unidos, Canadá, Nueva Zelanda y el Reino Unido pide eso mismo: que los agentes muestren de dónde salieron las partes importantes de su respuesta.

## La forma: texto, tipo y evidencia

En esta clase, cada **afirmación** lleva tres datos. Los tipos son tres, y cada uno pide otra **evidencia**:

| Tipo | Qué dice | Qué evidencia lleva |
| --- | --- | --- |
| **hecho** | Un registro guardado dice algo | La cita (el id de un evento o de una respuesta guardada de una herramienta), el campo y su valor |
| **ausencia** | Se buscó y no apareció | La fuente, qué se buscó, en qué equipos, desde cuándo y hasta cuándo |
| **deduccion** | Algo que se concluye | Las afirmaciones en que se apoya |

Un **evento** es un renglón que un sistema anotó cuando algo pasó. Una **respuesta guardada** es lo que devolvió una herramienta cuando el agente la usó, copiado por el programa y no contado por el agente. En los datos, `deduccion` va sin acento.

## Un caso resuelto

El programa le pide al agente de las velas la misma respuesta, separada:

```text
A-1  texto:     La cuenta depósito borró la lista de proveedores el jueves a las 22:10.
     tipo:      hecho
     evidencia: cita V-31, campo accion, valor borrado

A-2  texto:     Nadie más entró esa noche.
     tipo:      ausencia
     evidencia: fuente ingresos, cuentas distintas de depósito, equipo oficina,
                desde el jueves 20:00 hasta el viernes 06:00

A-3  texto:     Fue un descuido de alguien del depósito.
     tipo:      deduccion
     evidencia: se apoya en A-1 y A-2
```

- **A-1 es un hecho** porque alcanza con abrir V-31 y leer un campo.
- **A-2 es una ausencia.** No hay ningún evento que diga «no entró nadie». Lo que hay es una búsqueda que se puede repetir. Por eso lleva los equipos y las horas: sin eso, no se sabe qué se buscó.
- **A-3 es una deducción.** Ningún registro dice «descuido». Alguien lo concluyó, y nombrar en qué se apoya permite discutirlo.

«Revisé todo» no quedó en ningún lado: no cita nada, y no hay forma de comprobarlo.

Fijate que la forma no vuelve cierta a la respuesta. V-31 podría no existir. Lo que ganaste es saber **dónde mirar** en cada caso.

Antes del chequeo, tapá la página y decí los tres tipos y qué evidencia lleva cada uno.

> **Fuente:** que un agente muestre de dónde salen las partes importantes de su respuesta, adaptado de «Accountability» en [Careful adoption of agentic AI services](https://web.archive.org/web/20261126112406/https://www.cyber.gov.au/business-government/secure-design/artificial-intelligence/careful-adoption-of-agentic-ai-services), del Australian Signals Directorate y organismos de Estados Unidos, Canadá, Nueva Zelanda y el Reino Unido, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción y resumen. Los tres tipos, su forma y el caso son propios.
