**Ayuda permitida:** Documentación. Podés usar tus trabajos anteriores y las lecturas de las clases 10 a 15. Si trabajás con el sistema preparado, no abras la referencia hasta terminar.

# Tu proyecto: el sistema y su diagrama

## Elegí una vía y dibujá (40 min)

El proyecto del tramo es el modelo de amenazas de un sistema cotidiano: diagrama, amenazas con STRIDE, árbol de ataque y controles, con su informe de verificación. Lo cerrás en cuatro partes. Esta es la primera.

**1. Elegí (5 min).** Las dos vías piden lo mismo.

| | **Vía A: tu sistema** | **Vía B: el sistema preparado** |
|---|---|---|
| Para quién | Ya tenés un borrador, o un sistema que conocés bien | No tenés un proyecto avanzado |
| De dónde salen las constancias | De lo que sabés, de lo que te contó quien lo usa y de lo que probaste con permiso | De la tabla de esta página |
| Qué cuidás | Que se pueda mostrar: ficticio, descartable o transformado (segunda lectura) | Nada: es ficticio |

Un sistema del tamaño justo tiene entre seis y diez piezas. Si el tuyo es más grande, elegí una parte y decí cuál dejás afuera. **No pruebes nada en un sistema ajeno**, ni en uno propio si puede afectar a otras personas. Para el modelo alcanza con preguntar y mirar lo que ya usás.

**El sistema preparado sirve para practicar y no cuenta como proyecto aprobado,** porque su referencia está publicada. Si no tenés un sistema propio, elegí después otro para el proyecto: uno ficticio que inventes, o uno que hayas armado para practicar y se pueda descartar.

Si ya tenés terminadas las tres primeras partes de tu proyecto, comprobalas con las tablas de las referencias y seguí con el informe.

Si cambiás de vía a mitad de camino, no perdés nada: las cuatro partes usan los mismos pasos.

**2. Juntá las constancias (10 min).**

- **Vía A.** Escribí entre ocho y quince, numeradas. Cada una dice un solo hecho y de dónde salió: lo vi, me lo contaron o se probó. Las que faltan se escriben como «No consta…».
- **Vía B.** Leé estas dos veces. En la segunda, subrayá quién manda qué a quién.

**Caso ficticio: Cordel Azul.** Es una papelería de barrio. Recibe los paquetes de una empresa de envíos y se los entrega a los vecinos.

| Código | Constancia |
|---|---|
| R1 | La empresa de envíos carga cada paquete en el programa Carga: número, y nombre y correo electrónico de quien lo espera. Entra con la cuenta «envíos», que comparten todos sus choferes. |
| R2 | Carga guarda el paquete en la lista y le agrega un código de retiro de seis cifras. Le manda por correo electrónico a quien lo espera el número y el código. |
| R3 | No consta si la contraseña de «envíos» se cambia cuando un chofer deja la empresa. |
| R4 | En la página Consulta, sin cuenta, cualquiera escribe un número de paquete y ve si llegó y a nombre de quién está. Los números van seguidos. |
| R5 | Para retirar, el vecino dice el código. La empleada lo escribe en el programa Retiros, que le muestra el número y el nombre. Ella entrega el paquete y marca «retirado». No se pide nada más. |
| R6 | Retiros se abre con la cuenta «retiros», que comparten las dos empleadas. De cada entrega quedan el día y la hora. |
| R7 | El lunes se probó: después de tres códigos equivocados seguidos, Retiros no acepta ninguno durante treinta minutos. |
| R8 | El jueves se probó: con la cuenta «envíos», Retiros no abre. |
| R9 | Cada mañana, Retiros imprime una hoja con nombre, número y código de todos los paquetes pendientes, por si falla. El martes falló y se entregaron seis paquetes con la hoja. |
| R10 | La hoja queda todo el día sobre el mostrador, a la vista de quien compra. No consta qué se hace con ella al cierre. |
| R11 | No consta qué hacen las empleadas si alguien dice que perdió el código. |
| R12 | Los paquetes están en un cuarto con llave, y la llave la tienen las empleadas. Durante las últimas dos semanas se miró varias veces por día: estaba cerrado siempre que ninguna empleada buscaba un paquete. |
| R13 | Cada noche, un programa copia la lista en un disco del local. El sábado se recuperó la lista entera desde ese disco, en otra computadora. |
| R14 | La papelería administra los cuatro programas, la lista y el disco, en una computadora del local. No consta dónde se guardan las cuentas. |
| R15 | Lo que viaja por internet hacia Consulta y Carga usa TLS, según la técnica que las mantiene. Nadie lo probó. |

La dueña dice: «Me preocupa que alguien de afuera se lleve un paquete que no es suyo».

**3. Dibujá (20 min).** Antes, anotá cuántas piezas y cuántos flujos esperás. Después hacé, a mano:

- las piezas con su código: E, P y D;
- una flecha por cada par origen → destino, con los datos que lleva;
- los límites de confianza: dónde cambia quién controla y quién puede usar;
- las preguntas abiertas, al lado.

Pasalo a una tabla: flujo, de → a, datos, constancia y qué límite cruza.

**4. Comprobá (5 min).** Elegí el dato que más te preocupa y seguilo hasta cada lugar donde termina. Después recorré las constancias: cada una tiene que estar en el dibujo o al lado.

Escribí las constancias, la tabla, los límites y las preguntas en el campo de resultado. En la vía A, usá la versión que se puede mostrar, también para las constancias. Recién entonces abrí la referencia.

**Para retomar:** guardá la tabla corregida. La próxima parte la recorre pieza por pieza.
