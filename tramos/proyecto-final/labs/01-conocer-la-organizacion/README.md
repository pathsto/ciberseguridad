# Conocer la organización: La Percha Andariega

El laboratorio de la etapa 1 del Proyecto final integrador, y la organización que usan las otras etapas: una asociación ficticia que presta vestuario, con una web, una base SQLite, una carpeta compartida, copias y un agente simulado. Necesitás Python 3.10 o posterior y nada más. No hace falta `sudo` ni conexión. Las personas, los datos y las claves son inventados.

1. `python3 preparar.py --numero 27 --destino CARPETA` arma tu copia. El mismo número da la misma copia. Si la carpeta existe, no la toca; `--forzar` la borra y la arma de nuevo.
2. En tu copia, empezá por `ficha.md`. `python3 web/servir.py` abre la web, y `python3 uso_normal.py`, en otra terminal, corre las diez tareas de una semana normal. `python3 uso_normal.py --levantar` hace las dos cosas.
3. `plantillas/es` tiene los archivos de la entrega, vacíos.
4. `sh check.sh TU_COPIA TU_ENTREGA` revisa la entrega. Sin `sh`, por ejemplo en Windows: `py comprobar.py TU_COPIA TU_ENTREGA`.

La web escucha solo en `127.0.0.1`, en el puerto 8040. Para usar otro, cambiá el renglón `web` de `conexion.json` o armá la copia con `--puerto`. **Tiene fallas puestas a propósito: no la publiques ni la conectes a una red.** Los avisos del agente se guardan en un archivo y no se mandan a nadie. No hay ningún modelo.

El verificador corre las diez tareas sobre un duplicado y después mira que tu entrega encaje:

- cada punta de una flecha está en el inventario, y alguna flecha cruza un límite;
- cada evidencia empieza con un archivo que existe en tu copia o en tu entrega;
- la tabla de accesos tiene al menos doce filas, con algún `no`;
- el acuerdo tiene sus siete partes escritas, y hay algo anotado en lo que no se sabe.

Acepta tablas separadas con coma, punto y coma o tabulador, y las columnas en cualquier orden. No sabe si lo que escribiste es cierto ni si falta algo: eso se valida con la lista de la práctica.

Si escribís otra etapa, los nombres de archivos, tablas, herramientas y puertos están en `NOMBRES.md`.

Mantenimiento: `sh probar.sh` arma copias, abre la web en `127.0.0.1`, corre lo que publica la clase y compara sus salidas. También comprueba que cada tarea del uso normal falle si se rompe lo que mira, que existan las fallas puestas a propósito, que se puedan arreglar sin cortar el uso normal, y que `check.sh` acepte entregas correctas y rechace las que no cumplen. Tiene las respuestas de esta etapa y adelanta arreglos de la 3 y la 4: no lo uses como referencia del ejercicio.
