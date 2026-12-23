# Una lista de salida

Caso ficticio. Un taller que restaura tranvías quiere que el equipo de su agente salga solo a donde sus tareas necesitan. Acá están las tareas, una semana de registros y un programa que aplica tu lista. Todo son archivos de texto con datos inventados: el programa no abre conexiones, no mira tu red y no cambia nada en ella.

Necesitás Python 3.9 o más nuevo, en Linux, macOS o Windows. No hay que instalar nada más, ni hacen falta Internet, cuentas o permisos especiales. En Windows, escribí `python` en lugar de `python3`.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `tareas.txt` | Todo lo que el equipo `agente` tiene que hacer |
| `registros/semana.txt` | A dónde salió durante una semana |
| `ejemplo.txt` | Seis pedidos para probar una lista |
| `campanas/` | La lista, el registro y los pedidos de la parte 6. Abrilos recién al comparar |
| `salida.py` | El programa que decide. Leelo recién al terminar |
| `preparar.sh` y `check.sh` | Arman y revisan tu trabajo, en `trabajo/` |
| `plantilla.txt` | De dónde sale `trabajo/lista.txt` |
| `tinyproxy/` | La configuración de la parte optativa, sin probar todavía |

`probar.sh` es para quien mantiene la clase y resuelve la práctica: no lo abras antes de terminar.

## Los comandos

```sh
python3 salida.py resumir registros/semana.txt                            # junta la semana por destino
bash preparar.sh                                                          # arma trabajo/; no pisa una que ya esté
python3 salida.py aplicar trabajo/lista.txt ejemplo.txt                   # qué pasa con cada pedido
python3 salida.py por-ip trabajo/lista.txt registros/semana.txt 2026-11-02   # con las direcciones de ese día
bash check.sh lista                                                       # revisa trabajo/lista.txt
bash check.sh ronda                                                       # revisa trabajo/respuestas.txt
```

Sin Bash: `python salida.py preparar`, `python salida.py comprobar lista` y `python salida.py comprobar ronda`. `check.sh` sin nada más revisa las dos cosas.

## Cómo se escribe una lista

```text
# Lo que sigue a un numeral es un comentario
permite correo.tranvias.example 443     # tarea 1
dns 192.0.2.53
```

- `permite NOMBRE PUERTO`: el proxy acepta ese nombre en ese puerto. Va el nombre solo, sin `https://` ni barras. Las mayúsculas no importan.
- `*.ejemplo.example` vale para todos los nombres que terminan así, y no para `ejemplo.example` solo.
- `dns DIRECCIÓN`: el router deja llegar a ese servidor, en el puerto 53, por UDP y TCP. La del ejemplo no es la del taller.
- Que el equipo llegue al proxy ya está permitido. Todo lo demás se descarta.

## Cómo se escribe un pedido

- `proxy CONNECT NOMBRE:PUERTO`: se lo pide al proxy, que decide con las líneas `permite`.
- `directo TCP DIRECCIÓN:PUERTO` o `directo UDP DIRECCIÓN:PUERTO`: no pasa por el proxy, y decide el router. Una dirección IPv6 va entre corchetes.

## Qué revisa y qué no

`check.sh lista` pide que pase todo lo que está en `tareas.txt` y que ninguna línea abra otra cosa. El orden no importa, y si falta el motivo de una línea avisa sin fallar. Un comodín se marca siempre: en este caso todos los nombres que hacen falta se conocen.

No sabe qué va adentro de un túnel, por qué nombre se le pregunta al DNS, si `tareas.txt` está completa ni qué tiene cargado un router o un proxy de verdad.

## Si algo falla

- **`python3` no se encuentra:** falta Python. Se descarga de [python.org](https://www.python.org/downloads/).
- **«Ya hay una carpeta trabajo/»:** ahí están tus respuestas. Si querés empezar de nuevo, cambiale el nombre.
- **«va el nombre del servicio, no su dirección»:** la lista es de nombres. Las direcciones van solo en la línea `dns`.
- **«no entiendo el destino»:** compará esa línea con el ejemplo de arriba. Lo más común es que falte el puerto.
- **«hay … que no pasan»:** marcá cada tarea de `tareas.txt` con la línea que la cubre.

## Mantenimiento

`bash probar.sh` hace la práctica de punta a punta en una carpeta temporal, que borra al salir. Comprueba listas que sirven y listas que no, y mil rondas al azar contra la lista de referencia. No prueba la parte de tinyproxy.
