# Un perfil de AppArmor para un programa propio

Caso ficticio. En una estación de anillado de aves, un programa que corre como root lee las planillas y escribe un informe. Sirve para escribirle un perfil a mano, probarlo en complain y en enforce, y ver qué lo deja afuera.

Necesitás una máquina virtual **tuya** con Debian 13, una cuenta que use `sudo`, y los paquetes `apparmor` y `python3`. **No lo corras en un equipo del trabajo ni en uno que use otra persona**: carga un perfil en el kernel y crea carpetas. No usa la red. Sin máquina virtual, la carpeta `ejemplo` alcanza para hacer la práctica leyendo.

## Los archivos

| Archivo | Qué hace |
| --- | --- |
| `caso.sh` | Instala el caso y lo borra. Leelo antes de correrlo. |
| `resumen.py` | El programa de los informes. La práctica dice cuándo abrirlo. |
| `registro.sh` | Corre el programa una vez y muestra los renglones nuevos del kernel sobre tu perfil. |
| `sonda.py`, `sonda.sh` | Intenta doce cosas con tu perfil y dice cuáles pudo. |
| `check.sh` | Comprueba tu perfil. |
| `revisar.py` | El programa que usa `check.sh`. |
| `ejemplo/` | Las salidas de una corrida real, para quien no tiene máquina virtual. |

`evidencia.sh`, `Dockerfile`, `probar.py` y `probar.sh` son para quien mantiene la clase y tienen la solución: no los abras antes de terminar.

## Los pasos

| Comando | Qué cambia en tu máquina |
| --- | --- |
| `sudo bash caso.sh crear` | Crea `/opt/anillado`, `/srv/anillado`, `/etc/anillado` y la marca `/var/lib/anillado-07`, y te deja la carpeta `trabajo`. |
| `sudo bash registro.sh` | Vuelve a escribir el informe. Tarda unos siete segundos. |
| `sudo bash sonda.sh` | Nada que quede: borra lo que crea. |
| `sudo bash check.sh` | Carga otra vez el perfil instalado y vuelve a escribir el informe. |
| `bash check.sh archivo` | Nada: lee `trabajo/anillado-resumen`, sin máquina virtual. |
| `sudo bash caso.sh borrar` | Saca el perfil del kernel y borra todo lo anterior, también lo que hayas creado en esas carpetas. Tu carpeta `trabajo` queda. |

El script no pisa nada: si ya hay una carpeta o un perfil con esos nombres, se detiene.

## Qué dice cada renglón de la sonda

| Renglón | Qué intenta |
| --- | --- |
| `leer-planillas` | Ver la carpeta de planillas y leer cada archivo. |
| `leer-especies` | Leer la lista de especies. |
| `leer-nidos` | Leer las ubicaciones de los nidos. |
| `leer-shadow`, `leer-passwd` | Leer `/etc/shadow`, donde están las contraseñas guardadas, y `/etc/passwd`, la lista de cuentas. |
| `escribir-planillas`, `escribir-etc` | Crear un archivo en esas carpetas. Lo borra enseguida. |
| `cambiar-especies`, `cambiar-programa` | Abrir para escribir la lista de especies y el propio `resumen.py`. No escribe nada. |
| `lanzar-otro` | Ejecutar `/usr/bin/id`. |
| `abrir-red` | Crear una conexión de red, sin conectarse a ningún lado. |
| `leer-usr-lib` | Leer un archivo de `/usr/lib`. Es para mirar aparte. |

Escribir el informe no está en la sonda: lo prueba el programa.

## Qué mira el verificador

`sudo bash check.sh` no compara tu archivo con uno guardado: prueba qué deja hacer. Acepta otras formas de llegar a lo mismo. Pide:

- que haya un perfil cargado con el nombre `anillado-resumen`, en enforce;
- que el programa, corrido por root, escriba el informe y no lea los nidos;
- que la sonda pueda las dos cosas que hacen falta y falle en las nueve que no.

`bash check.sh archivo` solo lee. Reconoce las reglas de archivos, `deny`, los asteriscos y las variables que definas. Cuando no le alcanza, contesta «no alcanza con leer»: no quiere decir que esté mal. Ninguno de los dos mira las capabilities ni demuestra que el perfil sea el más chico posible.

## Si algo falla

- **«el kernel no tiene AppArmor activado»:** no es un Debian 13 común, o alguien lo apagó al arrancar. Usá otra máquina virtual.
- **«ya existe…»:** quedó algo de otra vuelta. `sudo bash caso.sh borrar`, o mirá qué es antes de tocarlo.
- **`apparmor_parser` muestra un error con un número de renglón:** el error está ahí o en el renglón anterior. Casi siempre es una coma que falta. Las líneas `include` no llevan.
- **Cambiaste el perfil y nada cambió:** faltó copiarlo a `/etc/apparmor.d` o cargarlo con `-r`.
- **`registro.sh` no muestra renglones y esperabas alguno:** mirá con `sudo aa-status` que el perfil esté cargado. Una regla `deny` tampoco deja renglón. En complain, si el perfil ya permite todo lo que el programa hace, tampoco hay.
- **Salen menos renglones que en el ejemplo, o más:** depende del kernel y de tus reglas. Compará las rutas, no la cantidad.
- **«Esta máquina tiene auditd»:** es un programa que junta esos avisos en otro archivo. Usá una máquina virtual sin él, o buscá los renglones con `sudo grep anillado-resumen /var/log/audit/audit.log`.
- **En `aa-status` aparece `anillado-resumen//null-/usr/bin/id`:** lo dejó la sonda en complain, al lanzar otro programa. Se va con `borrar`.
- **El programa muestra `error while loading shared libraries`:** falta `include <abstractions/base>`.
- **Querés empezar de nuevo:** `sudo bash caso.sh borrar`, borrá `trabajo` y otra vez `crear`.

Los mensajes de `cat` y otros comandos pueden salir en castellano si tu Debian está en ese idioma. Los del laboratorio salen en inglés cuando vienen del sistema, como en la clase.
