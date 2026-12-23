# Pedidos por UDP

[English below](#english)

Comprueba los dos programas de la parte 5 de la práctica: `servidor_3.py` y `cliente_3.py`. Necesitás una terminal con `sh` y Python 3.10 o posterior. No hace falta `sudo` ni conexión: todo usa `127.0.0.1` y puertos libres.

1. Escribí tus programas en una carpeta tuya, por ejemplo `~/redes07`, y anotá qué esperás que diga cada terminal.
2. Corré `sh check.sh ~/redes07`. Sin carpeta, busca en `trabajo/`, al lado de este archivo.
3. Cada renglón empieza con `bien` o con `FALLA`. Tarda menos de un minuto y cierra lo que abre.

Qué espera de tus programas:

- `servidor_3.py PUERTO [REGLA]`, con las reglas `normal`, `pierde-pedido` y `pierde-respuesta`. Escribe un renglón cuando ya escucha. El mensaje es `ID PEDIDO` y la respuesta termina con la cantidad de pedidos anotados.
- `cliente_3.py PUERTO "ID PEDIDO"`. Hace hasta tres envíos iguales. Muestra la respuesta y sale con 0, o sale con 1 si no la tuvo.

Un «Todo bien» no comprueba tus predicciones ni tu explicación.

Mantenimiento: `sh probar.sh` toma los programas publicados en la clase, los corre, compara sus salidas con las de la solución y comprueba que `check.sh` acepte esa solución y rechace cuatro versiones que no cumplen. Necesita Linux y `ss`, y tiene las respuestas: no lo uses como referencia del ejercicio.

---

## English

It checks the two programs from part 5 of the practice: `servidor_3.py` and `cliente_3.py`. You need a terminal with `sh` and Python 3.10 or later. No `sudo` or connection is needed: everything uses `127.0.0.1` and free ports.

1. Write your programs in a folder of your own, for example `~/redes07`, and write down what you expect each terminal to say.
2. Run `sh check.sh ~/redes07`. Without a folder, it looks in `trabajo/`, next to this file.
3. Each line starts with `bien` (fine) or `FALLA` (fails). It takes less than a minute and closes whatever it opens.

What it expects from your programs:

- `servidor_3.py PORT [RULE]`, with the rules `normal`, `pierde-pedido` and `pierde-respuesta`. It writes one line once it is listening. The message is `ID ORDER` and the reply ends with the number of orders noted.
- `cliente_3.py PORT "ID ORDER"`. It makes up to three identical sends. It shows the reply and exits with 0, or exits with 1 if it got none.

“Todo bien” (all fine) doesn’t check your predictions or your explanation.

Maintenance: `sh probar.sh` takes the programs published in the class, runs them, compares their output with the solution’s and checks that `check.sh` accepts that solution and rejects four versions that don’t meet the requirements. It needs Linux and `ss`, and it holds the answers: don’t use it as a reference for the exercise.
