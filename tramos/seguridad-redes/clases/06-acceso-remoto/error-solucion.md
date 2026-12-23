# Solución: las notas del cambio

Las equivocadas son la **2**, la **4** y la **6**. Las respuestas de `tunel.py` salen de los archivos de `quesos/`: muestran lo que esos archivos dicen, no una red.

## Las tres equivocadas

**2. El túnel lo acepta.** `AllowedIPs` del refugio trae `10.34.50.0/24`, y `10.34.50.77` está ahí. El túnel no sabe qué equipos existen: mira si la dirección está en la lista de esa clave. **Prueba mínima:**

```sh
python3 tunel.py entra quesos refugio 10.34.50.77
```

Da `el túnel lo acepta`. Hacia `camaras` lo frena otra cosa: con `filtro.nft`, `conecta quesos refugio 10.34.50.77 10.34.30.12 8080` da `no pasa (el filtro: forward, política drop)`. Con `abierto.nft`, pasa. **Qué hacía falta:** leer la red `/24` y preguntarse quién frenó, no solo si pasó.

**4. Esa línea está en la máquina de quien se quiere limitar.** Decide qué manda la notebook por el túnel mientras diga eso. Quien la use, o un programa que tome el control de ella, puede cambiarla. Al router no le llega ningún aviso. **Evidencia:** en el `wg0.conf` del router, el peer `distribuidor` tiene solo su propia dirección, y ningún destino. **Prueba mínima:** la conexión que llegaría con la línea cambiada, con el primer filtro:

```sh
python3 tunel.py conecta quesos distribuidor 10.34.99.3 10.34.30.11 8443 quesos/wg0.conf quesos/abierto.nft
```

Da `pasa (el filtro: forward, regla 2)`. Con `quesos/filtro.nft` da `no pasa (el filtro: forward, política drop)`: ese límite está del lado del router. **Qué hacía falta:** preguntar quién puede editar cada límite.

**6. El router no ve lo que va adentro de esa conexión.** Una redirección de SSH viaja cifrada en la conexión al puerto 22, y la segunda mitad sale de `puente`, que está en la misma red que los servicios: no cruza el router. **Evidencia:** la línea del técnico permite redirigir hacia `10.34.30.12:8080`. **Prueba mínima:** pedir ese destino con su clave y mirar las dos puntas. En `ssh/salidas.txt` hay un ensayo igual, con otra clave: una conexión del proveedor a `puente`, puerto 2222, y otra aparte de `puente` a un servicio. **Qué hacía falta:** separar «no lo vi» de «no pasó». Para saberlo hay que mirar los registros de `puente` y los de `camaras`. Puede ser que hoy no lo haya usado: lo equivocado es el «entonces».

## Las correctas que se les parecen

- **1** es correcta: `AllowedIPs`, en el router, mira el origen. `conecta` con `abierto.nft` da `pasa`.
- **3** es correcta y se parece a la 2: las dos hablan de un origen en el túnel. La dirección de Sabina está en la lista de Sabina y no en la del distribuidor, y se descarta antes de llegar al filtro.
- **5** es correcta. Por `afuera` nadie comprobó esa dirección: es un número que escribió quien mandó el paquete.
- **7** es correcta y se parece a la 6. Acá quien decide es `puente`, que sí ve el pedido: `permitopen` nombra solo `10.34.30.12:8080`.
- **8** es correcta: la regla 1 acepta lo que sigue de una conexión sin mirar si hoy se la dejaría empezar.
- **9** es correcta: a los otros peers no les cambió nada. Sí hay que probar que sigan andando.
