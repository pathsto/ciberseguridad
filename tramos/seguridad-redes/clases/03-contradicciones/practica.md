# Tres capturas del taller de barriletes

La práctica suma 160 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el `README.md` del laboratorio y el RFC 6104. Sirve para entender un mensaje, no para que te den la respuesta. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia.

**Qué necesitás.** Papel, Python 3.9 o más nuevo y la carpeta del laboratorio. Si no la tenés, descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo. En la terminal, entrá en la carpeta con `cd`. Si quedó en Descargas, por ejemplo:

```sh
cd ~/Downloads/ciberseguridad-main/tramos/seguridad-redes/labs/03-contradicciones
bash preparar.sh
```

El segundo comando crea `trabajo/`, donde vas a escribir. En Windows, o si no tenés Bash, corré `python capturas.py preparar`, y escribí `python` en lugar de `python3` en todos los comandos.

**De dónde salen las capturas.** El taller, su red y su gente son inventados. Las tres capturas las armó un programa de la clase: no se tomaron de una red. `capturas.py` lee esos archivos. No abre conexiones ni mira tu red.

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje.

- Si `python3` no aparece, instalá Python desde los paquetes de tu sistema o desde [python.org](https://www.python.org/downloads/). Si no podés, trabajá en papel: la solución trae los paquetes que deciden, y la parte 6 no necesita ningún programa.
- Si dice que no pudo leer un archivo, mirá con `pwd` que estés en la carpeta del laboratorio.
- Si nombra una línea o un renglón, ahí hay algo mal escrito. El `README.md` muestra la forma.

## 1. Las causas y las medidas (25 min)

1. Abrí el [RFC 6104](https://www.rfc-editor.org/rfc/rfc6104.html), en inglés, y leé los §§2 y 3. *Rogue RA* es un anuncio de router que no corresponde, *host* es un equipo y *link*, la red local. Son unas seis páginas.
2. Contestá con el texto delante:
   - §2.2: ¿qué otra cosa puede empezar a hacer una notebook que comparte internet, además de mandar anuncios?
   - §2.3: ¿qué dicen los autores sobre cuántos casos eran a propósito? ¿De qué año es el texto?
   - §3.2: ¿en qué redes no se puede filtrar los anuncios en el switch?
   - §3.6: ¿por qué pedirle a cada equipo que se identifique para entrar en la red no evita el problema?
   - §3.7: si cada equipo acepta anuncios solo de una dirección, ¿qué pasa el día que se reemplaza el router?
   - §3.8: ¿qué tiene que saber de antemano un programa que vigila los anuncios?

Si la página no abre, seguí con la parte 2 y anotá que esto quedó sin hacer.

**Para retomar:** guardá tus respuestas.

## 2. Una dirección que cambia de MAC (25 min)

Las capturas se tomaron en `mesa`, la computadora de diseño, el 3 de marzo de 2026. Abrí `equipos.txt` con un editor de texto. Es la lista de equipos esperados, y al final dice los cambios previstos y qué tiene que entregar cada servicio.

1. Mirá la primera captura:

   ```sh
   python3 capturas.py ver capturas/arp.pcap
   ```

   Cada paquete ocupa dos renglones. El primero trae el número, la hora en UTC, la MAC de quien manda y la de quien recibe; `ff:ff:ff:ff:ff:ff` es «para todos». El segundo dice qué lleva.
2. En papel, hacé una tabla con cada paquete ARP que **dice tener** una dirección:

   | N.º | IP | MAC que dice | MAC de la lista | ¿Coincide? |
   | --- | --- | --- | --- | --- |
   | 1 | `.20` | `:20` | `:20` | sí |
   | 2 | | | | |

   Una pregunta también cuenta: quien pregunta dice su IP y su MAC.
3. Hay dos direcciones que aparecen con dos MAC. ¿Cuál es una contradicción y cuál no? ¿Qué renglón de la lista lo decide?
4. ¿Por qué el paquete 6 no dice que alguien tenga la `.30`?
5. Para la contradicción, escribí tres cosas:
   - **Qué está probado**, con los números de paquete. Fijate a quién le mandó `mesa` los pings.
   - **Dos explicaciones** que sigan en pie. Mirá qué pasa **después** del primer aviso: ¿alcanza con que a `planos` le hayan cambiado la placa?
   - **Qué dato las separa**, y dónde lo buscarías.
6. Escribí en `trabajo/casos.txt` los dos renglones de `arp`: los números de los paquetes que contradicen la lista y la MAC de quien los mandó.

**Con `tcpdump`, si lo tenés,** el mismo archivo se lee así. `-r` lee de un archivo, `-e` muestra las MAC, `-n` deja los números sin traducir a nombres y `-#` numera. `TZ=UTC` pone la hora en UTC. No escucha la red, así que no hace falta `sudo`:

```sh
TZ=UTC tcpdump -# -enr capturas/arp.pcap
```

**Para retomar:** guardá la tabla y las tres cosas del punto 5.

## 3. Una oferta y un anuncio de más (35 min)

1. Antes de mirar, escribí qué servidor, qué router y qué DNS tiene que traer una oferta en esta red. Está en `equipos.txt`.
2. Corré `ver` con `capturas/dhcp.pcap`. Hay cuatro OFFER. Decidí cuáles contradicen la lista y por qué que haya más de una no alcanza para saberlo.
3. Hay tres equipos que piden dirección. Para cada uno, escribí a qué servidor eligió y si se ve la confirmación, el ACK. De uno de ellos no se ve ninguna oferta. ¿Quiere decir que no recibió? Pensá quién recibe una respuesta y dónde se capturó.
4. Escribí las tres cosas de la parte 2 para esta contradicción: qué está probado, dos explicaciones y el dato que las separa.
5. Corré `ver` con `capturas/anuncios.pcap`. Cada anuncio trae un prefijo, el comienzo de las direcciones IPv6 de la red. Tres equipos anuncian. ¿Cuál no corresponde? ¿Por qué los otros dos sí?
6. ¿Qué hizo `mesa` con el prefijo que no corresponde? Citá los paquetes. Después escribí las tres cosas para esta contradicción.
7. Compará las dos últimas contradicciones. ¿Qué tienen en común, y qué frase del §2.2 del RFC lo hace verosímil? ¿Prueba que son el mismo aparato?
8. Completá `trabajo/casos.txt`. Anotá de cuál estás menos seguro y corré:

   ```sh
   bash check.sh casos
   ```

   Sin Bash, `python capturas.py comprobar casos`. Dice qué paquete no contradice la lista, sin dar la respuesta. Las explicaciones no las puede revisar: esas se comparan con la solución.

**Para retomar:** guardá `trabajo/casos.txt` y lo que escribiste de las tres.

## 4. Una red que no conocés (15 min)

`preparar.sh` armó también una red al azar en `trabajo/ronda/`, con su propia lista. Al menos una de las tres capturas **no contradice** la lista.

1. Leé `trabajo/ronda/equipos.txt`. Después, `ver` con `trabajo/ronda/arp.pcap`, `trabajo/ronda/dhcp.pcap` y `trabajo/ronda/anuncios.pcap`.
2. Completá `trabajo/ronda.txt`. Donde no haya contradicción, escribí `ninguna` en los dos renglones.
3. Anotá cuántas esperás tener bien y corré `bash check.sh ronda`.
4. Si te equivocaste, escribí qué dato no miraste: la MAC, el servidor, el prefijo o los cambios previstos.

Para otra ronda, cambiale el nombre a `trabajo/` y volvé a preparar.

**Para retomar:** guardá tu respuesta al punto 4.

## 5. Seguir el cable y elegir (30 min)

1. **Predicción.** El switch tiene una tabla que dice por qué puerto entró cada MAC. Si pudieras leerla y seguir dos cables, ¿qué esperarías encontrar con cada una de tus explicaciones?
2. Abrí `hallazgos.txt`. Para `:77` y para `:88`, contestá: ¿qué explicación queda y cuál cae? ¿Queda algo sin saber? En uno de los dos casos el dato alcanza para entender por qué pasó, y en el otro no.
3. **Elegí la medida.** El switch del taller deja aislar puertos y elegir por cuáles acepta ofertas de DHCP y anuncios. Tiene los puertos del 1 al 10 que figuran en `hallazgos.txt`. Lo que tiene que seguir andando:
   - `mesa`, `costura` y `catalogo` usan `router`, `reparto` y `planos`.
   - `mesa` y `costura` usan también el `plotter`.
   - Los tres reciben DHCP de `reparto` y los anuncios de `router` y de `respaldo`.
4. En papel, para cada contradicción y cada medida, escribí **frena**, **avisa** o **nada**. Suponé que los dos equipos que sobran siguen enchufados.
5. Pasá tu elección a `trabajo/medida.txt`. Podés usar una o combinar. Escribí en papel qué esperás para cada contradicción, y corré:

   ```sh
   bash check.sh medida
   ```

   El programa **calcula** con las reglas de la lectura 3; no prueba un switch. Marca `REVISAR` si una contradicción llega sin que nadie se entere o si se corta algo del trabajo. Corregí una cosa por vez.
6. Hay varias elecciones que sirven. Para la tuya, escribí qué cuesta, qué sigue pasando y qué cambiaría si mañana enchufan el aparato del puerto 8 en otro puerto.

**Para retomar:** guardá `trabajo/medida.txt` y tus motivos.

## 6. El museo del tranvía (30 min)

En papel y **sin ayuda**. No hay archivos ni programa. Caso ficticio.

Un museo del tranvía tiene esta lista, escrita hace un año:

| Equipo | IPv4 | MAC | Puerto del switch | Qué entrega |
| --- | --- | --- | --- | --- |
| `router` | `192.168.31.1` | `:01` | 1 | Anuncia el prefijo `2001:db8:31::/64` |
| `reparto` | `192.168.31.2` | `:02` | 2 | DHCP: router `192.168.31.1` |
| `entradas` | `192.168.31.9` | `:09` | 3 | Vende entradas |
| `boleteria` | la da el DHCP | `:40` | 5 | Acá se capturó |

`2001:db8:32::/64` es el prefijo de otra red, la del depósito, que está del otro lado del mismo router. Esto es la captura de `boleteria`. La columna del puerto la completó el switch, no quien manda:

| N.º | Cuándo | Puerto | MAC | Mensaje |
| --- | --- | --- | --- | --- |
| 1 | lunes 10:00 | 3 | `:09` | ARP, aviso: la `.9` está en `:09` |
| 2 | lunes 10:05 | 1 | `:01` | Anuncio de router: `2001:db8:31::/64` |
| 3 | jueves 09:30 | 3 | `:19` | ARP, aviso: la `.9` está en `:19` |
| 4 | jueves 09:41 | 1 | `:01` | Anuncio de router: `2001:db8:32::/64` |
| 5 | jueves 09:50 | 5 | `:40` | DISCOVER |
| 6 | jueves 09:50 | 2 | `:02` | OFFER de `192.168.31.2`: la `.50`, router `192.168.31.1` |
| 7 | jueves 09:50 | 8 | `:5b` | OFFER de `192.168.31.2`: la `.200`, router `192.168.31.254` |
| 8 | jueves 09:51 | 5 | `:40` | REQUEST a `192.168.31.2`: pido la `.50` |

Después del lunes no hay más paquetes de `:09`. Alguien escribió este informe:

1. «El paquete 4 trae una MAC que no está en la lista.»
2. «Aceptar anuncios solo desde el puerto 1 habría frenado el paquete 4.»
3. «A `entradas` le cambiaron la placa de red.»
4. «El paquete 7 contradice la lista, aunque diga que el servidor es `192.168.31.2`.»
5. «`boleteria` eligió la oferta del paquete 7.»
6. «El paquete 7 lo mandó un atacante, que copió la dirección del servidor.»

Entregá, en notas de un renglón:

- un dictamen de cada punto: **correcto** si estos datos lo muestran, **equivocado** si lo contradicen, **sin sustento** si no lo muestran ni lo contradicen;
- para los paquetes 3, 4 y 7: qué está probado, dos explicaciones y el dato que las separa;
- una medida para el 4 y otra para el 7, y qué no cubre cada una;
- cuál de los tres atenderías primero, y por qué.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

> **Fuente:** la parte 1 lee los §§2 y 3 del [RFC 6104](https://www.rfc-editor.org/rfc/rfc6104.html), de T. Chown y S. Venaas, que solo se enlaza. Las opciones de `tcpdump`, de [tcpdump(1)](https://www.tcpdump.org/manpages/tcpdump.1.html), también solo enlazado. Los casos, las capturas y los programas son propios.
