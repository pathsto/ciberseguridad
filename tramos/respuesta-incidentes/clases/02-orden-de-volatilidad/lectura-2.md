# En qué orden (8 min)

Hay dos guías conocidas para ordenar lo que se junta, y no dicen lo mismo.

| | RFC 3227, §2.1 (2002) | SP 800-86 del NIST, §5.2.1.3 (2006) |
| --- | --- | --- |
| 1 | Registros internos y caché de la CPU | **Conexiones de red** |
| 2 | Tablas de red, **lista de procesos**, estadísticas del kernel y **memoria** | Sesiones abiertas |
| 3 | Archivos temporales | **Contenido de la memoria** |
| 4 | Disco | **Procesos que corren** |
| 5 | Registros guardados en otro equipo | Archivos abiertos |
| 6 | Cómo está armada la red | Configuración de red |
| 7 | Copias archivadas | Hora del equipo |

Las dos son viejas. Cambiaron los programas, pero no la idea.

## Por qué no coinciden

**Ordenan cosas distintas.** El RFC va desde la CPU hasta las copias archivadas, y aclara que su lista es un ejemplo. El NIST ordena solo lo volátil: el disco viene después, aparte.

**Y usan otro criterio adentro de la memoria.** El RFC pone la lista de procesos y la memoria en el mismo renglón: las dos se van al apagar. El NIST separa las conexiones y las pone primeras. Su motivo es que una conexión puede vencer o cortarse, y que quién está conectado cambia de un momento a otro.

Son dos relojes distintos:

- **Qué se pierde si se apaga.** Conexiones, procesos y memoria empatan.
- **Qué puede irse solo mientras mirás.** Ahí no empatan. La memoria sigue ahí mientras el equipo esté encendido, aunque vaya cambiando. Una conexión la puede cerrar el otro lado en cualquier segundo.

Hay otro motivo práctico: copiar toda la memoria lleva mucho más que listar las conexiones. Si empezás por lo largo, lo corto quizás ya no esté.

## Una regla que sirve para las dos

1. Primero, **lo que puede irse solo**: conexiones, procesos y lo que depende de ellos. Un programa borrado depende de su proceso: si termina, `/proc/PID/exe` ya no está.
2. Después, **lo demás que se pierde al reiniciar**: un `/tmp` que no sobrevive, o un registro que está en memoria.
3. Al final, **lo que sobrevive**: el disco y los registros guardados.

Adentro de cada grupo manda tu pregunta. Si querés saber con quién habla el equipo, empezás por las conexiones. Por eso dos personas pueden usar órdenes distintos y los dos estar bien, si cada una dice por qué.

La lista no reemplaza mirar el caso. Si sabés que un proceso termina solo en un minuto y que la conexión lleva tres días abierta, el proceso va antes.

## Juntar poco también es una decisión

El NIST dice que lo que conviene juntar depende de qué se necesita saber y que, ante la duda, conviene juntar todo lo volátil que se pueda. Pero cada comando tarda y toca el equipo. En la práctica vas a tener un máximo de seis.

¿Y si el daño sigue mientras juntás? A veces hay que cortar antes, sabiendo qué se pierde. El NIST recomienda tener escrito de antemano con qué criterio se decide, porque hay que decidir rápido.

## Para completar

**Caso ficticio.** En un club de ajedrez hay un equipo sospechoso, encendido.

| Rastro | Lugar | Por qué |
| --- | --- | --- |
| La lista de conexiones, con una dirección que nadie conoce | 1.º | El otro lado puede cerrarla cuando quiera |
| Un programa borrado que sigue corriendo | 2.º | Se lee mientras el proceso viva |
| El registro de ingresos, que en el momento se copia también a otra computadora | 3.º | … |

Completá el último motivo en tu hoja, en una frase. La respuesta está al final de la solución de la práctica.

> **Fuente:** las conexiones primero y su motivo, que lo que se junta depende de la necesidad y decidir con criterios escritos antes, de los §§5.2.1 y 5.2.1.3 de la [SP 800-86](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf) del NIST, dominio público en Estados Unidos. Cambios: traducción y paráfrasis. **Solo enlace:** el orden de la segunda columna, del §2.1 del [RFC 3227](https://www.rfc-editor.org/rfc/rfc3227), de Brezinski y Killalea. Los dos relojes, la regla en tres pasos y el club son propios.
