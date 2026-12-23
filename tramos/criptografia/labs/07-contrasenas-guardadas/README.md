# Contraseñas guardadas

Comprueba el `cuentas.py` que escribís en la parte 5 de la práctica. Usa cuentas inventadas en la memoria del programa: no se conecta a nada, no guarda nada y no prueba contraseñas de nadie. No hace falta `sudo`.

1. Escribí tus programas en una carpeta tuya, por ejemplo `vitrales07`, con el entorno virtual activado como explica la práctica. Anotá qué renglones esperás que fallen.
2. Descargá este repositorio: en [su página](https://github.com/pathsto/ciberseguridad), «Code» y después «Download ZIP». Descomprimilo adentro de `vitrales07`.
3. Desde `vitrales07`, corré:

   ```sh
   python ciberseguridad-main/tramos/criptografia/labs/07-contrasenas-guardadas/comprobar.py .
   ```

   El punto del final es «esta carpeta»: ahí busca `lenta.py` y `cuentas.py`. En macOS y Linux también sirve `sh check.sh`, con la carpeta al lado.
4. Cada renglón empieza con `bien` o con `FALLA`. Tarda menos de un minuto.

Qué espera de `cuentas.py`:

- `alta(tabla, usuario, contrasena, costo)` agrega a `tabla` un registro con `costo`, `salt` y `resultado`. Los dos últimos, en hexadecimal.
- `ingresar(tabla, usuario, contrasena, costo_actual)` devuelve `True` o `False`, y sube el costo del registro cuando corresponde.

Un «Todo bien» no comprueba tus predicciones ni tus explicaciones. Tampoco dice que el programa esté listo para un sistema real.

Mantenimiento: `sh probar.sh` instala `cryptography` en un entorno temporal, corre los programas publicados por las dos rutas y comprueba que `check.sh` acepte la solución y rechace ocho versiones que no cumplen. Necesita conexión y tiene las respuestas: no lo uses como referencia del ejercicio.
