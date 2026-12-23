# Una autoridad de prueba y cinco servidores HTTPS

Caso ficticio. Los servidores de un club de remo, cada uno con un certificado distinto, y un cliente que siempre verifica. Sirve para predecir cuándo acepta y cuándo rechaza. Todo pasa en `127.0.0.1` y nada sale de tu máquina.

Necesitás Linux (sirve la máquina virtual del tramo de Arquitectura), Python 3.10 o posterior, Bash, `openssl` 3 y `curl`. No hacen falta permisos especiales ni cuentas.

## Los programas

| Archivo | Qué hace |
| --- | --- |
| `autoridad.sh` | Crea dos autoridades de prueba y cinco certificados en una carpeta temporal nueva. Leelo antes de correrlo. |
| `emitir.sh` | Firma un certificado. Lo usa `autoridad.sh`, y vos para arreglar los que están mal. |
| `servidor.py` | Abre cinco servidores HTTPS, en los puertos 8130 a 8134. Lee los certificados una sola vez, al abrir. |
| `cliente.py` | Pide una página y dice si aceptó al servidor. Verifica siempre: no tiene una opción para dejar de hacerlo. |
| `mirar.py` | Se pone entre el cliente y un servidor, en el puerto 8129, y anota lo que se lee sin claves. |
| `preparar.sh` y `check.sh` | Arman seis casos para decidir y revisan tus respuestas. Calculan: no abren conexiones. |

`casos.py` lo usan los dos últimos. Tiene las reglas escritas en código: abrilo después de la parte 5. `probar.sh` y `mantenimiento.py` son para quien mantiene la clase y resuelven la práctica: no los abras antes de terminar.

## Las claves privadas

`autoridad.sh` crea claves privadas. Son de prueba, y aun así se tratan como si no lo fueran: quedan en una carpeta temporal fuera del repositorio, y solo tu usuario puede leerlas. No las subas a ningún lado ni agregues estas autoridades a tu sistema o a tu navegador. Al terminar, borrá la carpeta, como dice la parte 4.

## Usarlo

Desde esta carpeta:

```sh
bash autoridad.sh
```

La última línea que muestra empieza con `export TLS13=`. Copiala en cada terminal que uses. Después, en una terminal:

```sh
python3 servidor.py
```

Dejala abierta: ahí se ve si a cada servidor le llegó un pedido. Se cierra con Ctrl-C, o sola a las 4 horas. En otra, seguí la práctica.

Para la parte 5 no hacen falta ni los certificados ni el servidor:

```sh
bash preparar.sh
cat trabajo/casos.txt
nano trabajo/respuestas.txt
bash check.sh
```

`bash preparar.sh 13` arma siempre la ronda 13. Para empezar otra, cambiale el nombre a `trabajo/`.

## Si algo falla

- **«Falta la variable TLS13»**: esa terminal no tiene la línea `export TLS13=…`. Si la perdiste, corré `bash autoridad.sh` otra vez: arma una carpeta nueva, y hay que copiar la línea nueva en todas las terminales y reabrir el servidor.
- **El cliente rechaza todos con `unable to get local issuer certificate`**: el servidor y el cliente usan carpetas distintas. Compará `echo "$TLS13"` en las dos terminales.
- **«No pude abrir … en el puerto»**: otro programa ocupa ese puerto, o quedó abierto un servidor anterior. Miralo con `ss -ltn`, o usá otros con `python3 servidor.py --puerto 9130`, y sumá 1000 a los números de la práctica. Para `mirar.py`, `python3 mirar.py 9130 --puerto 9129`.
- **«No hubo conexión TCP»**: el servidor, o `mirar.py`, no está abierto. `mirar.py` espera 5 minutos y se cierra. No es una falla del certificado.
- **El cliente dice «Falló TLS, y no por el certificado»** a través de `mirar.py`: fijate que `servidor.py` siga abierto.
- **Renovaste `vencido` y el cliente aceptó sin que reiniciaras el servidor**: el servidor no estaba abierto cuando emitiste, y al abrirlo leyó el certificado nuevo. Para ver la diferencia, volvé a emitir el vencido con `bash emitir.sh vencido reservas.remo.test club 20240101000000Z 20240331235959Z`, reabrí el servidor y repetí el punto.
- **`autoridad.sh` dice «Hace falta OpenSSL 3»**: miralo con `openssl version`. El que trae macOS es LibreSSL y no sirve: usá la máquina virtual.
- **El cliente dice `ACEPTADO con TLSv1.2` sin que le hayas puesto `--tls12`**: tu Python es viejo. Miralo con `python3 --version`: hace falta 3.10 o posterior.

## Mantenimiento

`bash probar.sh` hace la práctica de punta a punta: crea los certificados, corre los pedidos, arregla los cinco, resuelve tres rondas y compara diez con `openssl verify`. Usa una carpeta temporal y borra todo al salir. `PUERTO=9130 bash probar.sh` cambia los puertos.

Los certificados sanos valen 3650 días desde que se crean. Los vencidos usan fechas fijas de 2024, así que siguen vencidos siempre. Los casos de `casos.py` traen su propia fecha y no miran el reloj.
