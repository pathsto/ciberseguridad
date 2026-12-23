# Las notas de la huerta

Caso ficticio. Quien cuidaba los archivos de la huerta dejó estas notas para la próxima persona. Hablan del repositorio de las lecturas, con esta historia:

```text
cf980f5 Ignorar la lista de teléfonos
b69a00d Volver el riego a las 18: terminó el calor
1503cd6 Sumar la compostera nueva
2741863 Sumar a Irene como suplente
0dc7ed6 Pasar el riego a las 19 por el calor
7cec0f2 Sumar la carretilla donada
f4f9fad Corregir quién riega los miércoles
0bde706 Anotar turnos, herramientas y teléfonos
```

Está en `trabajo/huerta`, con los mismos números. `telefonos.txt` entró en el primer commit y sigue registrado; `.gitignore` tiene una sola línea, `telefonos.txt`. La rama `compost` ya está unida a `main`, y no hay nada sin guardar. **Cada nota parte de ese estado.**

**Tres de las nueve notas están equivocadas.**

Para cada nota, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: pocas órdenes, sobre una copia. `cp -R trabajo/huerta trabajo/prueba`, desde la carpeta del laboratorio, hace una. Decí qué esperás que dé y, si lo corriste, qué dio. Para las correctas, escribí qué las sostiene.

> **Notas**
>
> 1. `git show 0dc7ed6` muestra una línea que sale y una que entra. Ese commit cambió solo la hora del riego.
> 2. No hay que borrar la rama `compost` con `git branch -d compost`: `main` perdería la compostera.
> 3. El commit `b69a00d` devolvió la hora a las 18 y dejó a Irene como suplente, aunque ella entró después del cambio que se deshizo.
> 4. Si vuelve el calor, `git revert b69a00d` pone otra vez el riego a las 19. La historia no pierde ningún commit: suma uno.
> 5. Si creo un archivo `telefonos-2.txt`, `git status` lo va a nombrar. La línea de `.gitignore` no lo cubre.
> 6. Preparé una línea nueva de `herramientas.txt` y después escribí otra en el mismo archivo. `git commit -m` va a guardar las dos.
> 7. `telefonos.txt` está en `.gitignore` desde el último commit. Si cambio un interno, `git status` no lo va a nombrar.
> 8. Cambié `turnos.txt`, corrí `git add turnos.txt` y ahora `git diff` no muestra nada. El cambio no se perdió: aparece con `git diff --staged`.
> 9. Si preparé `turnos.txt` y me arrepentí, `git restore --staged turnos.txt` lo saca de la preparación, y lo que escribí sigue en el archivo.

La próxima persona va a trabajar con estas notas: lo que no corrijas, lo va a creer.
