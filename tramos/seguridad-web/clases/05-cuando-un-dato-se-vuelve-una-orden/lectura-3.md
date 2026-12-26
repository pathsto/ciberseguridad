# Un programa también recibe órdenes

## El shell en el medio

Cuando Tomás termina, imprime una etiqueta con el título de la reparación. La hace otro programa, y el taller lo llama así, en una versión recortada:

```python
orden = f'python3 etiquetador.py --numero {numero} "{titulo}"'
subprocess.run(orden, shell=True)
```

`subprocess` es el módulo de Python para llamar a otros programas. Con `shell=True`, el texto se lo pasa primero al shell, que lo lee entero y decide qué ejecutar. El título viene pegado ahí.

`Pantalla de 6" partida` es un título común. Su comilla cierra la que abrió el programa, y el shell ya no puede leer la orden. `$(touch marca.txt)` es peor: entre `$(` y `)`, el shell espera un programa, lo ejecuta y pone el resultado en su lugar. `touch marca.txt` solo crea un archivo vacío, y alcanza para ver que **se ejecutó algo que nadie programó**.

Las comillas dobles no lo frenan. En un script de Bash, `"$carpeta"` es seguro porque el shell ya leyó la orden cuando pone el valor. Acá Python pegó el título **antes**: el shell recibe un solo texto y no sabe qué parte era el título.

## Una lista en lugar de un texto

`subprocess.run` también acepta una lista: el programa y sus argumentos, uno por lugar.

```python
subprocess.run([sys.executable, "etiquetador.py", "--numero", str(numero), titulo])
```

`sys.executable` es el Python que está corriendo. `str` convierte el número en texto, porque todos los argumentos lo son. Sin `shell=True`, Python llama al programa directamente. No hay nadie que lea `$(`, `;` ni las comillas: el título llega entero, en su lugar.

**Una lista sola no garantiza nada** si el primer programa es un shell. `["sh", "-c", "..." + titulo]` vuelve a pegar el dato en una orden.

En Windows hay una excepción: los archivos `.bat` y `.cmd` pueden terminar en un shell aunque pases una lista. La documentación de Python lo avisa.

## El segundo lector

Queda un título: `--copias=99`. Con la lista, no se ejecuta nada extra. Pero el programa de etiquetas tiene una opción `--copias`, y recibe un argumento que se escribe igual. Salen 99 etiquetas sin título. Es **argument injection**: el dato no llamó a otro programa y cambió lo que hace este.

Muchos programas aceptan `--` como un argumento especial. Quiere decir «hasta acá las opciones; lo que sigue es un dato»:

```python
[sys.executable, "etiquetador.py", "--numero", str(numero), "--", titulo]
```

El título llega como está, aunque empiece con un guion. No todos los programas lo entienden: hay que mirar la documentación de cada uno y probarlo. Los de Python que usan `argparse`, como este, sí.

Fijate cuántos lectores había: el shell y el programa. Se saca uno, y al otro se le dice dónde termina la orden.

Antes de todo eso, una pregunta: ¿hace falta llamar a otro programa? Si Python ya trae una función que lo hace, no hay ninguna orden que armar.

## Lo que propone el agente

El taller tiene un agente que convierte «mostrame las baratas» en un filtro:

```python
{"campo": "costo", "operador": "<", "valor": "10000"}
```

Es cómodo pegar las tres partes en la consulta. ¿Quién las escribió? Un modelo, que pudo equivocarse o repetir algo que leyó en el título de una reparación, escrito por otra persona. No importa cuál de las dos: es texto ajeno, y se trata como tal.

Pedirle al agente que «no mande nada peligroso» no separa nada. Lo que separa está en tu programa, y ya conocés las piezas. Mirá las tres partes y decidí cuál puede viajar como parámetro y cuáles se eligen de una lista. Lo vas a escribir en la práctica.

## Si no se puede separar todavía

Que la cuenta con la que el programa entra a la base solo pueda leer lo que necesita, o que el proceso no pueda escribir en otras carpetas, **limita el daño**. No arregla la causa: el dato se sigue leyendo como orden. Van las dos cosas, y una no reemplaza a la otra.

## Para llevarte

- Hay inyección cuando un dato ajeno se lee como parte de una orden. Preguntá quién lee, qué parte es ajena y si viaja separada.
- Los valores van como parámetros. Las columnas y los operadores se eligen de una lista escrita por vos.
- Un dato guardado, o propuesto por un agente, sigue siendo ajeno. Se separa donde se usa.
- Al llamar a un programa: lista de argumentos, sin shell, y `--` antes del dato si el programa lo acepta.

> **Fuente:** evitar llamar a otro programa, separar los argumentos, *argument injection*, `--` y limitar los permisos, adaptados de [OS Command Injection Defense Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/OS_Command_Injection_Defense_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen, traducción y ejemplos propios. Qué hace `shell=True` y la excepción de Windows, de «Consideraciones sobre seguridad» en [subprocess](https://docs.python.org/es/3/library/subprocess.html#security-considerations); `--` en `argparse`, de su [documentación](https://docs.python.org/es/3/library/argparse.html); las dos de Python Software Foundation, solo se enlazan. El caso y los programas son propios.
