# Defender los sistemas: La Percha Andariega

El laboratorio de la etapa 3 del Proyecto final integrador. Trae lo que hace falta para probar defensas en tu copia de La Percha, la que se arma en `../01-conocer-la-organizacion`. Necesitás Python 3.10 o posterior y nada más. No hace falta `sudo` ni conexión.

| Archivo | Para qué |
| --- | --- |
| `plantillas/es` | Los archivos de la entrega, vacíos |
| `caso.py` | El apoyo de tus pruebas: antes de cada una duplica la copia, abre la web en un puerto libre de `127.0.0.1` y al terminar borra todo |
| `comparar.py` | `python3 comparar.py UNA_BASE OTRA_BASE` compara dos bases, tabla por tabla y fila por fila |
| `check.sh` | `sh check.sh TU_COPIA TU_ENTREGA` revisa la entrega. Sin `sh`, por ejemplo en Windows: `py comprobar.py TU_COPIA TU_ENTREGA` |
| `despliegue/` | Un `Dockerfile`, un `compose.yaml` y una política inventada, para la parte optativa. **Son solo para leer: tienen fallas a propósito, no los uses** |

`caso.py` y `comparar.py` se copian en `etapa-3`, al lado de `percha`.

El verificador trabaja sobre duplicados. No cambia tu copia ni tu entrega:

- corre las diez tareas de uso normal;
- arma una versión inicial y corre tus pruebas en las dos: cada una tiene que fallar allá en un `assert`, no por un error, y pasar en tu copia;
- pide al menos seis defensas comprobadas de cuatro grupos, cada una con su decisión completa y un commit que exista;
- hace una copia, la restaura y la compara, y mira que tu `restauracion.txt` termine en una comparación que coincide;
- si anotaste algo sin comprobar, pide qué prueba falta y por qué.

Acepta tablas separadas con coma, punto y coma o tabulador, y las columnas en cualquier orden. **Corre el código de tus pruebas y de tu copia: usalo solo con archivos tuyos.** No sabe si una prueba mira lo que dice su nombre ni si elegiste bien: eso se valida con la lista de la práctica. Lo que no puede decidir lo marca con `mirá`.

Mantenimiento: `sh probar.sh` corre lo que publica la clase y compara sus salidas. Aplica los cambios de la solución de a uno, los vuelve a sacar, restaura copias, y comprueba que `check.sh` acepte entregas correctas, también una hecha de otra manera, y rechace las que no cumplen. Los archivos de `despliegue/` se leen y no se ejecutan. Tiene las respuestas de esta etapa: no lo uses como referencia del ejercicio.
