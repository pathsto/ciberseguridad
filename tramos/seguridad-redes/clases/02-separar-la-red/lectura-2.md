# Separar sin cortar el trabajo

## Empezar por las tareas

La red más segura del taller sería una donde nadie habla con nadie. Tampoco serviría para afinar un piano. Por eso se empieza por lo que tiene que seguir andando. Hace falta un **inventario**, la lista de equipos con su uso y su dueño, y las tareas escritas como flechas:

- `agente -> agenda 443`: proponer turnos.
- `mostrador -> agenda 443`: ver los turnos.
- `mostrador -> facturas 443`: cobrar.

Con eso se arman las **zonas**, que son grupos de equipos con un control en el borde. En esta clase cada zona es una subred, y el control son las reglas del router.

1. **Separá** los equipos que no comparten ninguna tarea.
2. **Permití** solo las flechas de la lista, con su puerto.
3. **Repetí la cuenta** desde el equipo que te preocupa.
4. **Comprobá las tareas**, una por una. Si una se cortó, el plan no sirve, aunque la cuenta dé bien.

`agenda` y `facturas` compartían subred sin necesitarse. `agente` y `mostrador`, también. Con cada uno en su zona y esas tres reglas, desde `agente` se alcanza solo `agenda`. De tres equipos pasamos a uno, y las tres tareas siguen.

Más abajo no se puede: el agente necesita la agenda. Lo que queda al alcance por una tarea se cuida de otra manera, por ejemplo con una cuenta que lea y proponga turnos y no pueda borrarlos.

## Quién abre la conexión

El taller agrega un equipo, `copias`, que guarda cada noche una copia de seguridad de la agenda. Está en su propia zona. La copia se puede hacer de dos maneras:

| | Quién abre la conexión | Regla | Desde `agente` se alcanza |
| --- | --- | --- | --- |
| A | `agenda` manda la copia | `agenda -> copias 22` | `agenda` y, pasando por ella, `copias` |
| B | `copias` la va a buscar | `copias -> agenda 22` | `agenda` |

Los datos viajan en el mismo sentido en las dos: de `agenda` a `copias`. Lo que cambia es quién empieza. En la A, quien tome la agenda tiene un camino abierto hasta las copias, justo lo que ibas a necesitar para recuperarla. Haber puesto `copias` en otra zona no alcanzó: la regla vuelve a unirlas.

**Completá una razón.** Terminá la frase en tu hoja: «En la B, quien tome `agenda` no puede empezar una conexión con `copias`, porque…».

## Lo que cuesta ir a buscarla

La B no es gratis:

- **`copias` pasa a ser un equipo más delicado.** Puede abrir una conexión con cada servidor que copia. Quien la tome llega a todos. Hay que cuidar quién la alcanza a ella.
- **Trae lo que encuentra.** Si alguien arruinó la agenda a la tarde, esa noche `copias` va a buscar la agenda arruinada. Por eso se guardan varias versiones, y la nueva no pisa a la anterior.
- **Lee lo que le manda un equipo que pudo caer.** No recibir conexiones le saca un camino a quien ataca. No vuelve imposible una falla en el programa que copia.

## No todo pesa igual

La cuenta da un número y también una lista. Mirá los dos. Alcanzar a tres computadoras de mostrador puede importar menos que alcanzar a una sola que guarda las copias. Antes de comparar dos planes, escribí qué equipo no se tiene que alcanzar.

> **Fuente:** separar los sistemas que no necesitan comunicarse, y no confiar de entrada en lo que viene de adentro, del punto 6 de [Preventing Lateral Movement](https://www.ncsc.gov.uk/guidance/preventing-lateral-movement), del National Cyber Security Centre del Reino Unido, [OGL v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Que cada acceso se da con el menor permiso que la tarea necesita, del §2.1, punto 3, de la [SP 800-207](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-207.pdf), del NIST, de dominio público en Estados Unidos. Cambios: paráfrasis en español. El caso, los cuatro pasos y la comparación de las dos copias son propios.
