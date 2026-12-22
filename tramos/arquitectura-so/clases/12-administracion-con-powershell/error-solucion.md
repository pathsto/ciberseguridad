# Solución: la guía rápida del sobrino

Las equivocadas son la **3**, la **5** y la **9**.

## Las tres equivocadas

**3. `copias.exe` no trae lo mismo que `copias`.** Es verdad que el listado muestra los nombres sin `.exe`, porque la propiedad `ProcessName` no incluye la extensión. Pero `-Name` compara contra esa propiedad y no le saca nada a lo que vos escribís: ningún proceso se llama `copias.exe`. **Prueba mínima:** `Get-Process -Name powershell.exe` desde una consola de Windows PowerShell. Quien escribió la guía esperaría una fila; sale `Cannot find a process with the name "powershell.exe"`. En la prueba propia, con PowerShell 7.7.1 en macOS, `-Name pwsh.exe` dio ese error mientras `pwsh` estaba corriendo. **Qué hacía falta para darse cuenta:** el dato es cierto; la conclusión supone una corrección que nadie hace. Es grave porque el error es idéntico al de un programa cerrado.

**5. Después de `Format-Table` ya no se puede filtrar.** La tabla se ve igual, pero lo que sale de la función son instrucciones de formato, no procesos. **Prueba mínima:** `Get-Process | Format-Table Id, WorkingSet64 | Where-Object WorkingSet64 -gt 0`. Se esperarían casi todos los procesos; no sale ninguno, y tampoco un error. **Qué hacía falta:** separar lo que se ve de lo que pasa por el pipeline. El formato va al final, y lo pone quien llama a la función.

**9. Un `Path` vacío no dice que falte el archivo.** Puede ser un proceso de otra cuenta visto desde una sesión sin elevar, un proceso del sistema que no se deja abrir o una PowerShell de 32 bits ante un proceso de 64. **Prueba mínima:** `Get-Process | Where-Object { -not $_.Path }` en una sesión común y en una elevada. Si la afirmación fuera cierta, la lista sería la misma; lo esperable, por la documentación, es que se achique, porque los archivos estaban y la sesión no los veía. Es el caso de `respaldo` en los listados A y B. **Qué hacía falta:** preguntarse qué otra cosa produciría la misma celda vacía.

## Las correctas que se les parecen

- **2** parece la pareja de la 3, y es correcta: la comparación no distingue mayúsculas. Que una diferencia no importe no quiere decir que ninguna importe.
- **1** es correcta: el filtro mira la propiedad del objeto. No tiene el defecto de la 5 porque ahí no hubo ningún `Format-Table` antes; la tabla se arma al final.
- **6, 7 y 8** hablan de lo mismo, no traer nada, y las tres son correctas. En la 6, el error existe pero es non-terminating: aparece el mensaje rojo y `catch` no corre. En la 7, no hay error. En la 8, hay error y se lo ocultó.
- **8** se parece a la 9 porque las dos parten de un vacío. La diferencia es que la 8 dice que no se pueden distinguir dos causas, y la 9 elige una sin evidencia.
- **4** es correcta: sin el punto, el script crea la función en su propio scope, que desaparece al terminar.

Atajos que no funcionan acá: del par 2 y 3, solo una está mal, pero en el grupo 6, 7 y 8 no hay ninguna, y la 5 y la 9 no tienen pareja. Por el largo tampoco: la 9 es de las más cortas y la 3, de las más largas.

> **Fuente:** `ProcessName` sin extensión, de [Process.ProcessName](https://learn.microsoft.com/en-us/dotnet/api/system.diagnostics.process.processname); que los comandos de formato no se pueden pasar a la mayoría de los otros, de [PowerShell 101, capítulo 5](https://learn.microsoft.com/en-us/powershell/scripting/learn/ps101/05-formatting-aliases-providers-comparison?view=powershell-7.6); las causas de un `Path` vacío, de [Get-Process](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-process?view=powershell-7.6) y [OpenProcess](https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/nf-processthreadsapi-openprocess). Todos de Microsoft, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción y resumen. La guía y las pruebas son propias.
