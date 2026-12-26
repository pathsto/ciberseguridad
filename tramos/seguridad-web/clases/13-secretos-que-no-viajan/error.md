# El informe de cierre

Caso ficticio. Alguien hizo toda la práctica: revocó las cuatro claves, comprobó cada rechazo, emitió tres nuevas, arregló la aplicación, escribió las pruebas y armó `limpio/`. Todo eso está bien hecho. Después dejó este informe para el equipo. **Tres de las nueve notas están equivocadas**: dicen algo falso, o sacan una conclusión que no sale de lo que cuentan.

Decidí si cada una es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué correrías y qué esperás ver. Para las correctas, escribí qué la sostiene.

> **Informe de cierre**
>
> 1. Al revocar `avisos`, el taller dejó de mandar mensajes hasta que tuvo la clave nueva. Era de esperar: el programa seguía usando la anterior.
> 2. Revocar `respaldo` fue un exceso de cuidado. El archivo se había borrado antes, así que esa clave ya no se podía leer.
> 3. En `limpio/` no queda en ningún commit ninguna de las claves que se escaparon. En la copia de Tomás siguen estando tres.
> 4. La clave de `repuestos` nunca estuvo en un commit. Igual había que cambiarla, porque el registro la mostraba entera.
> 5. `tlr_CAMBIAR_ESTA_CLAVE` está en el repositorio, a la vista. No hay que revocarla: el servicio nunca la emitió.
> 6. Después del arreglo, el detector no encuentra claves del servicio en `repo/`. Entonces los archivos de hoy no tienen secretos.
> 7. Nombrar `claves.env` en `.gitignore` no lo saca de los commits viejos. Acá no hizo falta, porque nunca había entrado en uno.
> 8. La prueba que recorre las respuestas pasa. Con eso queda probado también que el registro no muestra ninguna clave.
> 9. El navegador ya no recibe la clave de `turnos`. Los horarios los pide el servidor del taller, y la ruta exige haber entrado.

Con este informe, el equipo va a decidir qué hacer la próxima vez que se escape una clave.
