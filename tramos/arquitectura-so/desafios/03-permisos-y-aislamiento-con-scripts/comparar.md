Cada parte trae la solución de esa parte: podés leer una y corregir antes de pasar a la siguiente. Si usás un asistente, también sirve para revisar lo que te conteste.

<!-- con-niveles
**Si hiciste la versión esencial,** te alcanza con las partes 1, 2 y 4.
-->

## 1. Quién puede qué

| Acceso | ¿Puede? | Qué lo decide |
| --- | --- | --- |
| a. `zulma` agrega a `recorrido.txt` | **No** | Es la dueña: le toca `r--`. No importa que esté en el grupo |
| b. `fede` agrega a `recorrido.txt` | **Sí** | Le toca el grupo, `rw-`. Y pasa por `/srv/murga` con la `x` del grupo |
| c. `fede` borra `recorrido.txt` | **No** | Borrar cambia la carpeta. En `/srv/murga` el grupo tiene `r-x`, sin `w` |
| d. `fede` borra `letras/retirada.txt` | **Sí** | En `letras` el grupo tiene `rwx`, y no hay sticky bit. Los permisos del archivo no cuentan |
| e. `nadia` lista `/srv/murga` | **No** | Le tocan las demás, `--x`. Falta la `r` |
| f. `nadia` lee `publico/fechas.txt` | **Sí** | Pasa por `/srv/murga` con `--x` y por `publico` con `r-x`. El archivo da `r--` |
| g. `nadia` lee `cuotas.txt` | **No** | Pasa por la carpeta, pero el archivo da `---` a las demás |
| h. 1011:1011 lee `cuotas.txt` | **No** | El programa tiene el número de `fede`, pero no el grupo 1020. Le tocan las demás, `---`. Con `--group-add 1020` podría |
| i. Root escribe, con `:ro` | **No** | Lo frena el montaje en solo lectura, no los permisos |
| j. Root lee, con `:ro` | **Sí** | Es root en el servidor también, y Docker le deja la capability que saltea los permisos de lectura. `:ro` solo frena los cambios |

**El objetivo 1 queda en «logrado»** si coinciden las diez y tu regla es la de la tabla, con tus palabras.

## 2. El script de Bash

**Las fallas del recibido.** Con cuatro alcanza:

- `-w` pregunta si **la cuenta que lo corre** puede escribir, no si pueden las demás. Por eso informa `cuotas.txt`, que está en 600.
- `*` mira un solo nivel. No ve `voces graves`.
- `*` no incluye los nombres con punto. No ve `.borradores` ni lo que hay adentro.
- Sin comillas, un nombre con espacios se parte. `ensayos de marzo.txt` termina en un error de `[` y no se informa.
- Nunca mira la carpeta que recibe.
- `-w` sigue los enlaces: informa `ultima` como abierto, y no dice nada de `afuera` si el destino no existe.
- No comprueba el argumento. Sin ninguno, revisa `/`.
- Termina siempre con 0, que es el código del último `echo`, y dice «Revisión terminada» aunque algo haya fallado.

**Una versión que cumple:**

```bash
#!/bin/bash
# revisar.sh: informa lo que las demás cuentas pueden escribir y los enlaces
# simbólicos de una carpeta. Solo lee: no cambia nada.
if [ "$#" -ne 1 ] || [ ! -d "$1" ]; then
  echo "Uso: $0 CARPETA (una sola, y que se pueda ver)" >&2
  exit 2
fi
carpeta="$1"
completo=si
abiertos=$(find "$carpeta" ! -type l -perm -o=w -exec echo "abierto:" {} \;) || completo=no
enlaces=$(find "$carpeta" -type l -exec echo "enlace:" {} \;) || completo=no
if [ -n "$abiertos" ]; then echo "$abiertos"; fi
if [ -n "$enlaces" ]; then echo "$enlaces"; fi
if [ "$completo" = no ]; then
  echo "No se pudo mirar todo." >&2
  exit 2
fi
if [ -n "$abiertos$enlaces" ]; then exit 1; fi
exit 0
```

`find` recorre todos los niveles y termina con un código distinto de 0 si no pudo entrar en alguno. `variable=$(comando)` deja en `$?` el código de ese comando, y `||` lo mira en el momento.

**Los cinco casos:**

| Caso | Qué escribe | Código |
| --- | --- | --- |
| 1. `murga` | `abierto:` para `murga/letras/voces graves`, `murga/ensayos de marzo.txt` y `murga/.borradores/nueva.txt`. `enlace:` para `murga/afuera` y `murga/ultima` | 1 |
| 2. `limpia` | Ninguna línea de `abierto:` ni de `enlace:` | 0 |
| 3. Sin argumento | Un mensaje en la salida de errores | 2 |
| 4. `murga/cuotas.txt` | Un mensaje en la salida de errores | 2 |
| 5. `letras` en 000 | `abierto:` para `ensayos de marzo.txt` y `nueva.txt`, los dos enlaces, y el error de `find` | 2 |

`bombo.txt` no va: 664 le da la `w` al grupo, no a las demás.

**Si tu script es distinto,** vale si da esto en los cinco casos y en tres más:

- **Una carpeta que está ella misma en 777:** también sale en una línea `abierto:`, y termina con 1.
- **Una ruta con espacios:** da lo mismo que daría esa carpeta con otro nombre.
- **Dos argumentos:** un mensaje en la salida de errores, y termina con 2.

Mirá dos cosas que se escapan. Con `find … | while read …`, el código que ves es el del `while`, y las variables que cambia el bucle se pierden al terminar. Con `-type f`, no ves las carpetas abiertas. Y en macOS, `find` no avisa si una carpeta tiene la `r` pero no la `x`: ahí este script puede dar 0 sin haber mirado adentro.

**El límite.** Un 0 dice que en ese momento ninguna otra cuenta tenía la `w` por la tercera clase. No dice nada de quién está en el grupo, de root ni de lo que cambie después. Y al revés, un archivo «abierto» puede no estar al alcance, si una carpeta de la ruta no da la `x`. Con uno alcanza.

**El objetivo 2 queda en «logrado»** si tu script cumple los ocho casos, nombraste cuatro fallas ciertas y tu límite es verdadero.

## 3. El script de PowerShell

**Por qué el recibido calla.** La única fila de `Everyone` dice `Write, Synchronize`, y `-eq 'Write'` pide que el texto sea exactamente ese. La fila de `BUILTIN\Users` con `Modify` queda afuera porque solo busca `Everyone`. El `exit 0` está fijo. Hay más: con `SilentlyContinue`, un listado que no existe también sale vacío y con 0; no mira `Tipo`; y `Format-Table` entrega instrucciones para dibujar, no objetos.

**Una versión que cumple:**

```powershell
param ([Parameter(Mandatory)] [string]$Listado)
try {
    $filas = @(Get-Content -LiteralPath $Listado -ErrorAction Stop | ConvertFrom-Csv)
}
catch {
    Write-Warning "No se pudo leer '$Listado': $($_.Exception.Message)"
    exit 2
}
if ($filas.Count -eq 0) {
    Write-Warning "'$Listado' no tiene filas."
    exit 2
}
$sinDatos = @($filas | Where-Object { -not $_.Cuenta -or -not $_.Derechos -or -not $_.Tipo })
foreach ($fila in $sinDatos) {
    Write-Warning "Sin datos de permisos: $($fila.Ruta)"
}
$abiertos = @($filas | Where-Object {
    $_.Tipo -eq 'Allow' -and
    $_.Cuenta -in 'Everyone', 'BUILTIN\Users' -and
    $_.Derechos -match 'Write|Modify|FullControl'
} | Select-Object -Property Ruta, Cuenta, Derechos)
$abiertos
if ($sinDatos.Count -gt 0) { exit 2 }
if ($abiertos.Count -gt 0) { exit 1 }
exit 0
```

**Los tres casos:**

| Caso | Objetos | Warnings | Código |
| --- | --- | --- | --- |
| El listado entero | `ensayos.txt`, de `BUILTIN\Users`, y `avisos`, de `Everyone` | Uno, por `D:\Murga\privado` | 2 |
| Sin la fila de `privado` | Los mismos dos | Ninguno | 1 |
| Un listado que no existe | Ninguno | Uno, o un error | 2 |

La fila de `cuotas.txt` es un `Deny`: niega, no abre. La de `MURGA\fede` es de una cuenta, no de un grupo amplio.

**No lo ejecutamos.** Este script se siguió a mano con la documentación. Si lo corriste con `-File` y ves el warning y el código pero ningún objeto, no es una falla de tu script: el `exit` puede cortar la tabla antes de que aparezca. Correlo desde PowerShell abierto, como dice la consigna. Si aun así da otra cosa, creele a la corrida y fijate en qué línea se separan.

**Si tu script es distinto,** probalo o seguilo a mano con tres listados más, todos con la línea de los nombres de las columnas:

- **Sin ninguna fila:** ningún objeto, y termina con 2.
- **Solo con la primera fila,** la de `MURGA\zulma`: ningún objeto, y termina con 0.
- **Esa misma fila, con `Everyone` en lugar de `MURGA\zulma`:** un objeto, y termina con 1. `FullControl` incluye todo.

**El objetivo 3 queda en «logrado»** si tu script da lo de la tabla y lo de esos tres listados, devuelve objetos y explicaste por qué no sale ninguna fila y por qué el código es 0.

## 4. Cerrar y aislar

**Cerrar.** Son tres cosas, y solo la `w` de las demás:

```sh
chmod o-w 'murga/letras/voces graves' 'murga/ensayos de marzo.txt' murga/.borradores/nueva.txt
```

Con números, son 775, 644 y 664. Un `chmod -R` sobre toda la carpeta con `755` o `644` toca de más: cambia permisos de otros archivos y puede sacar la `x` a las carpetas.

Después, `revisar.sh murga` ya no escribe ningún `abierto:`, pero sigue escribiendo los dos `enlace:`. El código es **1**: hay algo para mirar.

**Aislar.** Por ejemplo:

```sh
docker run -d --name fechas --user 1012:1012 -v /srv/murga/publico:/datos/publico:ro fechas:1.0
```

- `-v /srv/murga/publico:/datos/publico` monta solo la carpeta que usa. `cuotas.txt` no está adentro. También vale montar solo el archivo.
- `:ro` impide cambiarla, también si el programa fuera root.
- `--user 1012:1012` saca a root. Le tocan las demás, que tienen `r-x` en `publico` y `r--` en el archivo: alcanza. Sirve cualquier número que no sea 0.

Montar todo `/srv/murga` con `:ro` y otra cuenta no cumple: el contenedor recibe `cuotas.txt` y `letras`, que no necesita, y solo los permisos los protegen.

**Lo que sigue compartiendo.** El **kernel** del servidor: el programa es un proceso más y sus llamadas al sistema las atiende el mismo kernel. Una falla de ese kernel puede romper la separación. También comparte la CPU y la memoria, sin tope si no se lo ponés, y los archivos que montaste. Una máquina virtual arranca su propio kernel, y la separa el hipervisor.

**El objetivo 4 queda en «logrado»** si cerraste las tres cosas sin tocar otras, tu `docker run` cumple los tres puntos con su razón, y dijiste que comparte el kernel y que una máquina virtual tiene el suyo.

## Cómo seguir

- **<!-- con-niveles Los objetivos de tu versión--><!-- sin-niveles -->Los cuatro objetivos<!-- /sin-niveles --> en «logrado»:** el desafío está cumplido.<!-- con-niveles  Son los cuatro en la completa, y el 1, el 2 y el 4 en la esencial.--> Guardá tus scripts.
- **Alguno en «todavía no»:** corregí y repetí la parte que corresponde. Si necesitaste copiar un script, cerralo y volvé a escribirlo otro día para lo que está abierto al **grupo**.
- **Si un asistente te dijo otra cosa,** pedile el caso exacto y probalo en tu carpeta de prueba, o seguilo con esta página.

Cuando termines, podés borrar la carpeta nueva que creaste para la prueba. Mirá antes que adentro no haya nada más.

> **Fuente:** el caso y los scripts son propios. El de Bash se corrió en macOS, con Bash 3.2 y el `find` de ese sistema; en Debian no se probó. Que se usa una sola clase, de [path_resolution(7)](https://man7.org/linux/man-pages/man7/path_resolution.7.html); que borrar pide escribir en la carpeta, de [unlink(2)](https://man7.org/linux/man-pages/man2/unlink.2.html); `-perm` y el código de salida de `find`, de [find(1)](https://man7.org/linux/man-pages/man1/find.1.html); que root saltea los permisos con `CAP_DAC_OVERRIDE`, de [capabilities(7)](https://man7.org/linux/man-pages/man7/capabilities.7.html). Los operadores de PowerShell, de [about_Comparison_Operators](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_comparison_operators); [ConvertFrom-Csv](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/convertfrom-csv), y los derechos, de [FileSystemRights](https://learn.microsoft.com/en-us/dotnet/api/system.security.accesscontrol.filesystemrights); de Microsoft, en inglés, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: resumen con palabras propias. Qué hace `exit` con `-File` y desde una sesión abierta, del [código de PowerShell 7.7.1](https://github.com/PowerShell/PowerShell/blob/v7.7.1/src/System.Management.Automation/engine/ScriptCommandProcessor.cs), de licencia MIT, que solo se enlaza. El montaje en solo lectura y `--user`, de [Bind mounts](https://docs.docker.com/engine/storage/bind-mounts/) y [Running containers](https://docs.docker.com/engine/containers/run/), de Docker. Las páginas de manual y las de Docker solo se enlazan.
