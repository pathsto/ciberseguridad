# Solución: la guía de las dependencias

Las equivocadas son la **3**, la **6** y la **8**.

## Las tres equivocadas

**3. No instala ninguno.** Con un solo hash en la lista, pip se los exige a todos y termina con error. **Evidencia:** en la parte 4, la carpeta `aparte` quedó vacía, y la documentación lo llama «all-or-nothing», todo o nada. **Prueba mínima:** en un entorno vacío, instalar con `sin-uno.txt` y correr `pip freeze`: no muestra nada. **Qué hacía falta:** leer si la salida termina en `ERROR` o en `Successfully installed`.

**6. Lo ya instalado no se vuelve a comprobar.** pip ve la versión, contesta `Requirement already satisfied` y no mira ningún archivo. **Evidencia:** en la parte 4, `sin-uno.txt` pasó sin error en `venv-2`. **Prueba mínima:** en una copia de la lista, cambiar un hash por 64 ceros e instalar dos veces: en el entorno lleno termina bien; en uno vacío, `DO NOT MATCH THE HASHES`. **Qué hacía falta:** preguntarse qué archivo pudo haber comparado.

**8. La última cifra también cambia respuestas.** **Evidencia:** las dos salidas de `mirar.py` sin tocar `app.py`: el número de 5000 cifras pasó de 500 a 404, y el formulario de 600 kB, de 413 a 422. **Prueba mínima:** correr `mirar.py` en `venv-2` y en `venv-3`, con el `app.py` de antes. Con el límite puesto queda una diferencia, la del número. **Qué hacía falta:** leer las notas y no el número.

## Las correctas que se les parecen

- **1 y 2** son correctas las dos, y hablan de cosas distintas: qué versión llega y qué archivo llega.
- **4** es correcta. Que haya varios hashes para un paquete no contradice que cada paquete necesite el suyo.
- **5** es correcta: reconoce el archivo, no lo juzga. La 6 falla en otro lado: en cuándo se hace la comparación.
- **7** es correcta, y se parece a la 8: las dos dicen «no nos cambia nada». La 7 da una razón que se puede comprobar, buscando `session` en el código. La 8 la deduce de un número.
- **9** es correcta: Git devuelve el archivo; el entorno no está en Git.

Los atajos no sirven: hay pares con las dos correctas, la 3 no tiene pareja y las equivocadas no son las más largas ni las más cortas.

> **Fuente:** «Hash-checking Mode», en [Secure installs](https://pip.pypa.io/en/stable/topics/secure-installs/), de Python Packaging Authority, [MIT](https://github.com/pypa/pip/blob/main/LICENSE.txt), y las notas de [Flask](https://flask.palletsprojects.com/en/stable/changes/) y [Werkzeug](https://werkzeug.palletsprojects.com/en/stable/changes/), de Pallets, BSD-3-Clause. El caso es propio.
