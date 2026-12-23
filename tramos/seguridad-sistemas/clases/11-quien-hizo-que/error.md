# La hoja para leer los registros

Caso ficticio. La fundición quiere una hoja corta para quien tenga que mirar los registros cuando algo cambia. Alguien le pidió a un asistente que la escribiera a partir de este laboratorio. La hoja está escrita para esta clase. Es ordenada y suena segura. **Tres de las nueve afirmaciones están equivocadas.**

Para cada una que marques, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: un comando o un registro del laboratorio, y qué esperás ver. Para las correctas, escribí qué las sostiene. No hace falta correr nada: alcanza con escribir la prueba.

> **Cómo leer los registros de la fundición**
>
> 1. Cuando `tee` abre la planilla con `sudo`, el evento dice `uid=root` y conserva el auid de la sesión que lo pidió.
> 2. Un ingreso fallido por SSH no tiene auid, porque no llegó a abrirse una sesión.
> 3. Si un evento con la clave `aleaciones` dice `success=yes`, el contenido de la planilla cambió.
> 4. `journalctl _COMM=sudo` deja afuera un mensaje que mandó `logger`, aunque diga llamarse `sudo`.
> 5. Si desde la sesión de maia se pasa a la cuenta de Bruno con `su`, los eventos siguen diciendo `auid=maia`.
> 6. Un cambio con `auid=unset` es señal de que alguien tocó el registro.
> 7. Con `auid=maia` y la sesión unida a su ingreso, sabemos que Maia estaba sentada ahí.
> 8. El evento de audit dice qué programa abrió la planilla, pero no qué renglón le agregó.
> 9. Si los registros salen a otro equipo en el momento, los que llegaron antes de que alguien consiguiera root acá siguen valiendo, mientras ese permiso no sirva allá.

La hoja se va a usar el día que haya un problema: lo que no corrijas, alguien lo va a usar para acusar.
