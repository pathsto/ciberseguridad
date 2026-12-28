Dos scripts dicen que todo está bien y no miraron casi nada. Primero decidís en papel qué puede hacer cada cuenta. Después corregís los scripts, cerrás lo que quedó abierto y le das a un contenedor solo lo que necesita.

<!-- con-niveles
**Si hiciste solo las clases esenciales, hay una versión más corta.** La parte 3, la de PowerShell, usa la clase 12, para profundizar: podés saltearla. Hacé las otras tres.
-->

- **Ayuda permitida: documentación.** Valen las clases 8 a 12, `man` y las páginas que enlazan. El asistente es optativo y entra recién cuando terminaste.
- **Dónde se hace.** Las partes 1 y 4, en papel. Las partes 2 y 3 son scripts. **Con un solo sistema alcanza, y también sin ninguno de los dos:** todo lo que hace falta para seguirlos a mano está acá.
- **A tu ritmo.** Podés cortar entre una parte y otra, y no hay límite de intentos.

## El caso

Caso ficticio. Una murga guarda sus cosas en `/srv/murga`, en un servidor Linux. Hay tres cuentas:

| Cuenta | uid | Grupo principal | Otros grupos |
| --- | --- | --- | --- |
| `zulma` | 1010 | `zulma` (1010) | `murga` (1020) |
| `fede` | 1011 | `fede` (1011) | `murga` (1020) |
| `nadia` | 1012 | `nadia` (1012) | ninguno |

`/` y `/srv` son de root, con permisos `drwxr-xr-x`. Esto es lo que hay en `/srv/murga`:

| Ruta | Permisos | Dueña | Grupo |
| --- | --- | --- | --- |
| `/srv/murga` | `drwxr-x--x` | `zulma` | `murga` |
| `/srv/murga/publico` | `drwxr-xr-x` | `zulma` | `murga` |
| `/srv/murga/publico/fechas.txt` | `-rw-r--r--` | `zulma` | `murga` |
| `/srv/murga/letras` | `drwxrwx---` | `zulma` | `murga` |
| `/srv/murga/letras/retirada.txt` | `-rw-------` | `zulma` | `zulma` |
| `/srv/murga/recorrido.txt` | `-r--rw-r--` | `zulma` | `murga` |
| `/srv/murga/cuotas.txt` | `-rw-r-----` | `zulma` | `murga` |

## Qué hay que hacer

### 1. Quién puede qué

Para cada fila decidí **sí o no** y escribí **qué lo decide**: la clase que le toca a la cuenta y la letra, la carpeta que lo frena u otra regla. Cada fila parte de la tabla de arriba, sin lo que hicieron las otras.

- a. `zulma` agrega una línea a `recorrido.txt`.
- b. `fede` agrega una línea a `recorrido.txt`.
- c. `fede` borra `recorrido.txt` con `rm -f`.
- d. `fede` borra `letras/retirada.txt` con `rm -f`.
- e. `nadia` lista `/srv/murga` con `ls`.
- f. `nadia` lee `publico/fechas.txt` con la ruta completa.
- g. `nadia` lee `cuotas.txt`.

Las tres que quedan son programas en un contenedor. Docker está como se instala: no reasigna las cuentas ni las capabilities.

- h. Con `--user 1011:1011 -v /srv/murga:/datos`, el programa lee `/datos/cuotas.txt`.
- i. Con `-v /srv/murga:/datos:ro` y como root, el programa escribe en `/datos/cuotas.txt`.
- j. Con el mismo comando de la i, el programa lee `/datos/cuotas.txt`.

### 2. Un script de Bash que dice la verdad

Alguien dejó este `revisar.sh` para encontrar lo que quedó abierto:

```bash
#!/bin/bash
carpeta=$1
for f in $carpeta/*; do
  if [ -w $f ]; then
    echo "abierto: $f"
  fi
done
echo "Revisión terminada"
```

**Lo que tiene que hacer** `revisar.sh CARPETA`:

- Escribe una línea `abierto: RUTA` por cada archivo o carpeta que tenga la `w` para **las demás cuentas**, la última de las tres clases. Mira la carpeta que recibe y todo lo que tiene adentro, en cualquier nivel. También los nombres que empiezan con punto o tienen espacios.
- Escribe una línea `enlace: RUTA` por cada enlace simbólico, para que alguien mire a dónde va. No lo informa como abierto: en Linux, los permisos de un enlace simbólico se muestran como `lrwxrwxrwx` y no se usan.
- **Solo lee.** No cambia nada.
- Termina con uno de tres códigos:

| Código | Qué quiere decir |
| --- | --- |
| 0 | Miró todo y no encontró nada abierto ni ningún enlace |
| 1 | Miró todo y encontró algo |
| 2 | No pudo mirar todo: no recibió exactamente un argumento, no es una carpeta o hay una subcarpeta que no pudo leer. Si alcanzó a encontrar algo, lo muestra igual |

Los errores van a la salida de errores. El orden de las líneas no importa. Quedan afuera los nombres con saltos de línea, los que empiezan con un guion y el caso en que la carpeta recibida sea un enlace.

**La carpeta de prueba.** En Linux, macOS o WSL, corré esto con tu cuenta, sin `sudo`, dentro de una carpeta nueva y vacía de tu carpeta personal. Si no tenés Bash, estas líneas te dicen qué hay y con qué permisos.

```sh
mkdir -p 'murga/letras/voces graves' murga/.borradores limpia
echo retirada > murga/letras/retirada.txt
echo bombo > 'murga/letras/voces graves/bombo.txt'
echo nueva > murga/.borradores/nueva.txt
echo lunes > 'murga/ensayos de marzo.txt'
echo 4500 > murga/cuotas.txt
echo nada > limpia/notas.txt
ln -s letras/retirada.txt murga/ultima
ln -s /srv/murga/recorrido.txt murga/afuera
chmod 755 murga murga/letras murga/.borradores limpia
chmod 777 'murga/letras/voces graves'
chmod 644 murga/letras/retirada.txt limpia/notas.txt
chmod 664 'murga/letras/voces graves/bombo.txt'
chmod 666 murga/.borradores/nueva.txt
chmod 646 'murga/ensayos de marzo.txt'
chmod 600 murga/cuotas.txt
```

El script recibido, con esa carpeta, muestra esto. Es una corrida propia en macOS, con Bash 3.2 y la cuenta dueña de todo:

```text
$ bash revisar.sh murga; echo "salida: $?"
abierto: murga/cuotas.txt
revisar.sh: line 4: [: too many arguments
abierto: murga/letras
abierto: murga/ultima
Revisión terminada
salida: 0
```

Entregá:

- **Las fallas** del script recibido: por lo menos cuatro, cada una con lo que hace que se pierda o que informe mal.
- **Tu script** corregido.
- **Qué escribe y con qué código termina** en estos cinco casos. Si tenés Bash, copiá la salida. Si no, seguilo a mano y aclaralo:
  1. `bash revisar.sh murga`
  2. `bash revisar.sh limpia`
  3. `bash revisar.sh`, sin argumento
  4. `bash revisar.sh murga/cuotas.txt`
  5. `bash revisar.sh murga` después de `chmod 000 murga/letras`. Al terminar, volvé a dejarla con `chmod 755 murga/letras`.
- **Un límite:** el script termina con 0. ¿Qué no podés afirmar sobre quién puede cambiar esos archivos?

### 3. El mismo control en PowerShell

La murga tiene otra carpeta en una computadora con Windows. Ahí cada archivo tiene una lista de permisos: cada fila dice una cuenta o un grupo, qué derechos y si se los permite (`Allow`) o se los niega (`Deny`). El comando `Get-Acl` la lee. **Para esta parte no necesitás Windows:** alguien ya la guardó en `accesos.csv`. Lo armamos a mano para el caso, con los nombres que usa Windows en inglés.

```text
Ruta,Cuenta,Derechos,Tipo
D:\Murga\recorrido.txt,MURGA\zulma,FullControl,Allow
D:\Murga\recorrido.txt,BUILTIN\Users,"ReadAndExecute, Synchronize",Allow
D:\Murga\recorrido.txt,MURGA\fede,"Modify, Synchronize",Allow
D:\Murga\ensayos.txt,BUILTIN\Users,"Modify, Synchronize",Allow
D:\Murga\avisos,Everyone,"Write, Synchronize",Allow
D:\Murga\cuotas.txt,BUILTIN\Users,Write,Deny
D:\Murga\cuotas.txt,MURGA\zulma,FullControl,Allow
D:\Murga\privado,,,
```

La fila de `privado` está vacía porque la sesión que hizo el listado no pudo leer sus permisos.

Lo que hace falta saber para leerlo:

- `Everyone` y `BUILTIN\Users` son **grupos amplios**: abarcan a casi todas las cuentas de la computadora. `MURGA\zulma` y `MURGA\fede` son cuentas.
- `Write` permite cambiar. `Modify` incluye `Write`, y `FullControl` incluye todo. `ReadAndExecute` y `Synchronize`, no. En este listado no aparecen otros.

Este es el `revisar.ps1` recibido:

```powershell
param ([string]$Listado)
Get-Content $Listado -ErrorAction SilentlyContinue |
    ConvertFrom-Csv |
    Where-Object { $_.Cuenta -eq 'Everyone' -and $_.Derechos -eq 'Write' } |
    Format-Table Ruta, Cuenta, Derechos
exit 0
```

`Get-Content` lee las líneas de un archivo. `ConvertFrom-Csv` convierte cada fila en un objeto, con una propiedad de texto por columna. Dos operadores más, por si te sirven: `'b' -in 'a', 'b'` es verdadero si el valor está en la lista, y `'abc' -match 'b|x'` es verdadero si el texto contiene alguna de las dos partes.

**Lo que tiene que hacer** `revisar.ps1 -Listado RUTA`:

- Devuelve **un objeto por cada fila** que le permite cambiar algo a un grupo amplio, con las propiedades `Ruta`, `Cuenta` y `Derechos`. Quien lo llama tiene que poder filtrarlos.
- Escribe un **warning** por cada fila sin datos, con su ruta. Esa ruta no se sabe si está abierta.
- Termina con los mismos tres códigos: 0, miró todo y no encontró nada; 1, miró todo y encontró algo; 2, no pudo mirar todo. Un listado que no existe, que no tiene filas o que tiene filas sin datos es un 2.
- Solo lee.

Entregá:

- **Por qué el recibido no muestra nada** con este listado y termina con 0.
- **Tu script** corregido.
- **Qué devuelve, qué avisa y con qué código termina** en tres casos: el listado de arriba; el mismo sin la fila de `privado`; y un listado que no existe. Si tenés PowerShell, guardá el listado y el script en una carpeta, abrí PowerShell ahí y corré `.\revisar.ps1 -Listado accesos.csv` (en Linux o macOS, `./revisar.ps1 -Listado accesos.csv`). Después escribí `$LASTEXITCODE`, que muestra el código. No lo corras con `-File` para mirar los objetos: el `exit` puede cortar la tabla antes de que aparezca. Si Windows no te deja correrlo, o no lo tenés, seguilo a mano y aclaralo.

### 4. Cerrar y aislar

- **Cerrar.** Escribí los comandos que le sacan lo que está abierto a la carpeta `murga` de la prueba, sin cambiar los permisos de la dueña ni del grupo. Decí qué informa tu `revisar.sh` después y con qué código termina.
- **Aislar.** La imagen `fechas:1.0` tiene un programa que solo lee `/datos/publico/fechas.txt` y lo muestra en una pantalla. Hoy corre así:

  ```sh
  docker run -d --name fechas -v /srv/murga:/datos fechas:1.0
  ```

  La imagen no dice con qué cuenta corre. Escribí un comando con el que el programa ande y que cumpla tres cosas: que no corra como root, que no pueda cambiar nada de `/srv/murga` y que **no reciba nada que no necesita**, ni siquiera para verlo. Justificá cada opción.
- **Lo que no se aísla.** Alguien contesta: «Con ese comando es como tenerlo en otra máquina». ¿Qué sigue compartiendo ese contenedor con el servidor, y qué cambiaría con una máquina virtual?

## Qué entregás

Un solo texto con las cuatro partes numeradas y los dos scripts completos, cada uno en su bloque.

## Comprobá tu trabajo

Usá «Compará tu solución», más abajo en esta página. Alcanza sola, sin asistente: trae los diez accesos con su regla, una versión que cumple de cada script, lo que tienen que dar todos los casos y cómo comprobar un script distinto.

1. **Abrila cuando tengas tu trabajo terminado:** contiene la solución. Si querés que un asistente lo revise, hacelo antes.
2. **Compará una parte por vez.** Va en el mismo orden que la consigna, y cada parte dice qué hace falta para que su objetivo quede en **«logrado»**.
3. **Buscá en tu trabajo el dato que lo muestra** y comprobalo:
   - **Un permiso:** contá los diez caracteres y elegí una sola clase.
   - **Un script:** corré el caso en tu carpeta de prueba, o seguilo línea por línea.
4. **Si uno queda en «todavía no»,** corregí esa parte y volvé a comparar. No se promedia.

Está cumplido cuando **los cuatro objetivos quedan en «logrado»** y comprobaste un dato de cada uno.<!-- con-niveles  En la versión esencial cuentan los objetivos 1, 2 y 4.--> Lo decidís vos.

### Si querés una revisión de tu asistente

Es optativa. Te da pistas, y no decide si lo lograste ni aprueba el tramo. El texto para copiar está en «Pedile una revisión a tu asistente». Usalo con tu trabajo terminado y antes de abrir la solución. Sirve uno gratuito.

<!-- con-niveles
- **Completá la línea «Versión que hice»,** cerca del comienzo del texto, con «esencial» o «completa».
-->
- **Cuando te pida el trabajo,** pegá las cuatro partes en un solo mensaje, sin datos personales.<!-- con-niveles  En la esencial, la 1, la 2 y la 4.--> Si tus salidas muestran tu nombre de usuario, cambialo.
- **Por cada objetivo contesta** «logrado» o «todavía no»<!-- con-niveles  (o «no corresponde», si hiciste la esencial)-->, con un dato concreto. Si falta algo, te nombra todo lo que falta y te da pistas, no la solución. Corregí y volvé a pegar tu trabajo entero.

**Puede equivocarse**, también cuando suena seguro: puede leer mal un permiso, decir que un script anda sin haberlo corrido o dar por logrado algo que no lo está. No le creas sin mirar:

- Pedile la fila, el caso o la línea de tu trabajo que usó para decidir. Hacelo también cuando diga «logrado».
- **Si dice que tu script falla,** pedile el caso exacto. Si dice que anda, fijate si lo corrió o si lo leyó.
- **No corras un comando que te dé sin leerlo antes.** Para este desafío no hace falta ninguno con `sudo` ni fuera de tu carpeta de prueba.
- Comprobá ese dato vos, como en el paso 3 de arriba.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa reglas, te da la solución o sigue confundido, empezá un chat nuevo o seguí sin él.

## Si te trabás

- **Un acceso no te cierra.** Preguntate primero si la operación cambia el archivo o la lista de nombres de la carpeta. Volvé a la [lectura 2 de la clase 9](../../clases/09-permisos-de-archivos/lectura-2.md).
- **No sabés qué cuenta es el programa del contenedor.** El kernel compara números. Volvé a la [lectura 3 de la clase 10](../../clases/10-maquina-virtual-y-contenedor/lectura-3.md).
- **Tu script no ve todos los niveles.** En la práctica de la clase 11 usaste un comando que recorre una carpeta entera y elige por permisos. Mirá también con qué código termina si no pudo entrar en algún lado.
- **El código te da siempre 0.** ¿De qué comando es el `$?` que estás guardando? Volvé a la [lectura 2 de la clase 11](../../clases/11-administracion-con-bash/lectura-2.md).
- **PowerShell no devuelve nada y no avisa.** Seguí una fila por el pipeline, comando por comando. Volvé a la [lectura 2 de la clase 12](../../clases/12-administracion-con-powershell/lectura-2.md).
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí «Compará tu solución» y leé solo la parte en la que te trabaste.

> **Fuente:** el caso, los scripts, la carpeta de prueba y el listado son propios. Que los permisos de un enlace simbólico no se usan en Linux sale de [symlink(7)](https://man7.org/linux/man-pages/man7/symlink.7.html), que solo se enlaza. Los nombres de los derechos y qué incluye cada uno, de [FileSystemRights](https://learn.microsoft.com/en-us/dotnet/api/system.security.accesscontrol.filesystemrights), y la lista de permisos, de [Get-Acl](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.security/get-acl); los operadores, de [about_Comparison_Operators](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_comparison_operators), y [ConvertFrom-Csv](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/convertfrom-csv); de Microsoft, en inglés, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: resumen con palabras propias. Las opciones de Docker, de [Bind mounts](https://docs.docker.com/engine/storage/bind-mounts/) y [Running containers](https://docs.docker.com/engine/containers/run/), que solo se enlazan. Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés.
