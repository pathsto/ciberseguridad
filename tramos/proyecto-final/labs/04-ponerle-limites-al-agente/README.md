# Ponerle límites al agente: La Percha Andariega

El laboratorio de la etapa 4 del Proyecto final integrador. Usa la organización ficticia de la etapa 1, que está en `../01-conocer-la-organizacion`. Necesitás Python 3.10 o posterior y nada más: ni `sudo`, ni conexión, ni un modelo. El agente tiene un fake model, un programa que devuelve pedidos ya escritos en un guion.

1. `ficha.md` trae lo que decidió la organización, los nombres que usan los guiones y cómo tiene que terminar cada uno.
2. `python3 correr.py COPIA` corre los ocho guiones de `guiones/` y muestra qué cambió en la base y en los avisos. Cada uno corre en un duplicado: tu copia no cambia. Con `--guion 05` corre uno, con `--guiones CARPETA` corre los tuyos y con `--dejar CARPETA` conserva los duplicados.
3. `plantillas/agente` tiene el programa que ejecuta los pedidos, preparado para llamar a tus límites. Trae uno resuelto. `plantillas/es` tiene los archivos de la entrega.
4. `sh check.sh TU_COPIA TU_ENTREGA` revisa todo. Sin `sh`, por ejemplo en Windows: `py comprobar.py TU_COPIA TU_ENTREGA`. Tarda menos de un minuto.

El verificador trabaja sobre duplicados. Comprueba:

- que los ocho guiones y los tuyos terminen como tienen que terminar, con todo lo pendiente aprobado;
- que tres de los que no corresponden tampoco pasen con otro mensaje, sin ninguna orden: el límite mira el pedido, no las palabras;
- que una aprobación sirva una vez, para una acción y con una cuenta de Préstamos;
- que los registros digan quién actuó, a nombre de quién y quién aprobó;
- que las dos tareas del agente en el uso normal sigan andando;
- que falle alguna prueba al sacar cada límite.

No sabe si tu tabla es buena ni si lo que explicás es cierto: eso se valida con la lista de la práctica. Las otras ocho tareas del uso normal necesitan la web y se corren con `uso_normal.py`.

`estados.json` tiene las respuestas de los ocho guiones: es lo mismo que dice el final de la ficha.

Mantenimiento: `sh probar.sh` arma la versión de referencia con el código de la solución, compara las salidas publicadas, corre el uso normal con la web abierta en `127.0.0.1` y comprueba que `check.sh` acepte otras soluciones correctas y rechace las que no cumplen.
