# Investigar, contener y recuperar: La Percha Andariega

El laboratorio de la etapa 8 del Proyecto final integrador. Arma un incidente inventado en una copia aparte de la organización ficticia de la etapa 1, que está en `../01-conocer-la-organizacion`. Necesitás Python 3.10 o posterior y nada más: ni `sudo`, ni conexión.

1. `ficha.md` dice qué se sabe al empezar, qué ve cada registro y qué quiere decir cada palabra de la entrega.
2. `python3 armar.py --numero 27 --destino caso` arma el incidente. El mismo número da el mismo caso. Si la carpeta existe, no la toca; `--forzar` la borra y la arma de nuevo.
3. `plantillas/es` tiene las cinco tablas y el aviso que vas a completar.
4. `python3 huellas.py CARPETA` escribe el SHA-256 de cada archivo. Con `--comparar huellas.txt` dice qué cambió.
5. `python3 juntar.py CARPETA` muestra los cinco registros en una sola lista, con el archivo y el renglón. Acepta `--desde`, `--hasta` y `--con`. Con `--horas` dice en qué horas falta la señal de cada fuente.
6. `python3 consultar.py BASE` comprueba una base sobre un duplicado y cuenta sus filas. Con una consulta entre comillas, la contesta.
7. `python3 cortar.py PERCHA clave CUENTA` pone una clave nueva; `python3 cortar.py PERCHA secreto`, un secreto nuevo. `python3 cortar.py PERCHA probar CUENTA --evidencia EVIDENCIA` dice si la sesión y la clave de antes todavía entran.
8. `python3 recuperar.py PERCHA recuperacion.csv --ensayo` muestra qué cambiaría en la base. Sin `--ensayo`, lo cambia.
9. `sh check.sh CASO EVIDENCIA ENTREGA` revisa todo. Sin `sh`, por ejemplo en Windows: `py comprobar.py CASO EVIDENCIA ENTREGA`.
10. `python3 respuesta.py CASO ENTREGA` cuenta qué puso el programa y lo compara con lo tuyo. **Muestra la respuesta**: corrélo al final.

El verificador comprueba:

- que la evidencia coincida con sus huellas y sea el caso como estaba al armarlo;
- que cada archivo y cada renglón que citás exista, y que el de un hecho sea del momento que dice la fila;
- que las horas en las que una fuente no anotó tengan una fila «no se sabe»;
- que haya tres explicaciones, un veredicto por afirmación, y decisiones y aviso completos;
- que en la base esté lo que esperabas, que no haya cambiado nada más y que pase el uso normal, que corre sobre un duplicado con la web en `127.0.0.1`.

No dice si entendiste bien lo que pasó. Eso lo muestra `respuesta.py`, y lo que ningún programa ve se valida con la lista de la práctica.

`armar.py` y `resumen.py` tienen adentro cómo se arma cada incidente. Si estás haciendo la etapa, no los abras hasta terminar.

`para-profundizar/` es optativa. Tiene un texto que imita un programa sospechoso. No es un programa: no hay nada para ejecutar.

Mantenimiento: `sh probar.sh` arma la entrega de referencia con las tablas de la solución, compara las salidas publicadas, prueba el corte y la recuperación con otros números y comprueba que `check.sh` acepte otras entregas válidas y rechace las que no cumplen.
