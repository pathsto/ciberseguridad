# Seis maneras de frenar (8 min)

**Contener** es impedir que un incidente crezca. No lo arregla: el programa ajeno, la cuenta robada o el error siguen ahí. Frena el daño mientras se averigua qué pasó.

Hay muchas maneras. Vamos a trabajar con seis, de la que toca menos a la que toca más:

| Medida | Qué se hace |
| --- | --- |
| **Pausar al agente** | Un agente es un programa que usa un modelo de IA para elegir pasos y los ejecuta. En pausa, no da ninguno más |
| **Suspender una cuenta** | Nadie puede entrar con ella y se cierran las sesiones que tenía abiertas |
| **Cortar la salida a la red** | El equipo no puede conectarse a internet, y lo que había conectado se corta. Lo que llega desde afuera y la red de adentro siguen |
| **Aislar el equipo entero** | Se lo desconecta de toda red. Sigue encendido |
| **Apagarlo en orden** | El sistema cierra cada programa, guarda lo pendiente y se apaga |
| **Quitarle la corriente** | Se apaga en el momento, sin cerrar nada |

Los nombres engañan un poco. En algunos sistemas, bloquear el ingreso de una cuenta no cierra lo que ya estaba abierto, y pausar un agente puede borrarle la memoria. Se comprueba antes, un día tranquilo.

## Lo que cuestan en rastros

Un **rastro** es algo que quedó de lo que pasó. Estos cinco no duran lo mismo:

| Rastro | Dónde vive | ¿Sobrevive a un reinicio normal? |
| --- | --- | --- |
| Una conexión abierta | Memoria | No. Además, puede cerrarse sola |
| Un proceso, que es un programa corriendo | Memoria | No |
| Un programa borrado que sigue corriendo | Disco, sin nombre en ninguna carpeta | No |
| Un archivo de `/tmp` | Memoria, en un Debian 13 nuevo | No |
| El registro del sistema | Disco, si existe `/var/log/journal` | Sí |

Con esta tabla ya sabés qué se lleva apagar. Pero una medida puede llevarse un rastro **sin apagar nada**: si cierra algo, deja de verse lo que se veía solo mientras estaba abierto. No siempre es en el momento. En Linux, una conexión cortada puede seguir unos minutos en la lista: mirala apenas cortes, sin contar con que esté.

## Apagar no es una sola cosa

El NIST compara las dos formas:

- **En orden**, el sistema cierra archivos y borra temporales. Eso cuida los datos, pero también puede dar lugar a que un programa dañino borre sus huellas al cerrarse.
- **Quitando la corriente**, no corre nada de eso, y lo temporal que estaba en el disco queda. A cambio, un archivo abierto puede quedar dañado, y lo último que se anotó en el registro puede no haber llegado al disco.

En las dos se pierde todo lo que vivía en la memoria.

## Un caso resuelto

**Caso ficticio.** En una ferretería, alguien usa la cuenta `ventas` para cambiar precios. Olivia piensa en suspenderla y antes contesta seis preguntas:

| Pregunta | Suspender `ventas` |
| --- | --- |
| ¿Qué frena? | Los cambios que se hacen con esa cuenta |
| ¿Qué sigue? | Un programa que esa cuenta haya dejado corriendo, y lo que hagan otras cuentas |
| ¿Qué se pierde? | La sesión abierta: mostraba desde qué dirección la usaban |
| ¿A quién deja sin trabajar? | A los dos vendedores, que comparten `ventas` |
| ¿Quién la autoriza? | El dueño. Quedó escrito el mes pasado |
| ¿Cómo se vuelve atrás? | Con una clave nueva, y habilitando la cuenta |

Olivia mira la tercera fila y anota la dirección antes de suspender. Los precios se corrigen después; la dirección, no.

Antes del chequeo, tapá la tabla y decí las seis preguntas.

> **Fuente:** que contener es impedir que el incidente crezca, de RS.MI-01 en la [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf); apagar en orden o quitar la corriente, del §5.2.2 de la [SP 800-86](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf). Las dos son del NIST, dominio público en Estados Unidos. Cambios: traducción y paráfrasis. **Solo enlace:** `/tmp` en memoria, del §5.1.6 de las [notas de Debian 13](https://www.debian.org/releases/trixie/release-notes/issues.en.html). La lista de seis medidas, las seis preguntas y la ferretería son propias; la tabla de rastros resume la clase 2.
