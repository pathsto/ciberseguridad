# Lo que tu sesión no puede ver

## Una columna más

Caso ficticio. Marta pregunta algo que la función no contesta: «¿Ese `copias` es el nuestro?». El nombre solo no alcanza: cualquiera puede llamar `copias.exe` a otro programa. El sobrino agrega la ruta del archivo desde el que arrancó cada proceso, que está en la propiedad `Path`:

```text
PS> Get-Process -Name copias, respaldo | Select-Object -Property Id, ProcessName, Path

  Id ProcessName Path
  -- ----------- ----
6248 copias      C:\Ferreteria\copias.exe
6904 copias      C:\Ferreteria\copias.exe
5120 respaldo
```

`respaldo` no tiene ruta, y no apareció ningún error. ¿Corre desde ningún lado?

## Un vacío que no es un dato

`Path` sale del **main module** del proceso, el archivo con el que arrancó. La documentación de `Get-Process` avisa que, para consultar los modules (el ejecutable principal y las bibliotecas que cargó) de procesos que no son tuyos, hay que abrir PowerShell con **«Ejecutar como administrador»**, lo que se llama una sesión **elevada**. En este caso, a `respaldo` lo lanza el sistema con otra cuenta, y la sesión del sobrino es común.

Cuando PowerShell no puede obtener una propiedad, `Select-Object` no se detiene ni avisa: deja la celda vacía. Pasa también fuera de Windows. En una prueba propia en macOS, con una cuenta común, sobre el proceso 1, que es de root:

```text
PS> Get-Process -Id 1 | Select-Object -Property Id, ProcessName, WorkingSet64, StartTime

Id ProcessName WorkingSet64 StartTime
-- ----------- ------------ ---------
 1 launchd                0
```

La fecha de inicio quedó vacía y la memoria, en **0**. Segundos después, el `ps` del sistema mostraba 16 352 KiB para ese proceso. El 0 no era una medida: era un dato que esa sesión no podía ver. Esto se observó en macOS y no dice qué columnas faltan en Windows; muestra que una celda vacía, y a veces un 0, puede querer decir «no lo sé».

Elevar la sesión tampoco garantiza todo. La documentación de Windows dice que algunos procesos del propio sistema no se dejan abrir. Y hay otra causa posible de un `Path` vacío: una PowerShell de 32 bits consultando un proceso de 64.

## Que el informe lo diga

La función de la lectura 2, con una propiedad más en `Select-Object`:

```powershell
        $encontrados | Select-Object -Property Id, ProcessName,
            @{ Name = 'MemoriaKB'; Expression = { [int]($_.WorkingSet64 / 1KB) } },
            @{ Name = 'Ruta'; Expression = { if ($_.Path) { $_.Path } else { 'no visible' } } }
```

`if ($_.Path)` es verdadero si la propiedad tiene algo. La misma consulta en las dos sesiones:

```text
PS> Get-FerProceso -Name respaldo   # sesión común

  Id ProcessName MemoriaKB Ruta
  -- ----------- --------- ----
5120 respaldo         7340 no visible

PS> Get-FerProceso -Name respaldo   # sesión elevada

  Id ProcessName MemoriaKB Ruta
  -- ----------- --------- ----
5120 respaldo         7340 C:\Ferreteria\respaldo.exe
```

El proceso es el mismo; cambió lo que la sesión puede ver. Es lo de la clase 11: un informe tiene que decir con qué cuenta se obtuvo y, en Windows, si la sesión estaba elevada.

Elevar tiene un costo: todo lo que corre en esa sesión tiene esos permisos. Antes de correr un `.ps1` elevado, fijate quién puede modificarlo, como hiciste al instalar los scripts en `/usr/local/bin`.

Queda un límite que ninguna sesión resuelve: `Get-Process` muestra los procesos **de ese momento**. No dice qué corría a las tres de la mañana.

## Para decidir sin ayuda

Caso ficticio. El sobrino propone tres informes diarios para que Marta sepa si las copias de hoy son las de siempre, las de `C:\Ferreteria`:

1. `Get-FerProceso -Name copias*`, en una sesión común, y mandarle a Marta cuántas filas salieron.
2. `Get-FerProceso -Name copias, respaldo`, en una sesión elevada, con la hora y la cuenta, y comparar cada `Ruta` con la esperada.
3. `Get-FerProceso -Name copias, respaldo | Where-Object Ruta -like 'C:\Ferreteria\*'`, en una sesión común, y mandarle solo lo que salga.

Antes del chequeo, decidí cuál firmarías y qué le escondería a Marta cada una de las otras dos.

## Para llevarte

- En PowerShell, por el pipeline pasan objetos con propiedades. Una función devuelve objetos, y el formato se pone al final.
- Un nombre exacto ausente da un error; un patrón sin coincidencias, no. Para que `catch` atienda el error de `Get-Process` hace falta `-ErrorAction Stop`.
- Una celda vacía puede ser un dato que tu sesión no puede ver. El informe tiene que decirlo y decir en qué sesión se obtuvo.
- El nombre de un proceso no dice qué programa es. La ruta acerca más, pero tampoco prueba qué hace.

> **Fuente:** que hace falta una sesión elevada para los modules de procesos ajenos, que `Path` queda vacío en una PowerShell de 32 bits ante un proceso de 64 y qué es el main module, adaptado de [Get-Process](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-process?view=powershell-7.6); que los errores dentro de una calculated property se ignoran en la mayoría de los cmdlets, de [about_Calculated_Properties](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_calculated_properties?view=powershell-7.6), y que algunos procesos del sistema no se pueden abrir, de [OpenProcess](https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/nf-processthreadsapi-openprocess). Todos de Microsoft, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción, resumen y ejemplo propio. La salida del proceso 1 es de una prueba propia con PowerShell 7.7.1 en macOS; las demás son de ejemplo, con procesos ficticios.
