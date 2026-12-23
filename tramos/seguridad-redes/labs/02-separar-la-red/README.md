# Hasta dónde llega un equipo comprometido

Caso ficticio. Una fonoteca quiere que el equipo de su agente no alcance las copias de seguridad, sin cortar el trabajo. Acá está su red de hoy, la lista de tareas y un programa que cuenta qué se alcanza. Todo son archivos de texto: el programa no abre conexiones, no mira tu red y no cambia nada en ella.

Necesitás Python 3.9 o más nuevo, en Linux, macOS o Windows. No hay que instalar nada más, ni hacen falta Internet, cuentas o permisos especiales. En Windows, escribí `python` en lugar de `python3`.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `inventario.txt` | Los ocho equipos: qué son, en qué subred están y quién los cuida |
| `tareas.txt` | Lo que tiene que seguir andando |
| `redes/antes.txt` | La red de hoy: zonas y reglas |
| `redes/anillado-a.txt`, `redes/anillado-b.txt` y `tareas-anillado.txt` | Los dos planes de la parte 5. Abrilos recién al comparar |
| `alcance.py` | El programa que cuenta |
| `preparar.sh` y `check.sh` | Arman y revisan tu trabajo, en `trabajo/` |
| `plantilla.txt` | De dónde sale `trabajo/plan.txt` |

`probar.sh` es para quien mantiene la clase y resuelve la práctica: no lo abras antes de terminar.

## Los comandos

```sh
python3 alcance.py recorrer redes/antes.txt agente    # qué se alcanza desde un equipo
python3 alcance.py tareas redes/antes.txt             # qué tareas andan, y si se alcanzan las copias
bash preparar.sh                                      # arma trabajo/; no pisa una que ya esté
bash check.sh ronda                                   # revisa trabajo/respuestas.txt
bash check.sh plan                                    # revisa trabajo/plan.txt
```

Sin Bash: `python alcance.py preparar`, `python alcance.py comprobar ronda` y `python alcance.py comprobar plan`. `check.sh` sin nada más revisa las dos cosas.

## Cómo se escribe una red

```text
# Lo que sigue a un numeral es un comentario
zona sala: cabina
zona servidores: catalogo, archivo
permite cabina -> archivo 445
permite cabina -> servidores todo
```

- Cada equipo va en una sola zona, y cada zona es una subred. Los nombres, en minúsculas y sin acentos.
- `permite ORIGEN -> DESTINO PUERTO`: el origen y el destino son un equipo, una zona o varios separados por comas. El puerto es un número, o `todo`.
- Lo que no está permitido entre zonas se descarta. Las respuestas vuelven solas. Dentro de una zona se alcanzan todos, haya o no una regla.

## Qué hace la cuenta y qué no

Un equipo alcanza a otro si comparten zona o si una regla deja que abra una conexión, en cualquier puerto. Después repite desde cada equipo alcanzado, como si también hubiera caído. Si hay varios caminos igual de cortos, muestra todos; los más largos no los muestra.

No sabe si un equipo tiene fallas, si alguien repite contraseñas, si cada equipo tiene su propio firewall, si el switch aísla puertos ni qué reglas tiene cargadas un router de verdad.

## Si algo falla

- **`python3` no se encuentra:** falta Python. Se descarga de [python.org](https://www.python.org/downloads/).
- **«Ya hay una carpeta trabajo/»:** ahí están tus respuestas. Si querés empezar de nuevo, cambiale el nombre.
- **«no entiendo la línea»:** compará esa línea con el ejemplo de arriba. Lo más común es que falte el puerto.
- **«no están en ninguna zona»:** tu plan tiene que ubicar a los ocho equipos.
- **«es un equipo y también una zona con otros equipos»:** el programa no sabe a cuál te referís. Cambiá el nombre de la zona.

## Mantenimiento

`bash probar.sh` hace la práctica de punta a punta en una carpeta temporal, que borra al salir. Comprueba planes que sirven y planes que no, y compara 400 redes al azar con otra manera de calcular el alcance.
