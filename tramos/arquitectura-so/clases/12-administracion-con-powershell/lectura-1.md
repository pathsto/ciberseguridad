# De una línea a una función

## La pregunta de cada mañana

Caso ficticio. En la computadora del mostrador de la ferretería, con Windows, `copias.exe` guarda los archivos del negocio, como en la clase 6. Marta quiere saber cada mañana si está corriendo y cuánta memoria usa. El sobrino abre **PowerShell**, la shell de administración que viene con Windows, y escribe:

```powershell
Get-Process -Name copias
```

`Get-Process` es un **cmdlet**, un comando propio de PowerShell. Los cmdlets se llaman con un verbo y un sustantivo: `Get` solo consulta, `Stop` detiene. `-Name` es un **parámetro**, y `copias`, su valor. El nombre va sin `.exe`: la propiedad que guarda el nombre del proceso no incluye la extensión ni la ruta.

## Objetos, no texto

En Bash, el `|` le pasa **texto** al comando siguiente. En PowerShell le pasa **objetos**: cada proceso es un objeto con **propiedades** que tienen nombre y valor, como `Id`, `ProcessName` o `WorkingSet64`, el working set («conjunto de trabajo») de la clase 6, en bytes. La tabla que ves en la pantalla se arma recién al final, para mostrarla. Una serie de comandos unidos con `|` se llama **pipeline**.

Por eso no hace falta recortar columnas. Esta línea elige los procesos que usan más de 50 MB:

```powershell
Get-Process | Where-Object WorkingSet64 -gt 50MB
```

`Where-Object` mira la propiedad de cada objeto y deja pasar los que cumplen. `-gt` es «mayor que» (*greater than*), y `50MB` es un número: 52 428 800. No importa si la pantalla muestra esa columna, ni en qué unidad.

## Un caso resuelto: `Get-FerProceso`

El sobrino no quiere reescribir la línea cada mañana. La guarda en una **función**, dentro de un archivo `procesos.ps1`:

```powershell
function Get-FerProceso {
    [CmdletBinding()]
    param (
        [Parameter(Mandatory)]
        [string[]]$Name
    )
    Get-Process -Name $Name |
        Select-Object -Property Id, ProcessName,
            @{ Name = 'MemoriaKB'; Expression = { [int]($_.WorkingSet64 / 1KB) } }
}
```

Parte por parte:

1. **`function Get-FerProceso { ... }`** le pone nombre al bloque. Verbo aprobado, `Get`, porque solo consulta; y el prefijo `Fer`, para no chocar con un comando que ya exista.
2. **`param ( ... )`** declara los parámetros. Se llama `$Name`, igual que en `Get-Process`: quien conoce el cmdlet ya sabe usar la función.
3. **`[string[]]`** es el tipo: un array de strings, o sea, una lista de textos. Permite pedir `-Name copias, caja`. Con `[string]`, sin los corchetes de adentro, dos nombres darían un error.
4. **`[Parameter(Mandatory)]`** lo hace obligatorio. Si falta, PowerShell lo pide antes de ejecutar el cuerpo. Es la comprobación de `$#` de la clase 11, pero declarada en lugar de programada.
5. **`[CmdletBinding()]`** la convierte en una **advanced function**: recibe los parámetros comunes a todos los cmdlets, como `-ErrorAction`, de la próxima lectura.
6. **`Select-Object`** devuelve objetos nuevos, solo con las propiedades pedidas. La que está entre `@{ }` es una **calculated property**: `Name` es cómo se llama y `Expression`, cómo se obtiene. `$_` es el objeto que está pasando, y `/ 1KB` divide por 1024.

La función no tiene `return`: en PowerShell, lo que produce cada línea y nadie guarda sale como resultado.

## Usarla

```text
PS> . .\procesos.ps1
PS> Get-FerProceso -Name copias, caja

  Id ProcessName MemoriaKB
  -- ----------- ---------
4172 caja            64220
6248 copias           5832
6904 copias           5740

PS> Get-FerProceso -Name copias, caja | Where-Object MemoriaKB -gt 5800

  Id ProcessName MemoriaKB
  -- ----------- ---------
4172 caja            64220
6248 copias           5832
```

`caja` sale primero aunque la pediste segunda: `Get-Process` ordena lo que encuentra por nombre y, si el nombre se repite, por `Id`.

**De dónde salen las salidas de esta clase.** Son de ejemplo: los procesos de la ferretería no existen. Las funciones se ejecutaron con PowerShell 7.7.1 en macOS, con un reemplazo de `Get-Process` que devuelve esos datos ficticios. El orden de las filas se comprobó con el `Get-Process` real de esa versión. No se probaron en Windows ni con Windows PowerShell 5.1, la versión que viene instalada: si usás Windows, comprobalo y anotá cualquier diferencia.

La primera línea tiene **dos puntos**: uno solo, un espacio y la ruta. Un script corre en su propio **scope**, el espacio donde existen sus variables y funciones, y lo que crea ahí desaparece cuando termina. El punto del principio, que se llama **dot sourcing**, lo ejecuta en el scope de tu sesión, y la función queda disponible. El `.\` dice que el archivo está en la carpeta actual.

En Windows, además, la **execution policy** puede impedir que corra un `.ps1`. `Get-ExecutionPolicy` dice cuál rige. Es una ayuda contra descuidos, no una barrera de seguridad: la documentación aclara que se saltea pegando el contenido en la consola. Eso mismo podés hacer con tu función para la práctica, sin cambiar la execution policy.

## La tabla va al final

El sobrino prueba una variante que termina en `| Format-Table`, «para que salga prolija». Sola, muestra lo mismo. Pero al filtrarla:

```text
PS> Get-FerProceso -Name copias, caja | Where-Object MemoriaKB -gt 5800
PS>
```

Nada, y ningún error. `Format-Table` reemplaza los objetos por instrucciones para dibujar una tabla, que ya no tienen la propiedad `MemoriaKB`. La regla: **una función devuelve objetos; el formato lo elige quien la llama**, al final del pipeline.

> **Fuente:** la estructura de la función, los verbos aprobados, el prefijo, `param`, el tipo `[string[]]`, `Mandatory` y `CmdletBinding` se adaptaron de [PowerShell 101, capítulo 9, «Functions»](https://learn.microsoft.com/en-us/powershell/scripting/learn/ps101/09-functions?view=powershell-7.6), y que el formato va al final, del [capítulo 5](https://learn.microsoft.com/en-us/powershell/scripting/learn/ps101/05-formatting-aliases-providers-comparison?view=powershell-7.6), del libro de Mike F. Robbins en Microsoft Learn. `Get-Process` y sus propiedades en bytes, de [Get-Process](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-process?view=powershell-7.6); que el nombre no incluye `.exe` ni la ruta, de [Process.ProcessName](https://learn.microsoft.com/en-us/dotnet/api/system.diagnostics.process.processname); las calculated properties, de [about_Calculated_Properties](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_calculated_properties?view=powershell-7.6); el resultado sin `return`, de [about_Return](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_return?view=powershell-7.6); el scope y el dot sourcing, de [about_Scripts](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_scripts?view=powershell-7.6), y la execution policy, de [about_Execution_Policies](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_execution_policies?view=powershell-7.6). Todos de Microsoft, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción, resumen y ejemplo propio. El orden por nombre y por `Id` se observó en una prueba propia con PowerShell 7.7.1 en macOS y se confirmó en el [código de `Get-Process`](https://github.com/PowerShell/PowerShell/blob/v7.7.1/src/Microsoft.PowerShell.Commands.Management/commands/management/Process.cs), de licencia MIT, que solo se enlaza. El caso, la función y las salidas son propios.
