# De un nombre a su dirección · práctica local

Para la clase 11 de Redes de datos. Son dos cosas separadas:

| Archivo | Qué es | Dónde corre |
| --- | --- | --- |
| `nombres.py`, `redes/`, `preparar.sh` y `check.sh` | La práctica obligatoria: zonas en texto y un reloj simulado | En cualquier computadora con Python 3.9 o más nuevo, sin red y con tu usuario común |
| `laboratorio.sh` y `zonas/` | Tres servidores BIND y `dnsmasq`, en un network namespace | Solo en tu máquina virtual Linux, con `sudo` |

## Con zonas en texto

```sh
python3 nombres.py preguntar redes/bicis.txt ns-test turnos.bicis.test A
python3 nombres.py resolver redes/bicis.txt turnos.bicis.test A
python3 nombres.py reloj redes/bicis.txt redes/bicis-dia.txt
bash preparar.sh     # arma una ronda al azar en trabajo/, sin pisar otra
bash check.sh        # revisa la ronda y trabajo/plan.txt; sale con 0 si está todo bien
```

Escribí tu predicción antes de correr cada orden. `preguntar` le habla a un solo servidor; `resolver` hace el recorrido desde la raíz, con la caché vacía, y `reloj` corre un guion con varios resolvers. Para revisar solo tu plan, `python3 nombres.py plan trabajo/plan.txt`.

Una red es un archivo de texto: `raíz` y una dirección, `servidor` con su nombre y su dirección, `zona` con los dos números del SOA, y los registros como `nombre TTL tipo valor`. En un guion, cada línea empieza con la hora y sigue con `RESOLVER pregunta NOMBRE TIPO`, `cambia SERVIDOR NOMBRE TTL TIPO VALOR`, `borra SERVIDOR NOMBRE TIPO`, `calla SERVIDOR` o `contesta SERVIDOR`.

El programa no abre conexiones ni consulta el DNS de tu computadora. Tampoco es un servidor completo: solo tiene registros `A`, `AAAA` y `NS`, no recuerda las fallas, nunca usa una respuesta vencida y no muestra demoras ni mensajes perdidos. Pregunta siempre por el nombre entero y se queda con los NS que da el servidor de arriba, sin compararlos con los de la propia zona. `check.sh` calcula las respuestas con las mismas reglas. Sirve para practicar, no para demostrar quién las escribió.

## Con BIND y dnsmasq

**Todavía no se corrió en una máquina virtual.** Se escribió con las páginas de manual. Si algo falla, anotá la orden y el mensaje.

```sh
sudo bash laboratorio.sh armar                  # se puede repetir: borra lo suyo y lo arma de nuevo
sudo bash laboratorio.sh cambiar 203.0.113.80   # cambia la dirección de turnos en la zona
sudo bash laboratorio.sh callar                 # frena el servidor de bicis.test
sudo bash laboratorio.sh contestar              # lo deja seguir
sudo bash laboratorio.sh borrar
```

Hacen falta `iproute2`, `bind9`, `bind9-dnsutils` y `dnsmasq-base`, los nombres de los paquetes en Debian. Instalarlos puede necesitar internet una vez. `bind9` arranca además un servidor en la máquina, que acá no hace falta: `sudo systemctl disable --now named` lo para.

Todo corre en el namespace `rd11`, con las cuatro direcciones en su interfaz `lo` y sin conexión con la red de la máquina. Los archivos van en `/var/cache/bind/rd11`, porque en Debian AppArmor solo le deja leer a `named` algunas carpetas. Si ya usás ese namespace o esa carpeta para otra cosa, no lo corras: `armar` y `borrar` los eliminan. Leé el script antes de darle `sudo`.

`dnsmasq` no recorre la delegación. Le pregunta directo al servidor de `bicis.test` y guarda copias. El recorrido desde la raíz lo hacés vos con `dig +norecurse`.

El historial de cambios de `dnsmasq` dice, en la versión 2.61, que no guarda respuestas de un servidor que no ofrece recursión. Por eso el de `bicis.test` se la ofrece solo a `10.11.0.53`, y `dnsmasq` pregunta desde esa dirección. `armar` comprueba que los cuatro contesten; si alguno no contesta, borra todo y termina. Después mira si el TTL de `ns.bicis.test` baja en dos segundos. Si no baja, avisa y deja los servidores armados, porque el recorrido con `dig` no usa la caché.

## Mantenimiento

`bash probar.sh`, con un usuario común, comprueba los recorridos, las tres fallas y sus reparaciones, el guion del día, varios planes y rondas al azar resueltas por otro camino. También comprueba que `zonas/` diga lo mismo que `redes/bicis.txt`. De `laboratorio.sh` solo mira, con programas de mentira, qué órdenes daría. En el CI no se puede armar la red de verdad.
