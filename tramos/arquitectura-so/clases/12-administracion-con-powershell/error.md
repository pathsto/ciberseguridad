# La guía rápida del sobrino

Caso ficticio. El sobrino le dejó a Tomás esta guía para consultar procesos en la computadora del mostrador. Está ordenada y suena segura. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta**, de la clase o de la documentación, y **la prueba mínima** que la mostraría: una línea de PowerShell, qué esperaría ver quien escribió la guía y qué saldría en realidad. No hace falta ejecutarla. Para las correctas, escribí qué las sostiene.

> **Guía rápida de procesos con PowerShell**
>
> 1. `Get-Process | Where-Object WorkingSet64 -gt 50MB` compara el valor de la propiedad, en bytes, aunque la tabla de la pantalla muestre la memoria en otra unidad.
> 2. `Get-Process -Name COPIAS` y `Get-Process -Name copias` traen lo mismo: el nombre no distingue mayúsculas de minúsculas.
> 3. `Get-Process -Name copias.exe` y `Get-Process -Name copias` traen lo mismo: PowerShell descarta la extensión, y por eso el listado muestra los nombres sin `.exe`.
> 4. Para usar en la consola una función guardada en `procesos.ps1`, hay que cargarla con `. .\procesos.ps1`; si falta el primer punto, el script corre y la función no queda.
> 5. Conviene terminar la función con `Format-Table`: la salida queda prolija, y quien la llame puede seguir filtrando por las columnas que ve.
> 6. `try { Get-Process -Name impresora } catch { 'no está' }` no escribe «no está»: sin `-ErrorAction Stop`, ese error no llega al `catch`.
> 7. `Get-Process -Name impre*` no da error si ningún nombre coincide: una función que quiera avisarlo tiene que contar cuántos procesos recibió.
> 8. Con `-ErrorAction SilentlyContinue`, un nombre mal escrito y un programa cerrado dejan el mismo resultado: nada en la pantalla.
> 9. Si `Path` aparece vacío, el proceso no salió de un archivo del disco: hay que tratarlo como sospechoso.

Tomás va a usar esta guía para el informe de mañana: lo que no corrijas, lo va a creer.
