# ¿Limpiar o reinstalar? (8 min)

Encontraste lo que quedó. ¿Lo sacás y seguís con el mismo equipo, o lo instalás de nuevo? Se decide con dos preguntas.

## 1. ¿Qué pudo cambiar quien entró?

No qué cambió: qué **pudo**. Depende de los permisos que tuvo.

- **Con una cuenta común,** puede escribir en unas pocas carpetas. Se pueden revisar todas.
- **Con permisos de `root`,** la cuenta que puede todo en un Linux, pudo tocar cualquier cosa: los programas del sistema, los registros y hasta los comandos con los que lo estás mirando.

El manual de Debian es claro: si obtuvieron permisos de administrador, prácticamente no hay otra forma de estar seguro de que se sacó todo que reinstalar. Y como regla general recomienda no volver a poner en línea un servidor comprometido sin reinstalarlo.

## 2. ¿Qué no se pudo revisar?

Toda comparación tiene un borde. Una referencia de `/etc` no dice nada de `/usr/bin`. Si apagaste el equipo, lo que había en su memoria ya no está. Eso se escribe, con su nombre:

> Se comparó `/etc` y `/home`. No se miraron los programas del sistema ni el arranque.

«No encontré nada más» y «no hay nada más» son frases distintas. La segunda no la puede decir quien no miró todo.

## Cómo se combinan

| Qué permisos tuvo | Qué quedó sin revisar | Qué conviene |
| --- | --- | --- |
| `root`, o no se sabe | Casi siempre algo | Reinstalar |
| Una cuenta común | Algo donde esa cuenta podía escribir | Revisarlo, o reinstalar |
| Una cuenta común | Nada de lo que esa cuenta podía escribir | Limpiar puede alcanzar. Reinstalar sigue siendo lo más prudente |

El tercer renglón es más débil de lo que parece: supone que quien entró no consiguió más permisos. Hace falta algo que lo apoye, como un registro guardado en otro equipo.

## Reinstalar tampoco alcanza solo

**Caso ficticio.** En una sala de ensayo entraron a `consola` con una clave vieja que abría `root`. Tamara instala Debian de nuevo y le pone todas las actualizaciones. Después copia la configuración que tenía `consola`, para no escribirla otra vez.

En esa configuración estaban la clave vieja y una tarea que nadie reconoce. **El equipo es nuevo, y las dos formas de entrar volvieron con la configuración.**

Lo que se pone encima del equipo nuevo tiene que salir de un lugar conocido:

1. El sistema y los programas, del medio de instalación, con las actualizaciones al día.
2. La configuración, de la referencia, más los cambios que la lista de trabajos explica.
3. Sin la entrada: la clave vieja no va.
4. Los datos, de una copia anterior al daño. Es la próxima lectura.

El manual pide lo mismo de otra manera: idealmente se restauran solo los datos, y nunca desde una copia posterior al ataque.

## Para completar

**Caso ficticio.** Tres equipos de un centro vecinal. ¿Qué conviene en cada uno, y por qué?

| Equipo | Qué permisos tuvo quien entró | Qué se revisó | Qué conviene y por qué |
| --- | --- | --- | --- |
| `biblioteca` | `root`, media hora | `/etc` y `/home`, contra la referencia | Reinstalar: pudo tocar los programas, y nadie los miró |
| `cocina` | La cuenta `turnos`, que escribe solo en su carpeta. Los registros, guardados en otro equipo, no muestran otra cosa | Esa carpeta, entera, contra la referencia | Limpiar puede alcanzar: se miró todo lo que esa cuenta podía cambiar |
| `sonido` | La cuenta `sonido`, que puede usar `sudo` para todo | Su carpeta, entera, contra la referencia | … |

Completá la que falta en tu hoja. La respuesta está al final de la solución de la práctica.

> **Fuente:** que con permisos de administrador casi no hay otra forma segura que reinstalar, que hay que aplicar las actualizaciones, y que conviene restaurar solo datos y no desde copias posteriores, del §14.7.4 de [El manual del Administrador de Debian](https://debian-handbook.info/browse/es-ES/stable/sect.dealing-with-compromised-machine.html), de Raphaël Hertzog y Roland Mas, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.es). Cambios: paráfrasis. La tabla, el caso de limpiar y los ejemplos son propios: el manual recomienda siempre reinstalar.
