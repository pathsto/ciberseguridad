# Diez renglones que se puedan defender (8 min)

Con las fechas y los registros juntos hay cientos de renglones. Nadie puede decidir con eso. El trabajo es reducirlos a unos pocos, y que cada uno se pueda comprobar.

## Qué lleva un renglón

| Columna | Ejemplo |
| --- | --- |
| Hora, en UTC | `2027-05-11T17:28:50Z` |
| Hecho | Entra `ventas` desde 198.51.100.20 |
| Fuente | `/var/log/auth.log` |
| Cita | `Accepted password for ventas from 198.51.100.20` |
| Qué se deduce | Pudo ser quien cambió los precios dos minutos después |
| Qué falta | Quién usaba la cuenta |

**El hecho y la deducción van separados.** El hecho es lo que cualquiera vuelve a encontrar con la cita. La deducción es tuya y lleva «pudo» si hay otra explicación posible. Si alguien no está de acuerdo, discute esa columna y no todo el informe.

**Lo que no tiene hora también entra.** Va donde creas que ocurrió, dice «sin hora» y explica por qué lo pusiste ahí.

## Tres errores que se ven bien

**1. Mirar donde hay más movimiento.** Una actualización cambia cientos de archivos en un minuto y tapa todo lo demás. Antes de sospechar, buscá ese minuto en el registro de paquetes. Si está, un solo renglón explica los cientos. Si no está, seguí buscando: también pudo ser una copia restaurada o un cambio de permisos.

**2. Creerle a la fecha más vieja.** Un archivo con contenido de 2023 y creación de ayer **no estaba en ese disco en 2023**. Hay dos historias posibles: llegó ayer y trajo su fecha, como con `cp -p`, o alguien le puso esa fecha. Las fechas solas no dicen cuál.

**3. Contar una vez lo que pasó dos.** Si alguien corrigió un archivo a la mañana, la única fecha de contenido es la de la corrección. El cambio que se corrigió ya no está en ninguna fecha. Puede estar en una nota, en una copia de seguridad o en ningún lado.

## Lo que el disco no puede contar

- Qué se vio en una pantalla, o qué salió por la red, si nadie lo registró.
- Qué había en la memoria.
- Lo que se borró o se pisó, salvo que haya quedado un resto.
- Quién estaba sentado frente al teclado.
- Por qué lo hizo.

«No encontré rastros» y «no pasó» son frases distintas. La primera dice dónde miraste. La segunda pide una fuente que lo hubiera registrado si pasaba.

## Un archivo ajeno se entrega cerrado

Si en la línea de tiempo aparece un archivo que nadie reconoce, no se ejecuta. Se saca de la imagen, se calcula su **hash**, un número que cambia si cambia un solo byte, y se mira solo como texto. Quien lo estudie después recibe el archivo, su hash y una ficha: de qué imagen salió, dónde estaba, qué lo hace sospechoso y qué no se sabe.

## Para decidir

**Caso ficticio.** La heladería tiene además este renglón, y Mirta no sabe si ponerlo:

```text
cron.log   2027-05-11T14:45:01-03:00 CRON[771]: (ventas) CMD (/home/ventas/copia-diaria.sh)
```

Pensá qué deduce y qué no, y qué buscarías antes de decidir. No hay una respuesta escrita: en el chequeo hay casos parecidos.

## Para llevarte

- Cada archivo guarda solo su último cambio. Los registros guardan los anteriores.
- `c` es de metadatos y no de creación. La de contenido se puede poner a mano.
- Primero todo a UTC, y después el orden.
- Hecho, cita y deducción van en columnas distintas. Lo que falta también se escribe.

> **Fuente:** que la creación de los primeros archivos sospechosos suele coincidir con los registros de la intrusión, y juntar todo como piezas de un rompecabezas, del §14.7.6 de [El manual del Administrador de Debian](https://debian-handbook.info/browse/es-ES/stable/sect.dealing-with-compromised-machine.html), de Raphaël Hertzog y Roland Mas, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.es). Su ejemplo es un ataque real de 2004. Cambios: paráfrasis, columnas y ejemplos propios. Los tres errores y la lista de lo que el disco no cuenta son propios.
