# Solución: la nota para instalarla

Las equivocadas son la **2**, la **4** y la **6**.

## Las tres equivocadas

**2. El programa recibió las variables al arrancar.** Lo que hagas después en una terminal no le llega. **Evidencia:** `servir.py` llama a `leer(os.environ)` una vez, antes de `serve`. **Prueba mínima:** con el servidor en el 8141, en otra terminal poner `ARREGLOS_PUERTO=8142` y pedir `/estado` en los dos puertos: contesta el 8141 y no el 8142. **Qué hacía falta:** separar el valor de la terminal del que el programa ya leyó.

**4. El valor por defecto es `0.0.0.0`, todas las direcciones.** **Evidencia:** la documentación de Waitress lo dice en `host`. **Prueba mínima, sin abrir nada:** leer esa página, o revisar el código con `laboratorio.py revisar`, que reemplaza a `serve` y mira qué recibe. Borrar la línea y levantar el servidor también lo mostraría, pero dejaría la aplicación al alcance de tu red mientras probás. **Qué hacía falta:** no tomar por garantía lo que se ve en el propio navegador, que es igual en los dos casos.

**6. En la terminal de siempre siguen puestas las variables.** Un README que no las nombra parecería completo. **Evidencia:** la afirmación 1 de esta misma nota. **Prueba mínima:** borrar del README los tres `export`, clonar y seguirlo en la terminal donde ya los corriste: anda. En una terminal nueva: `Falta ARREGLOS_DATABASE, …`. **Qué hacía falta:** contar entre lo que trae tu máquina también a la terminal.

## Las correctas que se les parecen

- **1** es correcta y explica por qué la 2 y la 6 no lo son: la terminal le pasa sus variables a lo que arranca, en ese momento.
- **3** es correcta: `leer` termina el programa antes de `serve`.
- **5** es correcta: Git ignora `*.db`, así que el clon no la trae. Lo mismo pasa con `.venv`.
- **7** es correcta: `/estado` lee una fila. Un disco lleno, o un archivo que no se puede escribir, deja leer y no deja guardar.
- **8** es correcta: es la parte 5 de la práctica.
- **9** es correcta: el nombre está en la terminal del servidor, no en la página.

Los atajos no sirven: la 1 y la 2 hablan de lo mismo y una es correcta, la 3 y la 5 son correctas las dos, y las equivocadas no son ni las más largas ni las más cortas.

> **Fuente:** `host`, de [Arguments to waitress.serve](https://docs.pylonsproject.org/projects/waitress/en/stable/arguments.html), de Pylons Project, que solo se enlaza. El caso es propio.
