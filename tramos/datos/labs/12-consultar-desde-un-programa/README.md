# Consultar desde un programa

El laboratorio de la clase 12 de Datos y bases de datos. Necesitás Python 3.10 o posterior, con SQLite 3.37 o posterior, que ya viene adentro. No hace falta `sudo`, conexión ni instalar una base. El caso y los datos son ficticios.

1. Copiá los programas de `inicial/` a una carpeta tuya, por ejemplo `datos12`, y trabajá ahí. La práctica dice qué hace cada uno.
2. `python3 crear_base.py` arma `agrupacion.db` de cero en esa carpeta. Si ya existía, la reemplaza.
3. Cuando tengas las seis funciones de `prestamos.py`, corré `sh check.sh CARPETA`. Sin `sh`, por ejemplo en Windows: `py comprobar.py CARPETA`.

Qué espera de `prestamos.py`:

- `abrir(ruta)`: una conexión con las claves foráneas activadas.
- `buscar_socio(con, apellido)`: una lista de `(id, nombre, apellido)` con ese apellido exacto, ordenada por `id`.
- `registrar_prestamo(con, socio_id, equipo_id, nota)`: guarda el préstamo y descuenta uno, o no guarda nada y deja salir `IntegrityError`. Devuelve el `id` del préstamo.
- `abrir_solo_lectura(ruta)`: una conexión que no puede escribir.
- `equipos_disponibles(ruta, minimo)`: una lista de `(nombre, disponibles)`, ordenada por nombre.
- `socios_ordenados(con, columna)`: una lista de `(id, nombre, apellido)`, por `nombre` o por `apellido` y, si empatan, por `id`. Con otro texto, `ValueError`.

El verificador usa bases propias, en una carpeta temporal. Si dejaste líneas sueltas en `prestamos.py`, fuera de las funciones, también se ejecutan y pueden cambiar tu base: sacalas antes. Cada renglón empieza con `bien` o con `FALLA`. Un «Todo bien» no comprueba tus predicciones ni tus explicaciones.

Mantenimiento: `sh probar.sh` toma los programas publicados en la clase, los corre, compara sus salidas con las de la solución y comprueba que `check.sh` acepte esa solución y rechace doce versiones que no cumplen. Tiene las respuestas: no lo uses como referencia del ejercicio.
