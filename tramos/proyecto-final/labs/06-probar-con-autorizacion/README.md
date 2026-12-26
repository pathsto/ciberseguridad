# Probar con autorización lo que defendiste: La Percha Andariega

El laboratorio de la etapa 6 del Proyecto final integrador. Corre tus pruebas sobre la versión inicial del caso y sobre tu copia defendida, y anota cada corrida. Necesitás Python 3.10 o posterior y nada más: ni `sudo`, ni conexión, ni un modelo. Trabaja sobre la carpeta `proyecto` de las etapas anteriores.

**Todo ocurre en duplicados de tu copia, con la web en `127.0.0.1`.** Ningún programa de acá recorre direcciones ni puertos. No lo apuntes a otra cosa: la autorización de la ficha vale solo para tu copia.

Desde `proyecto`:

1. `python3 ronda.py inicial` corre `etapa-6/pruebas.py` en la versión inicial, recién armada con el mismo número que tu copia. `python3 ronda.py percha` la corre en tu copia. También sirve con otra carpeta, como `ensayo`. Con `--solo test_ALGO` corre una sola prueba, y con `--pruebas ARCHIVO`, otro archivo.
2. `sh check.sh percha etapa-6` revisa la entrega. Sin `sh`, por ejemplo en Windows: `py comprobar.py percha etapa-6`.

Cada prueba termina de una de tres maneras: `ENCONTRÓ`, `nada` o `NO CORRIÓ`. La tercera no dice nada del sistema: la prueba no llegó a mirar.

`ronda.py` suma un renglón por prueba a `etapa-6/bitacora.csv` y deja en `etapa-6/registros` lo que cada prueba escribió en los cinco registros del caso.

- `ficha.md` tiene las 6 horas y lo que cuesta cada arreglo. `arreglos.csv` repite los costos.
- `apoyo.py` es la base de tus pruebas. Reutiliza `caso.py`, de la etapa 3.
- `ejemplo.py` y `ejemplo.md` son la quinta prueba, resuelta, con su hallazgo.
- `plantillas/es` tiene los archivos de la entrega.

El verificador trabaja sobre duplicados: tu copia no cambia. Comprueba:

- que las reglas tengan sus siete partes;
- que haya al menos cuatro pruebas de los tipos que pide la etapa, que salgan de tus escenarios y que den hoy lo que dice la tabla;
- que lo que dice `defendida` esté en la bitácora;
- que cada prueba haya encontrado algo al menos una vez;
- que cada hallazgo tenga sus cinco partes, nombre su prueba y tenga una decisión;
- que los arreglos entren en 6 horas y que su prueba ya no encuentre nada;
- que el uso normal pase.

Un `mirá` no frena. No sabe si una prueba se quedó corta, si la causa que escribiste es la verdadera ni si respetaste el horario: eso se valida con la lista de la práctica.

Mantenimiento: `sh probar.sh` arma un proyecto con las soluciones publicadas de las etapas anteriores, le aplica la solución de esta, compara sus salidas y comprueba que `check.sh` acepte otras entregas correctas y rechace las que no cumplen. Si está el laboratorio de la etapa 5, lo repite con cada una de sus cuatro noticias. `probar.py` tiene respuestas: no lo uses como referencia.
