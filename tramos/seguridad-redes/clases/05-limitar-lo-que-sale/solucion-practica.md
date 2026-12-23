# Solución: la lista de salida del equipo del agente

Las salidas de esta página son reales: las dio `salida.py` con los archivos del laboratorio, en macOS con Python 3.14. Son cuentas de un programa sobre datos inventados. La parte de tinyproxy no se corrió y no tiene salidas.

## 1. Qué sabe el proxy

- El destino lleva **el nombre (o la dirección) y el puerto**. No hay un puerto por defecto. El cliente tiene que mandarlo siempre, y un pedido con el puerto vacío o inválido se rechaza.
- Los reenvía en los dos sentidos **sin interpretarlos**, hasta que el túnel se cierra.
- El 25, de correo: podrían usar el proxy para reenviar correo no deseado.
- Limitarlo a **un conjunto de puertos conocidos** o a **una lista de destinos seguros** que se pueda configurar. Acá usamos las dos cosas juntas: pares de nombre y puerto.

Puede contestar, por ejemplo, si el equipo pidió `pegar.example` y cuántos bytes subieron. No puede contestar qué archivo era ni con qué cuenta se subió.

## 2. Una semana de registros

```text
pedido destino                          puerto veces días    subidos     bajados  direcciones
udp    192.168.50.3                         53     7    7       3846        6769  192.168.50.3
proxy  paquetes.sistema.example            443     7    7      34699     3949545  192.0.2.60
proxy  correo.tranvias.example             443     6    6     311437     1854783  192.0.2.30
proxy  api.modelo.example                  443    12    6    1555502      734447  198.51.100.20, 198.51.100.77
proxy  precios.barnices.example           8443     3    3       6384      156595  203.0.113.18
proxy  archivos.barnices.example           443     3    3      14028    24829765  203.0.113.40
proxy  uso.editor.example                  443     6    6      15904        3820  192.0.2.71
udp    203.0.113.9                          53     3    3        217         578  203.0.113.9
tcp    192.0.2.143                         443     1    1       2310        5127  192.0.2.143
proxy  pegar.example                       443     1    1   48210377        2204  203.0.113.40
```

Sin tarea que los explique quedan cuatro: `uso.editor.example`, el DNS de `203.0.113.9`, la conexión directa a `192.0.2.143` y `pegar.example`.

- **La que no aparece** es la 5, el índice de costos. Toca el 15, y la semana va del 2 al 8. No sobra.
- **El equipo de las fotos** es `archivos.barnices.example`. Tiene el mismo dominio que la lista de precios y aparece un minuto después, los mismos tres días. También baja mucho y sube poco, como corresponde a fotos.
- **No usaron el proxy** los tres renglones de `203.0.113.9` y el de `192.0.2.143`. Las consultas al DNS del taller tampoco, y está bien: es el otro camino previsto.
- **El jueves a las 03:12** el registro prueba que ese equipo le pidió al proxy `pegar.example:443` y que subieron unos 48 MB. No prueba **qué** se subió, ni **quién** lo quiso: el agente, un programa o una persona sentada ahí. Tampoco que haya sido un ataque. Alcanza para preguntar hoy mismo.

## 3. Escribir la lista

Una lista completa. El orden no importa:

```text
dns 192.168.50.3                         # buscar el proxy
permite correo.tranvias.example 443      # tarea 1
permite api.modelo.example 443           # tarea 2
permite precios.barnices.example 8443    # tarea 3
permite archivos.barnices.example 443    # tarea 3, las fotos
permite paquetes.sistema.example 443     # tarea 4
permite indices.costos.example 443       # tarea 5
```

```text
Lista:
bien     pasa todo lo que las tareas necesitan
bien     no abre nada que las tareas no pidan
Todo bien
```

Lo que más se escapa: la tarea mensual, el equipo de las fotos y el puerto 8443. Un comodín `*.barnices.example` hace andar las fotos, y también deja pasar `foro.barnices.example`: por eso el programa lo marca.

**A quién preguntar.** Por `uso.editor.example`, a quien instaló el editor: parece un programa que avisa cómo se lo usa, pero el registro no lo dice. Se agrega solo si una tarea se corta sin eso. Por `203.0.113.9`, a quien configuró ese programa: tiene que pasar a usar el DNS del taller. Por `pegar.example` no hay una respuesta que lo meta en la lista sin una tarea nueva, con dueño.

**Qué demuestra:** que esta lista, aplicada como la aplica el programa, cubre `tareas.txt` y no abre otra cosa.

## 4. ¿Y si se filtra por dirección?

```text
Direcciones de los nombres de tu lista el 2026-11-02:
  192.0.2.60 443  (paquetes.sistema.example)
  192.0.2.30 443  (correo.tranvias.example)
  198.51.100.20 443  (api.modelo.example)
  203.0.113.18 8443  (precios.barnices.example)
  203.0.113.40 443  (archivos.barnices.example)
Con esas direcciones en lugar de nombres, toda la semana:
  SE CUELA pegar.example:443 en 203.0.113.40: 1 vez, desde 2026-11-05 03:12
  SE CORTA api.modelo.example:443 en 198.51.100.77: 6 veces, desde 2026-11-05 11:40
```

Una respuesta: «El modelo cambió de dirección el jueves, y desde ahí el taller se quedaba sin presupuestos. `pegar.example` atiende en la misma dirección que las fotos, así que la subida de 48 MB pasaba. La dirección dice en qué servidor está algo hoy, no de quién es.»

Además falta `indices.costos.example`: el lunes no se usó, y no hay dirección para anotar.

Las dos que sí sirven son `192.168.50.2`, el proxy, y `192.168.50.3`, el DNS. Las asigna el taller y no las comparte nadie.

## 5. Pedidos nuevos, y lo que queda

Tu ronda es distinta de cualquier otra. Con `ejemplo.txt` y la lista de arriba:

```text
PASA  proxy   proxy CONNECT correo.tranvias.example:443  (línea 2)
NO    proxy   proxy CONNECT correo.tranvias.example:25  (el nombre está, con otro puerto)
NO    proxy   proxy CONNECT foro.barnices.example:443  (ese nombre no está en la lista)
PASA  router  directo UDP 192.168.50.3:53  (línea 1)
NO    router  directo UDP 203.0.113.9:53  (no es el servidor de DNS de la lista)
NO    router  directo TCP 192.0.2.30:443  (no va al proxy ni al servidor de DNS)
Pasan 2 de 6
```

El último es la dirección del correo, y no pasa: directo no va nada, aunque el destino esté permitido por nombre. Al revés, un `proxy CONNECT` a una dirección lo frena el proxy, porque la lista tiene nombres.

El del puerto no previsto lo frena el proxy. El DNS de afuera lo frena el router. Sin reglas de salida en el router, el segundo llegaría: el proxy no se entera de lo que no le piden.

**Una respuesta a la pregunta que importa:**

> Sí. Un mensaje puede convencer al agente de contestarle a un desconocido con la lista de clientes adentro. Sale por `correo.tranvias.example`, que está permitido. El proxy ve ese nombre, el puerto 443 y cuántos bytes subieron. No ve el destinatario ni el texto. Primer límite: que la cuenta del agente solo guarde borradores y que una persona envíe después de mirar el destinatario. Corta el envío, no la lectura. Segundo: que la lista de clientes no esté al alcance de ese equipo. Corta el dato antes del camino. Aun así, el agente lee los mensajes de otros clientes, y lo que lee va al modelo, por `api.modelo.example`. También puede poner un dato corto en un nombre y preguntárselo al DNS del taller, que lo busca afuera, salvo que ese servidor le conteste solo nombres internos.

Otras respuestas valen si nombran un destino de la lista y si cada límite cambia lo que el equipo o la cuenta **pueden** hacer. «Indicarle al agente que no mande datos» no es un límite así: es otro texto, y compite con el del mensaje.

## 6. La noche de la fundición

| Punto | Dictamen | Por qué |
| --- | --- | --- |
| 1 | Equivocado | La tarea necesita `campanas.nube.example`. Pasó por el comodín. Que el proxy acepte dice qué está escrito, no qué hace falta |
| 2 | Sin sustento | Hubo cuatro intentos de usar un DNS de afuera, rechazados. Eso lo hace también un programa mal configurado |
| 3 | Sin sustento | Subieron 310 MB a `k7.nube.example`. El registro no dice qué eran |
| 4 | Equivocado | Los dos nombres están en `203.0.113.80`. Por dirección habría pasado igual |
| 5 | Correcto | Se ve en el renglón de las 02:38, con bytes en los dos sentidos |
| 6 | Equivocado | El DNS sigue permitido y pregunta afuera lo que no sabe, así que un dato puede salir en un nombre. Además quedan el modelo y los pedidos |

**El primer cambio:** `*.nube.example` por `campanas.nube.example`. Tiene que seguir pasando `campanas.nube.example:443` y empezar a fallar `k7.nube.example:443`:

```text
PASA  proxy   proxy CONNECT campanas.nube.example:443  (línea 5)
NO    proxy   proxy CONNECT k7.nube.example:443  (ese nombre no está en la lista)
NO    proxy   proxy CONNECT nube.example:443  (ese nombre no está en la lista)
PASA  proxy   proxy CONNECT pedidos.campanas.example:443  (línea 4)
PASA  proxy   proxy CONNECT api.modelo.example:443  (línea 3)
NO    router  directo UDP 203.0.113.9:53  (no es el servidor de DNS de la lista)
PASA  router  directo UDP 192.168.50.3:53  (línea 2)
Pasan 4 de 7
```

**Esta mañana:** frenar al agente y sacar ese equipo de la red sin apagarlo ni borrarlo, guardar una copia de los registros y avisar a quien cuida los planos y las cuentas. No hace falta saber qué pasó para dejar de sumar daño. Si la fundición no puede parar, un mínimo es cerrar la lista y retirar las credenciales que ese equipo tenía.

**Otro límite:** que la cuenta de `pedidos.campanas.example` pueda anotar un pedido y no leer los de otros clientes. O que el DNS le conteste solo nombres internos.

**Lo que no se sabe:** de quién es `k7`, qué se subió, qué programa lo pidió y qué pasó antes de las 02:00. Se lo preguntaría a los registros del propio equipo, al servicio de archivos y a quien lo usa. Un registro de una hora tampoco dice si fue la primera vez.

> **Fuente:** las respuestas de la parte 1, del §9.3.6 de [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html), que solo se enlaza. Lo demás es propio.
