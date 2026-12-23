# Achicar lo que alcanza y probar los dos lados

## Lo que la cuenta no resuelve

Con cuenta propia, `turnos` todavía puede leer cualquier archivo que esté abierto a todas las cuentas y escribir en las carpetas compartidas. Los permisos de esos archivos son de otras personas, y pueden estar mal puestos.

La unidad puede achicar **lo que ve el servicio**, sin tocar esos archivos. systemd le arma su propia vista del árbol de carpetas, como la que tiene un contenedor. Para el resto del equipo no cambia nada.

| Directiva | Qué cambia para el servicio | Qué deja igual |
| --- | --- | --- |
| `ProtectSystem=strict` | Todo el árbol queda en solo lectura, salvo `/dev`, `/proc` y `/sys` | **Leer** |
| `PrivateTmp=yes` | Tiene su propio `/tmp` y su propio `/var/tmp`, donde puede escribir | El `/tmp` de los demás |
| `InaccessiblePaths=/ruta` | No puede entrar en esa ruta, ni para leer | Todas las otras rutas |
| `ProtectHome=yes` | Lo mismo que la anterior, para `/home`, `/root` y `/run/user` | Datos personales guardados en otro lado |

La carpeta de `StateDirectory=` queda afuera del solo lectura, así que `turnos` sigue anotando. Si un servicio escribe en otra carpeta, se la exceptúa con `ReadWritePaths=`.

La primera fila es la que más se malentiende. **Solo lectura frena cambiar, no mirar.** Con `ProtectSystem=strict`, un servicio lee `/etc/passwd` y cualquier otro archivo que su cuenta pueda abrir. Lo que no tiene que leer se tapa aparte, y hay que nombrarlo.

## Una por vez, y los dos lados

Si agregás seis líneas y el servicio deja de contestar, no sabés cuál fue. Se agrega una, se reinicia y se prueban dos cosas: que siga haciendo su trabajo y que ya no pueda hacer lo que esa línea quería frenar. La segunda es la que se olvida, porque nadie se queja si falta.

¿Cómo se prueba lo que un programa no puede hacer, si el programa nunca lo intenta? Con una **sonda**: otro programa que sí lo intenta, corrido con la misma unidad. El laboratorio trae una. Muestra lo que la unidad permite, no lo que hace `turnos.py`, y contesta solo por lo que prueba.

El mensaje del rechazo dice quién frenó:

- `Permission denied`: los permisos del archivo no alcanzan, falta una capability o la ruta está tapada.
- `Read-only file system`: lo frenó el solo lectura. No dice si la cuenta, sin eso, podría escribir ahí.
- `No such file or directory`: desde el servicio, eso no se ve.

## Tres trampas

- **`restart` puede no avisar.** Con el tipo de servicio más común, `systemctl restart` vuelve apenas lanza el programa. Si falla un instante después, no dice nada. Mirá `systemctl status`.
- **Una ruta mal escrita.** Si la ruta de `InaccessiblePaths=` no existe, el servicio no arranca, y te enterás. Con un guion adelante, `-/ruta`, systemd la saltea si no existe: el servicio arranca y no tapó nada.
- **Un permiso que deshace otro.** Un proceso con muchos privilegios puede desarmar esta vista desde adentro. Por eso estas líneas van junto con la cuenta propia y el techo de capabilities.

## Un puntaje no es una prueba

`systemd-analyze security turnos` recorre la unidad y muestra, renglón por renglón, qué restricciones no tiene. Al final pone un número de 0 a 10: más alto, más expuesto. Sirve para encontrar qué falta. No abre ningún archivo ni sabe qué necesita tu servicio. Su manual lo aclara: un número alto no quiere decir que el servicio se pueda atacar.

## Para decidir sin ayuda

Caso ficticio. En un planetario, un servicio lee el calendario de funciones, `/srv/planetario/funciones`, y guarda reservas en `/var/lib/reservas`. Tiene cuenta propia, `StateDirectory=reservas` y `ProtectSystem=strict`. En el mismo equipo está `/srv/planetario/escuelas`, con los teléfonos de las escuelas que van de visita. Lo puede leer cualquier cuenta. Alguien dice: «Ya está en solo lectura: los teléfonos no salen de ahí». Antes del chequeo, escribí qué le contestás, qué línea agregás y con qué dos pruebas lo mostrás. La lectura no lo resuelve.

## Para llevarte

- El servicio más seguro es el que no hace falta tener encendido. Parar y desactivar son dos cosas.
- Primero se escribe qué necesita. Lo demás sobra.
- Cuenta propia, una capability si hace falta y un techo. Dar y limitar son directivas distintas.
- Solo lectura no tapa: lo que no tiene que leer se nombra.
- Cada línea se prueba de los dos lados. El puntaje dice dónde mirar.

> **Fuente:** `ProtectSystem`, `PrivateTmp`, `InaccessiblePaths`, `ProtectHome` y `ReadWritePaths`, y que un proceso con privilegios puede deshacerlas, de [systemd.exec(5)](https://manpages.debian.org/trixie/systemd/systemd.exec.5.en.html); cuándo da por arrancado un servicio, de `Type=` en [systemd.service(5)](https://manpages.debian.org/trixie/systemd/systemd.service.5.en.html); qué mide el puntaje, de `security` en [systemd-analyze(1)](https://manpages.debian.org/trixie/systemd/systemd-analyze.1.en.html). Las páginas de manual solo se enlazan. Los mensajes de error y las dos rutas mal escritas salen de pruebas propias en Debian 13. Los casos son propios.
