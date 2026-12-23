# Quién es quién en la red del taller

Caso ficticio. Un taller de barriletes guardó tres capturas de su red y tiene una lista de los equipos que espera encontrar. Acá están los archivos y un programa que los muestra y revisa tus respuestas.

Todo es inventado. Las capturas las armó un programa: no se tomaron de una red. Nada de este laboratorio abre conexiones, mira tu red o manda paquetes, y tampoco explica cómo hacerlo.

Necesitás Python 3.9 o más nuevo, en Linux, macOS o Windows. No hay que instalar nada más, ni hacen falta Internet, cuentas o permisos especiales. En Windows, escribí `python` en lugar de `python3`.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `equipos.txt` | La lista: equipos esperados, cambios previstos y qué tiene que entregar cada servicio |
| `capturas/arp.pcap` | Parte 2: preguntas, respuestas y avisos de ARP |
| `capturas/dhcp.pcap` | Parte 3: tres equipos piden dirección |
| `capturas/anuncios.pcap` | Parte 3: anuncios de router de IPv6 |
| `hallazgos.txt` | La tabla del switch y lo que se encontró siguiendo los cables. Abrilo recién en la parte 5 |
| `capturas.py` | El programa que muestra las capturas y revisa |
| `preparar.sh` y `check.sh` | Arman y revisan tu trabajo, en `trabajo/` |
| `plantillas/` | De dónde salen los archivos de `trabajo/` |

`armar.py` y `probar.sh` son para quien mantiene la clase y tienen las respuestas: no los abras antes de terminar.

## Los comandos

```sh
python3 capturas.py ver capturas/arp.pcap    # muestra los paquetes, numerados
bash preparar.sh                             # arma trabajo/; no pisa una que ya esté
bash check.sh casos                          # revisa trabajo/casos.txt
bash check.sh ronda                          # revisa trabajo/ronda.txt
bash check.sh medida                         # revisa trabajo/medida.txt
```

Sin Bash: `python capturas.py preparar` y `python capturas.py comprobar casos`, o `ronda`, o `medida`. `check.sh` sin nada más revisa las tres cosas.

## Cómo se lee un paquete

```text
 2  09:00:00.001  00:00:5e:00:53:10 > 00:00:5e:00:53:20
    ARP respuesta: 192.168.70.10 está en 00:00:5e:00:53:10
```

Arriba: el número, la hora en UTC, la MAC de quien manda y la de quien recibe. Abajo: las direcciones IP, si las hay, y qué dice el paquete. `ff:ff:ff:ff:ff:ff` es para todos, y las que empiezan con `33:33` son para un grupo de IPv6. En DHCP, `xid` es el número que une un pedido con sus respuestas.

## Cómo se escriben las respuestas

En `casos.txt` y `ronda.txt` hay dos renglones por captura:

```text
arp paquetes: 4, 7
arp mac: 00:00:5e:00:53:c0
```

- **paquetes:** los números de los que contradicen la lista. Con uno alcanza; si ponés varios, tienen que estar bien todos. Uno que solo muestra una consecuencia no se cuenta como error, pero no alcanza solo.
- **mac:** la de quien mandó ese paquete. Valen los dos últimos dígitos.
- Si nada contradice la lista, `ninguna` en los dos renglones.

En `medida.txt`, los puertos van separados por comas, y lo que queda vacío no se usa.

## Qué hace la cuenta y qué no

`comprobar` compara cada captura con la lista: la pareja de IP y MAC, el servidor, el router y el DNS de cada oferta, y quién anuncia y con qué prefijo. No revisa tus explicaciones: esas se comparan con la solución.

`medida` aplica tres reglas: dos puertos aislados no se hablan, una oferta o un anuncio entra solo por los puertos elegidos, y vigilar no frena nada. No prueba un switch de verdad, que puede tener fallas u opciones distintas, y mira solo si el mensaje llega a `mesa`, `costura` y `catalogo`.

## Si algo falla

- **`python3` no se encuentra:** falta Python. Se descarga de [python.org](https://www.python.org/downloads/).
- **«Ya hay una carpeta trabajo/»:** ahí están tus respuestas. Si querés empezar de nuevo, cambiale el nombre.
- **«no entiendo…» o «falta el renglón…»:** alguna línea perdió lo que va antes de los dos puntos. Compará con el archivo de `plantillas/`.
- **«no es una captura de esta clase»:** `ver` lee solo los `.pcap` del laboratorio.

## Mantenimiento

`bash probar.sh` hace la práctica de punta a punta en una carpeta temporal, que borra al salir. Comprueba que las capturas guardadas sean las que arma `armar.py`, prueba respuestas que valen y que no, y recorre 600 rondas al azar. Si hay `tcpdump`, comprueba también que las lea sin marcar errores.
