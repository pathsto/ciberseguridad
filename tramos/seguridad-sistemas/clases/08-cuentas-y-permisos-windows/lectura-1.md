# Una cuenta es un número y una lista decide (8 min)

En Linux, un archivo tiene una cuenta dueña, un grupo y nueve letras de permisos. Windows guarda otra cosa: una **lista** de entradas, que puede ser corta o larga. Para saber si un programa puede abrir un archivo hacen falta dos datos: quién lo pide y qué dice esa lista.

## Quién lo pide: el token

Cuando alguien entra, Windows arma un **token** de acceso: un objeto que dice con qué cuenta y con qué grupos se actúa. Cada programa que esa persona abre recibe una copia. Si después la suman a un grupo, el token ya armado no cambia: el grupo aparece cuando vuelve a entrar.

Adentro no hay nombres. Hay **SID** (*security identifier*), un identificador que Windows le pone a cada cuenta y a cada grupo:

| Cuenta o grupo | SID |
| --- | --- |
| `FUELLE\ramiro` | `S-1-5-21-1111111111-2222222222-3333333333-1002` |
| `BUILTIN\Users` | `S-1-5-32-545` |
| `BUILTIN\Administrators` | `S-1-5-32-544` |
| `Everyone` | `S-1-1-0` |

En la primera fila, `FUELLE` es el nombre de la computadora, los tres números largos son de esa máquina y el último, 1002, es el de la cuenta. Las otras tres son iguales en todas las máquinas con Windows. Uno en español las llama Usuarios, Administradores y Todos, con el mismo SID.

La lista de un archivo también guarda SID. Por eso cambiarle el nombre a una cuenta no le saca nada. En cambio, si se borra y se crea otra con el mismo nombre, la nueva recibe un SID nuevo: para Windows es otra.

> **Fuente:** adaptado de [Access tokens](https://learn.microsoft.com/en-us/windows/win32/secauthz/access-tokens) y [Security identifiers](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-security-identifiers), de Microsoft, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: resumen en español y ejemplos propios. Los SID de `FUELLE` están inventados.

## Qué dice la lista

La lista se llama **DACL** (*discretionary access control list*) y cada renglón es una **entrada** (ACE, *access control entry*). Una entrada dice tres cosas: si permite o niega, a qué SID y qué permisos.

El comando `icacls` la muestra. Caso ficticio: un taller que restaura bandoneones. Este es un listado de ejemplo, escrito para la clase con la forma que usa la herramienta. Los números de la izquierda los agregamos nosotros:

```text
C:\Taller> icacls afinaciones.txt
1  afinaciones.txt FUELLE\Aprendices:(DENY)(WD,AD)
2                  FUELLE\Taller:(M)
3                  BUILTIN\Administrators:(F)
```

Sin `(DENY)`, la entrada permite. Las letras son los permisos:

| Letras | Qué permiten en un archivo |
| --- | --- |
| `RD` | Leer el contenido |
| `WD`, `AD` | Escribir y agregar al final: juntos, cambiar el contenido |
| `R` | Leer. Incluye `RD` |
| `M` | Leer, ejecutar, cambiar y borrar. Incluye `RD`, `WD` y `AD` |
| `F` | Todo, también cambiar la lista |

`R`, `M` y `F` traen además permisos que la clase no cuenta, como leer la fecha del archivo.

## Un caso resuelto

Ramiro es aprendiz. Su token tiene su propio SID y los de `Everyone`, `Users`, `Taller` y `Aprendices`. El sistema recorre la lista **desde la primera entrada**.

**Quiere leer.** El programa pide `RD`.

1. La entrada 1 es para `Aprendices`, que está en el token. Niega `WD` y `AD`. Nadie pidió eso: se sigue.
2. La entrada 2 es para `Taller`, que está en el token. Da `M`, que incluye `RD`. No falta nada: **permitido por la entrada 2**. La 3 ni se mira.

**Quiere cambiarlo.** El programa pide `WD` y `AD`.

1. La entrada 1 niega justo lo que pide: **negado por la entrada 1**. No importa que la 2 lo permita, porque no se llega.

Una negación no cierra el archivo. Cierra lo que nombra, a quien nombra, si el recorrido llega a ella.

> **Fuente:** la regla, adaptada de [How AccessCheck Works](https://learn.microsoft.com/en-us/windows/win32/secauthz/how-dacls-control-access-to-an-object); las letras, de [icacls](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/icacls). Las dos son de Microsoft, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: resumen en español, caso y listado propios.
