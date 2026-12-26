# Lo que queda escrito

## Media página por decisión

El código muestra qué cambiaste. No muestra qué otra cosa pudiste hacer ni qué perdiste. Eso va en un registro de decisión, con cuatro partes:

| Parte | Qué contesta | Ejemplo de la ludoteca |
| --- | --- | --- |
| Opciones | ¿Qué otras había? | Sumar «aprobar» a la lista, o negar lo que no figura |
| Elección | ¿Cuál y por qué? | Las dos: la primera deja trabajar, la segunda cubre el próximo olvido |
| Consecuencia | ¿Qué mejora y qué cuesta? | Quien agregue una acción y no la anote va a ver un 403 |
| Cómo se confirma | ¿Qué prueba lo muestra? | `test_aprobar_solo_equipo`, y las nueve tareas |

Una consecuencia sin nada malo es sospechosa. Casi todo cambio cuesta algo: un paso más, una sesión que se cierra, una costumbre que hay que avisar.

## Cambiar un secreto que ya se vio

Un secreto escrito en un archivo que está en Git tiene dos vidas: la del archivo y la del historial. Si lo borrás del archivo y guardás un commit, el commit anterior lo sigue teniendo.

Lo que resuelve el problema es otra cosa: que **el valor viejo deje de servir**. El orden es crear uno nuevo, hacer que el sistema use el nuevo y comprobar que el viejo ya no abre nada. Reescribir el historial no reemplaza ese paso: no sabés quién tiene una copia de antes.

El nuevo no se guarda en Git. Dos detalles hacen tropezar:

- `.gitignore` solo sirve para archivos que Git todavía no sigue. Si el archivo ya estaba en un commit, Git lo sigue guardando aunque lo anotes ahí.
- Un programa que lee el secreto al arrancar usa el viejo hasta que lo reiniciás.

A veces no se puede cambiar hoy. Entonces el plan dice quién acepta dejarlo y hasta qué fecha.

## Una copia que no se restauró es una promesa

Que exista un archivo en la carpeta de copias demuestra que algo se escribió. Para saber si sirve hay que **restaurarlo**: llevarlo a una carpeta vacía, abrirlo ahí y comparar los datos con los de origen.

Con SQLite hay una trampa. En el modo que usa La Percha, los cambios recientes viven un tiempo en otro archivo, terminado en `-wal`. Si se copia solo el principal, puede faltar lo último que pasó, aunque la copia abra bien y sin quejas. Contar tablas no lo descubre. Comparar filas, sí.

## «Sin comprobar» es una respuesta honesta

Algunas defensas no se pueden probar en tu computadora: una regla de red o una cuenta del sistema piden una máquina virtual. Si no tenés, escribí igual la configuración y anotala **aparte**, con dos datos: qué prueba falta y por qué no la hiciste. No cuenta entre las seis.

Lo que no va es «debería funcionar». Esa frase no dice si alguien lo miró.

## Para llevarte

- Primero la prueba, y verla fallar por el motivo esperado. Después el cambio.
- La defensa va en el lugar por el que pasan todos los caminos.
- Cada defensa muestra los dos lados: lo prohibido falla y lo necesario sigue andando.
- Un secreto que se vio se cambia. Una copia se restaura. Lo que no se probó se dice.

> **Fuente:** las cuatro partes de la decisión, de [ADR Template](https://adr.github.io/madr/decisions/adr-template.html), de Oliver Kopp, Anita Armbruster y Olaf Zimmermann, MIT o CC0 1.0. Revocar, reemplazar y lo que complica reescribir el historial, de §9.2 de [Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). El archivo `-wal` y lo que se pierde sin él, de §4 de [Write-Ahead Logging](https://www.sqlite.org/wal.html), del proyecto SQLite, dominio público. Cambios: resumen, traducción y ejemplos propios.
