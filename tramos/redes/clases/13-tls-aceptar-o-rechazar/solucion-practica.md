# Una resolución de referencia

Las salidas son del laboratorio, corrido por su `probar.sh` en Ubuntu 24.04 con Python 3.12.3 y OpenSSL 3.0.13. Si la tuya dice otra cosa, vale la tuya: anotala y buscá la causa.

## 1. Qué viaja cifrado

- **A la vista:** `ClientHello` y `ServerHello`.
- **Cifrados:** `EncryptedExtensions`, `CertificateRequest` si se usa, `Certificate`, `CertificateVerify` y `Finished`, los del servidor y los del cliente. La figura los pone entre llaves `{}`. Los datos de la aplicación van entre corchetes `[]`, cifrados con otras claves.

Los scripts dejan las claves en una carpeta nueva bajo `/tmp`, fuera del repositorio. `umask 077` hace que solo tu usuario pueda leerlas.

| | TLS 1.3 | TLS 1.2 |
| --- | --- | --- |
| Nombre pedido, de cliente a servidor | Se lee | Se lee |
| Certificado, de servidor a cliente | No se lee | Se lee, en el tercer registro |
| Respuesta | No se lee | No se lee |

En 1.3, lo que va a la vista termina en el `ServerHello`. Después hay cuatro registros cifrados. Que sean cuatro y uno mida 495 bytes hace pensar en el certificado, pero `mirar.py` no puede confirmarlo.

**Lo que esto no demuestra:** que nadie pueda saber nada. Las direcciones, los tamaños y el nombre pedido quedaron a la vista. Tampoco qué hace un cliente con ECH: el del laboratorio no lo usa.

## 2. Leer los certificados

- La clave privada la crea el paso 1, `openssl req -new`, en `nueva.key`.
- Se firma con `-keyfile "$carpeta/$autoridad.key"`: la de la autoridad.
- El nombre lo fija la autoridad, en `subjectAltName` de `reglas.cnf`, y no el pedido.
- El pedido, `pedido.csr`, lleva la clave **pública**. La privada queda en otro archivo.

| | Autoridad | Fecha | Nombre | Qué muestra el cliente |
| --- | --- | --- | --- | --- |
| `bueno` | Pasa | Pasa | Pasa | Acepta |
| `nombre` | Pasa | Pasa | **Falla** | Nombre |
| `vencido` | Pasa | **Falla** | Pasa | Fecha |
| `ajeno` | **Falla** | Pasa | Pasa | Autoridad |
| `doble` | Pasa | **Falla** | **Falla** | Nombre. No muestra la fecha |

Si en `doble` predijiste la fecha, tu tabla está bien igual. Cuál de las dos aparece primero depende del programa: en la parte 3, `curl` nombra la otra. Lo que importa es que anotaste las dos.

## 3. Cinco servidores y un cliente

En los cinco hubo conexión TCP. Solo en el 8130 llegó un pedido HTTP. En los otros el cliente cortó antes de mandarlo y avisó por qué: el registro del servidor también guarda el motivo.

| Comando | Resultado | Por qué |
| --- | --- | --- |
| 8131, `turnos` | Acepta | Se pidió el nombre que trae el certificado |
| 8134, `turnos` | Rechaza por fecha | El nombre ya coincide, y aparece la falla que estaba tapada |
| 8130, `127.0.0.1` | Rechaza por nombre | Se pidió una dirección, y el certificado trae solo un nombre |
| 8133, confiando en `ajena` | Acepta | Mismo servidor, otra lista |
| 8130, confiando en `ajena` | Rechaza por autoridad | Con esa lista, la autoridad del club es la desconocida |

`curl` sale con 0 en el 8130 y con 60 en el 8132 y en el 8134. El 60 sale también en el 8131 y en el 8133: el código no separa las fallas, el texto sí. En el 8134, este `curl` nombra la **fecha** y `cliente.py`, el **nombre**. Es el mismo certificado, con las mismas dos fallas. Quien arregle solo lo que nombra el error va a hacer un arreglo distinto según el programa que mire, y los dos quedan a medias.

**El 8133.** Lo único que lo distingue es quién firmó. Cualquiera puede armar una autoridad y firmarse un certificado con ese nombre y esas fechas: es lo que hace `autoridad.sh`. Sin la comprobación, el cliente habría mandado el pedido, bien cifrado, a un servidor que no sabe de quién es.

**Lo que esto no demuestra:** que el 8133 sea de un impostor. Puede ser un error de alguien del club. El cliente solo sabe que no puede llegar a una autoridad conocida.

## 4. Arreglar la causa

1. El cliente sigue rechazando con `certificate has expired`, aunque el archivo tenga las fechas nuevas. Los dos dicen la verdad: uno habla del disco y el otro de lo que el servidor presenta. `servidor.py` leyó el certificado al abrir.
2. Después de reiniciar, acepta.
3. Una manera de arreglar los otros:

| | Causa | Cambio | Descartado |
| --- | --- | --- | --- |
| `nombre` | El certificado es para otro nombre | `bash emitir.sh nombre reservas.remo.test club` | Pedir `turnos`: el club quiere `reservas` ahí |
| `ajeno` | Lo firmó una autoridad que nadie reconoce | `bash emitir.sh ajeno reservas.remo.test club` | Sumar esa autoridad a los clientes |
| `doble` | Nombre y fecha | `bash emitir.sh doble reservas.remo.test,turnos.remo.test club` | Arreglar solo lo que decía el error |

También vale agregar `turnos.remo.test` a `nombre`, o usar el comodín `'*.remo.test'` en `doble`, entre comillas. El comodín cubre los dos nombres pedidos y también cualquier otro de una sola parte: es más de lo que hace falta.

4. Los cinco dan «ACEPTADO».
5. Pasarían a aceptar **cualquier certificado que firme esa autoridad, para cualquier nombre**. Quien tenga su clave podría presentarse como `reservas.remo.test` o como cualquier otro sitio ante esos clientes.

**Lo que esto no demuestra:** que el 8133 esté bien. Ahora presenta un certificado del club, pero sigue sin saberse quién puso el anterior. Eso se averigua aparte.

## 5. Seis casos para decidir

La ronda 13:

| | Respuesta | Qué lo decide |
| --- | --- | --- |
| A | `acepta` | Las mayúsculas no cuentan |
| B | `fecha` | Empieza a valer mañana |
| C | `autoridad` | «Otra autoridad» no está en la lista |
| D | `nombre` | `*` cubre una sola parte, y `reservas.sur` son dos |
| E | `nombre fecha` | Es para `turnos`, y venció dos horas antes |
| F | `acepta` | Trae dos nombres, y uno es el pedido |

En las otras rondas cambian los casos y el orden. Si `check.sh` dice «Todo coincide», tu decisión es correcta.

## 6. El informe de la radio

**Dictamen:**

1. **Equivocado.** El archivo trae los dos nombres, está vigente y lo firmó la autoridad de la radio (D). Emitir otro igual no cambia nada mientras el servidor no lo lea.
2. **Sin sustento.** El cliente informa solo la primera falla. En `movil` la autoridad falló, y del nombre no se sabe nada por C. Por A se sabe más: el servidor presenta un certificado que no vale para `programas.radio.test`. Es probable que `movil` reciba el mismo.
3. **Correcto.** El archivo vale para `programas` (D), y `cabina` recibió uno que no (A). Son distintos. B agrega que el que presenta sí vale para `vivo`, y E lo explica: el servidor está abierto desde antes de que se emitiera el nuevo.
4. **Equivocado.** Las conexiones van a 198.51.100.7, que es `antena`, el servidor correcto (A y C). Ahí mismo se aceptó `vivo` (B).
5. **Equivocado.** Seguiría cifrada, pero `cabina` aceptaría a cualquiera que conteste. Además no arregla `movil`, y el arreglo real es más corto que el parche.

**Causas y arreglos:**

1. El servidor sigue usando el certificado anterior, que no vale para `programas`. Por eso la dirección nueva no anduvo desde el primer día, y `vivo` siguió andando. Hay que reiniciarlo o hacer que relea su configuración.
2. `movil` no tiene la «Autoridad de la radio». Hay que sumarla, después de comprobar por otro camino que el archivo es el de la radio.

**Qué va a pasar:**

| | `cabina` | `movil` |
| --- | --- | --- |
| Hoy | Falla el nombre | Falla la autoridad |
| Después de recargar el servidor | Acepta | Falla la autoridad |
| Después de sumar la autoridad en `movil` | Acepta | Acepta |

Si se empieza por `movil`, es probable que pase de fallar por autoridad a fallar por nombre, hasta que se recargue el servidor. No es seguro, porque no se sabe quién firmó el certificado anterior. Los dos órdenes sirven. Se comprueba desde `cabina` y desde `movil`, pidiendo `programas.radio.test`, y no mirando el archivo.

**Lo que no se puede saber:** cuándo vence el certificado anterior, quién lo firmó, qué otros nombres trae y por qué `movil` no tiene la autoridad.

El error más tentador es el 1: el mensaje habla del nombre, y uno corrige el archivo. La prueba que lo evita es la D.
