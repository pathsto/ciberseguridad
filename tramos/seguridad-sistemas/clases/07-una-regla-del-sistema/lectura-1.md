# Dos permisos para el mismo archivo (8 min)

Caso ficticio. En una fábrica de velas, el programa `etiquetas` lee los pedidos del día y escribe las etiquetas de las cajas. Lo arranca root cada mañana. En el mismo equipo está `sueldos.csv`, que solo puede leer root. El programa nunca lo usa. Pero si una falla deja que alguien elija qué archivo abre, `sueldos.csv` está a su alcance.

## El que pone el dueño

Los permisos de `ls -l` los decide el **dueño** del archivo: con `chmod` los cambia cuando quiere. Esa forma se llama control de acceso **discrecional** (*DAC*). Mira qué cuenta pide, no qué programa. Y root casi no la siente: puede leer y escribir un archivo sin que el dueño se lo haya permitido.

## El que pone el sistema

Hay otro control, que el dueño no decide. Quien administra el equipo escribe una lista de lo que puede usar un programa, y el kernel la aplica. Es control de acceso **obligatorio** (*MAC*). En Debian lo hace **AppArmor**, que ya viene activado. La lista se llama **perfil**.

| | Permisos del dueño | Perfil de AppArmor |
| --- | --- | --- |
| Quién lo escribe | El dueño del archivo | Quien administra el equipo |
| De qué depende | De la cuenta | Del programa |
| Lo que nadie nombró | Lo dicen las nueve letras de cada archivo | Se niega |
| ¿Frena a root? | Casi nunca | Sí, dentro de ese programa |

**Hacen falta los dos.** El perfil no da permisos: si el dueño no deja, un perfil que nombre el archivo no alcanza. Y si el perfil no lo nombra, un `chmod` del dueño tampoco.

¿Y systemd? Su unidad puede limitar un servicio: con qué cuenta corre y qué carpetas ve. Eso vale para lo que systemd arranca con esa unidad; un perfil de AppArmor sigue al programa, lo arranque systemd, `cron` o una persona.

## Un perfil, línea por línea

```text
abi <abi/4.0>,
include <tunables/global>

profile etiquetas /opt/velas/etiquetas.py {
  include <abstractions/base>
  include <abstractions/python>

  /opt/velas/etiquetas.py r,
  /srv/velas/pedidos/ r,
  /srv/velas/pedidos/*.csv r,
  /srv/velas/etiquetas/hoy.txt w,
}
```

- `abi <abi/4.0>` dice para qué versión de las reglas se escribió. `tunables/global` trae variables que usan los archivos que siguen.
- `profile etiquetas` es el nombre. La ruta de al lado es la del programa al que se aplica.
- Una **abstracción** es un grupo de reglas ya escrito. `base` trae lo que casi todo programa necesita para arrancar, como las bibliotecas; `python`, lo que usa Python.
- Las otras son **reglas de archivo**: una ruta, las letras del permiso y una **coma al final**. `r` es leer y `w`, escribir, crear y borrar.
- Una ruta que termina en `/` es la carpeta misma: hace falta para ver qué hay adentro.
- `*` reemplaza cualquier texto sin pasar de una barra: `pedidos/*.csv` no alcanza a `pedidos/2025/enero.csv`. `**` sí pasa.

Lo que no está en la lista se niega. No hay que nombrar `sueldos.csv` para cerrarlo.

## El caso resuelto

`etiquetas.py` corre como root:

| Pedido | ¿Dueño? | ¿Perfil? | Resultado |
| --- | --- | --- | --- |
| Leer `pedidos/lunes.csv` | Sí | Sí, por `*.csv` | Lo abre |
| Leer `sueldos.csv` | Sí, es root | No está | `Permission denied` |
| Cambiar `pedidos/lunes.csv` | Sí, es root | Solo tiene `r` | `Permission denied` |

Desde una terminal, root hace `cat` de `sueldos.csv` y lo lee: `cat` es otro programa, y a ese no lo limita este perfil.

> **Fuente:** adaptado de [El manual del Administrador de Debian, §14.4](https://debian-handbook.info/browse/es-ES/stable/sect.apparmor.html), de Raphaël Hertzog y Roland Mas, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.es). Cambios: resumen, comparación y ejemplos propios. La forma de las reglas y los asteriscos, de [apparmor.d(5)](https://manpages.debian.org/trixie/apparmor/apparmor.d.5.en.html); que el kernel suma este control a los permisos comunes, llamados DAC, de [AppArmor](https://docs.kernel.org/admin-guide/LSM/apparmor.html), en la documentación de Linux; qué hace una unidad, de [systemd.exec(5)](https://manpages.debian.org/trixie/systemd/systemd.exec.5.en.html). Las tres solo se enlazan.
