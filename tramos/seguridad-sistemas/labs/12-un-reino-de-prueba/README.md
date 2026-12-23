# Un reino de Kerberos de prueba

Caso ficticio. Una estación de mareas tiene dos personas, Celia y Omar, y dos servicios, `planillas` y `boyas`. El laboratorio arma su reino, `MAREAS.EXAMPLE`, para probar qué se corta y qué sigue al dar de baja a alguien.

Todo queda en la carpeta `trabajo/` y corre con tu usuario, sin `sudo`. El KDC escucha solo en `127.0.0.1`: otra máquina no llega. No cambia la configuración de Kerberos del sistema.

Necesitás Debian 13, en una máquina virtual propia, e Internet una sola vez, para instalar los programas. Lo probamos en Debian 13. En otro Linux pueden cambiar los nombres de los paquetes.

## Los programas

| Archivo | Qué hace |
| --- | --- |
| `crear.sh` | Arma el reino en `trabajo/` y arranca el KDC. |
| `kdc.sh` | `arrancar`, `apagar` o `estado` del KDC de prueba. `registro` resume los pedidos que anotó. |
| `entorno.sh` | Prepara la terminal para una persona. Se carga con `source entorno.sh celia`. |
| `pedir.py` | El programa de la persona: arma un pedido de entrada para un servicio. |
| `servicio.py` | El programa del servicio: lee el pedido y decide, con su clave y su lista. |
| `check.sh` | Arma otro reino, mide qué pasa con cada cambio y lo compara con `trabajo/respuestas.txt`. |

`medir.sh` y `probar.sh` muestran la práctica resuelta: no los abras antes de terminar. `revisar.py` compara las tablas y `respuestas.txt` es la plantilla que copia `crear.sh`. El `Dockerfile` es para quien mantiene la clase.

## Instalarlo

Un comando por renglón:

```sh
sudo env DEBIAN_FRONTEND=noninteractive apt install krb5-kdc krb5-admin-server krb5-user python3-gssapi
sudo systemctl disable --now krb5-kdc krb5-admin-server
```

El segundo apaga los servicios que traen los paquetes. El laboratorio no los usa.

## Terminar

`bash kdc.sh apagar` y después `rm -r trabajo`. Si no vas a usar más Kerberos en esa máquina: `sudo apt remove krb5-kdc krb5-admin-server krb5-user python3-gssapi`.

## Si algo falla

- **«Falta el programa krb5kdc»**, u otro: falta instalar los paquetes.
- **`No module named 'gssapi'`**: falta `python3-gssapi`, o usás un Python que no es el de Debian. Probá con `/usr/bin/python3`.
- **«Otro programa usa 127.0.0.1:7088»**: borrá `trabajo` y corré `PUERTO=7089 bash crear.sh`.
- **«Ya hay un reino en trabajo/»**: seguí con ese. Para empezar de cero, `bash kdc.sh apagar`, `rm -r trabajo` y `bash crear.sh`.
- **`Cannot find KDC for realm`, `Configuration file does not specify default realm` o `No KCM server found`**: esa terminal no está preparada. Corré `source entorno.sh celia`.
- **`kadmin.local: command not found`**: lo mismo. Está en `/usr/sbin`, y `entorno.sh` lo agrega.
- **`Cannot contact any KDC`**: el KDC está apagado. `bash kdc.sh arrancar`. Si no arranca, mirá `trabajo/kdc/registro.log`.
- **`Password incorrect`**: la contraseña está en `trabajo/contrasenas.txt`. Cambia cada vez que creás el reino.
- **`Client's credentials have been revoked`**: Celia está dada de baja. `kadmin.local modify_principal +allow_tix celia`.
- **`Request is a replay`**: ese pedido ya se usó. Armá otro con `pedir.py`.
- **`Clock skew too great`**: pasaron más de 30 segundos entre `pedir.py` y `servicio.py`. Armá otro pedido y corré los dos seguidos.
- **En el registro hay un `AS_REQ` que no pediste**: cuando al ticket inicial le quedan 30 segundos o menos, la biblioteca que usa `pedir.py` intenta renovarlo por su cuenta. Con Celia dada de baja queda como `CLIENT LOCKED OUT`. No cambia el resultado de la prueba.
- **`check.sh` dice «No pude medir»**: el mensaje anterior da el motivo. Si la máquina estaba muy ocupada, repetilo.

## Mantenimiento

`bash probar.sh` hace la práctica de punta a punta en una carpeta temporal. Sin los programas de Kerberos prueba solo `revisar.py`, y lo dice. El CI la corre entera en Debian 13, con la imagen del `Dockerfile`, un usuario común y sin red.
