# Confirmar una acción concreta

Caso ficticio. La mesa de ayuda de una cooperativa prueba un agente que busca equipos, crea tareas y envía avisos. Sirve para escribir la pausa: el programa guarda la acción, la muestra, se detiene y, al volver, la ejecuta solo si el sí sirve. El modelo es un fake model, una función con un guion, y los pedidos están inventados. Todo pasa en tu computadora: ningún programa abre una conexión, manda un mensaje ni necesita una cuenta.

Necesitás Python 3.9 o posterior, en Linux, macOS o Windows. No hay que instalar nada más. En Windows, escribí `py` donde dice `python3`. No lo probamos en Windows.

## Los programas

| Archivo | Qué hace |
| --- | --- |
| `pausa.py` | Decide qué espera y si una confirmación sirve. Es el único que cambiás. |
| `agente.py` | El programa que rodea al modelo: `empezar` y `seguir`. |
| `confirmar.py` | Muestra la acción que espera y anota tu si o tu no. |
| `reloj.py` | Adelanta el reloj simulado. |
| `contar.py` | Cuenta las preguntas en las veinte tareas de `tareas.json`. |
| `mesa.py` | Las tres herramientas y la base, un archivo `mesa.db` de SQLite. |
| `guiones.py` | El fake model y sus guiones. |
| `check.py` y `check.sh` | Prueban tu `pausa.py` y dicen qué caso revisar. |

`probar.sh` es para quien mantiene la clase y resuelve la práctica: no lo abras antes de terminar.

## Usarlo

Desde esta carpeta:

```sh
python3 check.py pausa
python3 agente.py empezar aviso
python3 confirmar.py
python3 agente.py seguir
python3 reloj.py 15
python3 contar.py ver
```

Los guiones son `aviso`, `cambia-la-hora`, `dos-veces`, `otra-area` y `completo`. `empezar` arma `mesa.db` de cero y borra lo anterior. `python3 check.py`, sin nada más, prueba también `hay_que_preguntar`. `bash check.sh` hace lo mismo.

## Si algo falla

- **`python3` o `py` no se encuentra**: falta Python. Se descarga de [python.org](https://www.python.org/downloads/).
- **`No such file or directory`**: no estás en esta carpeta. Volvé a entrar con `cd`.
- **«No pude leer pausa.py: SyntaxError» o «IndentationError»**: hay un error de escritura. Las líneas con `if` terminan en dos puntos, y lo que va adentro lleva cuatro espacios más.
- **«Se cortó: TypeError: 'NoneType' object is not subscriptable»**: `revisar` busca un dato en una confirmación que no existe. El paso 2 va antes que los demás.
- **«Todavía no hay una corrida»** o **«Esa corrida ya terminó»**: corré `python3 agente.py empezar` con un guion.
- **El aviso sale sin preguntar**: `revisar` devuelve `""` siempre. Faltan pasos.
- **`confirmar.py` muestra una acción sin argumentos**: falta el paso 1. Completalo y volvé a `empezar`.
- **Querés empezar de nuevo**: borrá `mesa.db`. Para recuperar `pausa.py`, descomprimí otra vez el .zip en otra carpeta y copiá el original.

## Mantenimiento

`bash probar.sh` resuelve la práctica en una carpeta temporal, que borra al salir. Usa el código publicado en `clases/07-confirmar-una-accion/solucion-practica.md` y compara las salidas publicadas con las que salen. Prueba también otra respuesta válida, que el verificador tiene que aceptar, y respuestas con una falla, que tiene que marcar. `PYTHON=/ruta/a/python bash probar.sh` usa otro Python.
