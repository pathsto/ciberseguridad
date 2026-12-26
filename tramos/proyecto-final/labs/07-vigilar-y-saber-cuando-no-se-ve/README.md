# Vigilar y saber cuándo no se ve: La Percha Andariega

El laboratorio de la etapa 7 del Proyecto final integrador. Arma dos semanas de registros inventados de la organización ficticia de la etapa 1, que está en `../01-conocer-la-organizacion`, y corre sobre ellos las reglas que escribís. Necesitás Python 3.10 o posterior y nada más: ni `sudo`, ni conexión.

1. `ficha.md` dice qué hay en los registros, a qué tabla se pasan y qué tres tipos de problema se buscan.
2. `python3 armar.py --numero 27 --destino quincena` arma los registros. El mismo número da los mismos. Si la carpeta existe, no la toca; `--forzar` la borra y la arma de nuevo.
3. `plantillas/` tiene lo que vas a completar: `leer.py`, un lector por fuente; `reglas.py` y `casos.json`, con un ejemplo resuelto, y en `plantillas/es`, las tablas y los textos.
4. `python3 vigilar.py CARPETA ENTREGA` pasa los registros a la tabla, cuenta lo que no se pudo leer, muestra las horas sin señal y corre tus reglas. Sirve también con los registros de tu copia. Con `--salida CARPETA` guarda las tablas.
5. `python3 casos.py ENTREGA` corre los tres casos de cada regla.
6. `python3 medir.py QUINCENA ENTREGA` compara tus avisos con lo que el programa puso. **Muestra las respuestas**: corrélo al final.
7. `python3 hueco.py QUINCENA --fuente web --desde 2026-11-12T14 --horas 5 --destino CARPETA` hace un duplicado sin esas horas.
8. `sh check.sh QUINCENA ENTREGA` revisa todo. Sin `sh`, por ejemplo en Windows: `py comprobar.py QUINCENA ENTREGA`.

El verificador comprueba:

- que tus lectores rechacen lo que no se puede leer, no rechacen lo que sí y saquen cada dato de donde dice la ficha;
- que cada regla pase sus tres casos, y que una dependa a la vez de lo que dijo el agente y de lo que cambió en la base;
- que con otro número todo vuelva a correr;
- que al sacar cinco horas del agente o de la base se vea el hueco, y que ninguna regla acuse por un renglón que falta;
- que esté fijado el tope y que las tablas y los textos estén completos.

No dice cuánto aciertan tus reglas ni si lo que escribiste es cierto: lo primero lo muestra `medir.py` y lo segundo se valida con la lista de la práctica.

`comprobar.py` y `armar.py` tienen adentro cómo se lee cada renglón y cómo se arma cada problema. Si estás haciendo la etapa, no los abras hasta terminar.

Mantenimiento: `sh probar.sh` arma la entrega de referencia con el código de la solución, compara las salidas publicadas, abre la web en `127.0.0.1` para probar una regla en la copia propia y comprueba que `check.sh` acepte otras soluciones correctas y rechace las que no cumplen.
