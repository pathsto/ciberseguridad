# Tres herramientas y diez pedidos

Caso ficticio. La mesa de ayuda de una cooperativa quiere un agente con tres herramientas: buscar un equipo, crear una tarea y enviar un aviso. Sirve para escribir sus contratos, hacer un validador y ver qué pedidos frena. Los pedidos están inventados y el modelo es un fake model, una función con un guion. Todo pasa en tu computadora: ningún programa abre una conexión, manda un mensaje ni necesita una cuenta.

Necesitás Python 3.9 o posterior, en Linux, macOS o Windows. No hay que instalar nada más. En Windows, escribí `py` donde dice `python3`. No lo probamos en Windows.

## Los programas

| Archivo | Qué hace |
| --- | --- |
| `herramientas.py` | Las tres herramientas y la base, que vive en la memoria. Cada corrida empieza de cero. |
| `contratos.json` | Los contratos. El primero está empezado; los otros dos los escribís vos. |
| `validador.py` | Compara un pedido con su contrato. Le faltan cuatro pasos: los escribís vos. |
| `pedidos.json` | Los diez pedidos guardados. |
| `correr.py` | Pasa los pedidos por tu validador, ejecuta los que tienen la forma correcta y muestra la base. |
| `ciclo.py` | Una conversación entera con el fake model. |
| `check.py` y `check.sh` | Prueban tus contratos y tu validador, y dicen qué caso revisar. |
| `comun.py` | Lo que comparten los demás. No hace falta cambiarlo. |

`probar.sh` es para quien mantiene la clase y resuelve la práctica: no lo abras antes de terminar.

## Usarlo

Desde esta carpeta:

```sh
python3 check.py contratos
python3 check.py validador
python3 correr.py
python3 ciclo.py
```

`python3 check.py`, sin nada más, prueba las dos partes. `bash check.sh` hace lo mismo. `python3 correr.py mios.json` usa tus pedidos en lugar de los diez.

## Si algo falla

- **`python3` o `py` no se encuentra**: falta Python. Se descarga de [python.org](https://www.python.org/downloads/).
- **`No such file or directory`**: no estás en esta carpeta. Volvé a entrar con `cd`.
- **«contratos.json no es un JSON válido»**: el mensaje dice la línea. Buscá ahí o en la anterior una coma de más o de menos, o una comilla sin cerrar. Después del último elemento de una lista no va coma.
- **«No pude leerlo: SyntaxError» o «IndentationError»**: hay un error de escritura en `validador.py`. Las líneas con `if` y `for` terminan en dos puntos, y lo que va adentro lleva cuatro espacios más.
- **«Tu validador se cortó: KeyError»**: usaste `[...]` con un nombre que ese contrato no trae. Con `.get(...)` no se corta.
- **`ciclo.py` termina con `TypeError`**: tu validador todavía deja pasar un pedido al que le falta un campo. Terminá la parte 4 antes de correrlo.
- **«No conozco la palabra…»**: el verificador entiende las palabras de la clase y algunas más de JSON Schema. Revisá que esté bien escrita y en su lugar.
- **Querés empezar de nuevo**: descomprimí otra vez el .zip en otra carpeta y copiá el archivo original.

## Mantenimiento

`bash probar.sh` resuelve la práctica en una carpeta temporal, que borra al salir. Prueba también otras respuestas válidas, que el verificador tiene que aceptar, y respuestas con una falla, que tiene que marcar. `PYTHON=/ruta/a/python bash probar.sh` usa otro Python.
