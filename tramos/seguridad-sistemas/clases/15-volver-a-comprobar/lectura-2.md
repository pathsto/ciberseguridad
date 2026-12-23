# Igual, distinto o no lo pude mirar

## Un script que solo mira

Un script de revisión compara cada fila con el equipo y muestra las diferencias. No arregla nada. Son dos motivos:

- **Lo que encuentra es evidencia.** Si borra una cuenta apenas la ve, se pierde qué era y desde cuándo estaba.
- **Una diferencia no siempre es un problema.** Lo decide una persona, con la decisión escrita al lado.

Por eso, para cada diferencia muestra las dos mitades: lo esperado y lo observado. «Distinto: clave de Jacinta» obliga a buscar todo de nuevo.

## La tercera respuesta

Este es un programa que pregunta si existe el archivo con las claves de SSH de otra persona. Lo corre una cuenta común, y el archivo **existe**. Es una salida real, de un Debian 13:

```text
$ python3 -c 'import os; print(os.path.exists("/home/dardo/.ssh/authorized_keys"))'
False
```

`False` acá no quiere decir que no exista. Quiere decir que no pudo entrar en la carpeta. Un script que lea eso como «no tiene claves» va a decir que está todo bien, justo donde no miró.

Faltaba una respuesta. Son tres:

| Respuesta | Qué quiere decir | Qué se hace |
| --- | --- | --- |
| Igual | Miré, y está como se decidió | Nada |
| Distinto | Miré, y está de otra manera | Se decide qué hacer |
| **No lo pude comprobar** | No miré, y este es el motivo | Se resuelve el motivo y se corre de nuevo |

La tercera no es un error del script: es información. Un informe con una sola fila así no puede terminar en «todo bien».

## Por dónde se cuela un «está bien»

El permiso es el motivo más común, y no el único:

| Qué se escribió | Qué esconde |
| --- | --- |
| `2>/dev/null` | Todos los mensajes de error, también «permiso denegado» |
| `journalctl -q`, y también `-o cat` | El aviso de que faltan mensajes que esa cuenta no puede leer |
| `os.path.exists(...)` o `[[ -f ... ]]` | La diferencia entre «no existe» y «no pude entrar» |
| Comparar con la lista de `apt` de hace dos meses | Que ya no se sabe cuál es la última versión |

La última no tiene nada que ver con permisos. El comando anda bien y la respuesta es vieja: tampoco se pudo comprobar.

## En el programa

En Python, cuando algo falla se produce una **excepción**: el programa deja lo que hacía y sale de la función, salvo que alguien la atrape. El laboratorio usa una propia, `NoPude`:

```python
try:
    visto = area(e)
except NoPude as motivo:
    print(f"  NO PUDE    {motivo}")
```

`try` prueba algo. Si adentro aparece un `NoPude`, sigue por `except` y muestra el motivo. La función que mira no tiene que hacer nada: si no pudo, deja pasar la excepción.

**Completá vos.** Una cuenta común corre la revisión del servidor de la fábrica. La primera fila está resuelta:

| Qué mira | Qué pasó | Respuesta |
| --- | --- | --- |
| Las claves de `jacinta` | «Permission denied» al leer su carpeta | No lo pude comprobar. Falta permiso |
| Las claves de `remera`, una cuenta de prueba | Pudo entrar en la carpeta, y el archivo no existe. Lo decidido era que no tuviera ninguna | … |
| Si hay paquetes retenidos | El comando contestó una lista vacía. Lo decidido era ninguno | … |
| El registro del servicio `moldes`, con `journalctl -o cat` | No mostró nada y terminó sin error. Esa cuenta no puede ver los mensajes de otras | … |

> **Fuente:** `os.path.exists` puede devolver `False` si falta permiso, aunque la ruta exista, de la [documentación de Python](https://docs.python.org/es/3/library/os.path.html#os.path.exists); qué calla `-q`, de [journalctl(1)](https://manpages.debian.org/trixie/systemd/journalctl.1.en.html). Solo se enlazan. La salida, y que `-o cat` tampoco avisa, son de una prueba propia en Debian 13, el 23 de diciembre de 2026. Los casos son propios.
