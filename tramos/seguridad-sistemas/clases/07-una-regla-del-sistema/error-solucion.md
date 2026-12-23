# Solución: la nota de traspaso

Las equivocadas son la **2**, la **5** y la **7**.

## Las tres equivocadas

**2. El permiso del dueño no reemplaza al del perfil.** Hacen falta los dos, y `chmod` cambia solo uno. **Qué la refuta:** el punto 5 de la parte 4. Con `ubicaciones.csv` abierto a todas las cuentas, `resumen.py` siguió sin leerlo. **Prueba mínima:** un perfil en enforce sin ese archivo, `chmod 644` y correr el programa: `Permission denied`, con su renglón `DENIED`. Además, el `chmod` lo abre para todas las cuentas y todos los programas sin perfil. **Qué hacía falta:** preguntarse cuál de los dos dijo que no.

**5. Sin renglones nuevos no quiere decir completo.** El registro muestra lo que corrió esa vez, y el kernel descarta avisos cuando son muchos. Una regla `deny` tampoco deja renglón. **Qué la refuta:** la primera vuelta de la práctica no mostró el `rename_src` que apareció en la segunda. **Prueba mínima:** agregar en complain las reglas de una corrida, y después hacer que el programa use algo que esa vez no usó: aparece un renglón. **Qué hacía falta:** separar «no lo vi» de «no existe».

**7. El enlace lleva a la misma ruta.** El kernel llega al archivo original, y esa es la ruta que compara. **Qué la refuta:** `atajo.py`, en la parte 5, no pudo leer los nidos. **Prueba mínima:** `ln -s` al programa y correr el enlace: el perfil lo frena. Con `cp` en lugar de `ln -s`, no. **Qué hacía falta:** distinguir otro nombre que apunta al archivo de otro archivo.

## Las correctas que se les parecen

- **1** es correcta: lo que no se nombra se niega, también para root.
- **3** es correcta y es el otro lado de la 2: el perfil tampoco reemplaza al dueño. Es lo que pasó con `prestado.tif`.
- **4** es correcta: `deny` frena en los dos modos. Lo demás, durante ese rato, pasa.
- **6** es correcta y se parece a la 7: también cambia la forma de arrancarlo. Pero ahí se ejecuta `python3`, que tiene otra ruta.
- **8** es correcta: el perfil se aplica al ejecutar. Si el programa ya hubiera nacido confinado, un cambio le llegaría sin reiniciar.
- **9** es correcta: por eso el perfil no reemplaza a cuidar quién es root.
