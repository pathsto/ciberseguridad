# Pedidos por UDP

Comprueba los dos programas de la parte 5 de la práctica: `servidor_3.py` y `cliente_3.py`. Necesitás una terminal con `sh` y Python 3.10 o posterior. No hace falta `sudo` ni conexión: todo usa `127.0.0.1` y puertos libres.

1. Escribí tus programas en una carpeta tuya, por ejemplo `~/redes07`, y anotá qué esperás que diga cada terminal.
2. Corré `sh check.sh ~/redes07`. Sin carpeta, busca en `trabajo/`, al lado de este archivo.
3. Cada renglón empieza con `bien` o con `FALLA`. Tarda menos de un minuto y cierra lo que abre.

Qué espera de tus programas:

- `servidor_3.py PUERTO [REGLA]`, con las reglas `normal`, `pierde-pedido` y `pierde-respuesta`. Escribe un renglón cuando ya escucha. El mensaje es `ID PEDIDO` y la respuesta termina con la cantidad de pedidos anotados.
- `cliente_3.py PUERTO "ID PEDIDO"`. Hace hasta tres envíos iguales. Muestra la respuesta y sale con 0, o sale con 1 si no la tuvo.

Un «Todo bien» no comprueba tus predicciones ni tu explicación.

Mantenimiento: `sh probar.sh` toma los programas publicados en la clase, los corre, compara sus salidas con las de la solución y comprueba que `check.sh` acepte esa solución y rechace cinco versiones que no cumplen. Necesita Linux y `ss`, y tiene las respuestas: no lo uses como referencia del ejercicio.
