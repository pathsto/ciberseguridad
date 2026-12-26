# El informe de las bicicletas

**Caso ficticio.** Una cooperativa alquila bicicletas. De su planilla de reservas desaparecieron dos. Esto es **todo lo que se sabe**:

1. El lunes 2 de noviembre de 2026 a las 9:00 alguien nota que faltan dos reservas en la planilla compartida. No se sabe desde cuándo.
2. El martes 3 a las 16:20, Inés baja a un pendrive vacío la planilla, `reservas.csv`, y el registro de cambios, `cambios.log`. A las 16:30 calcula los hashes con SHA-256. Guarda la lista en el pendrive e imprime una igual.
3. La hoja impresa queda desde ese momento en un cajón con llave que solo abre Inés. El viernes sigue igual.
4. Del pendrive hay una hoja de pases con dos renglones. No hay más anotaciones:

   | Fecha | Hora | Huso | De | A |
   | --- | --- | --- | --- | --- |
   | 2026-11-04 | 10:00 | UTC−3 | Inés | Olga |
   | 2026-11-06 | 10:30 | UTC−3 | Pablo | Inés |

5. El viernes 6 a las 11:00, Inés recalcula los hashes. Se muestran los primeros cuatro signos; los que se ven iguales son iguales enteros:

   | Archivo | Hoja impresa | Lista del pendrive | Recalculado el viernes |
   | --- | --- | --- | --- |
   | `reservas.csv` | `4c1e` | `4c1e` | `4c1e` |
   | `cambios.log` | `9a07` | `d352` | `d352` |

6. El pendrive no tiene clave: quien lo tiene puede leer y escribir.

Alguien de la cooperativa escribió este informe. **Tres de las nueve afirmaciones están equivocadas.** Una afirmación está equivocada si contradice lo que se sabe, o si da por cierto algo que con esos seis puntos no se puede saber.

> **Informe del pendrive**
>
> 1. El contenido de `reservas.csv` el viernes a las 11:00 es el mismo que el martes a las 16:30.
> 2. Los dos archivos coinciden con la lista del pendrive, así que ninguno cambió desde el martes.
> 3. La hoja impresa y la lista del pendrive no coinciden en `cambios.log`, así que la lista del pendrive se cambió después de imprimir la hoja.
> 4. El hash del martes muestra que `reservas.csv` estaba igual el lunes a las 9:00.
> 5. Los hashes no dicen quién sacó las dos reservas de la planilla ni cuándo.
> 6. Olga recibió el pendrive el miércoles a las 13:00 UTC.
> 7. La hoja de pases muestra quién tuvo el pendrive en cada momento, desde el miércoles hasta el viernes.
> 8. Pablo tuvo el pendrive en algún momento antes del viernes a las 10:30, y eso no muestra que haya cambiado `cambios.log`.
> 9. Con la hoja impresa sola no se puede recuperar lo que decía `cambios.log` el martes.

Para cada afirmación, decidí si está bien. Si está equivocada, escribí **el punto que lo muestra** y corregila con el menor cambio posible. Si está bien, anotá qué la sostiene.
