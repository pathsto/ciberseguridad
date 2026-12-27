# Dirección, ruta y permiso (8 min)

En la nube no hay un cable para seguir con la mano. Una máquina, su red y sus filtros existen porque alguien los escribió en una configuración. Eso tiene una ventaja: si tenés el archivo, podés predecir qué llega a qué sin probar nada.

Dos ideas de redes que vas a usar:

- Un **prefijo** como `10.50.1.0/24` es un rango: las direcciones que empiezan con `10.50.1.`. Y `0.0.0.0/0` es **cualquier** dirección, las de internet y también las de tu red.
- Un filtro **con estado** recuerda las conexiones. Si dejó empezar una, deja pasar sus respuestas.

## Las tres preguntas

Una **subred** es un rango de direcciones de tu red. Cada máquina está en una y tiene una dirección privada, que sirve adentro. Para saber si una conexión llega, preguntá en este orden:

| Pregunta | Cuándo falta |
| --- | --- |
| **¿Hay dirección?** | Una punta está en internet y la máquina no tiene dirección pública |
| **¿Hay ruta?** | Ninguna ruta de la máquina contiene la dirección de la otra punta |
| **¿Hay permiso?** | Una regla de firewall la rechaza, o ninguna la permite y por defecto se rechaza |

Una **ruta** dice por dónde se sale hacia un rango. En esta clase, cada ruta dice en qué subredes vale. En Google la tabla es de la red entera, y algunas rutas se aplican solo a ciertas máquinas. Una **regla de firewall** dice qué se permite o se rechaza.

La ruta hace falta también para contestar. Si alguien de internet te escribe y tu máquina no tiene ruta hacia afuera, la respuesta no vuelve y la conexión no se abre.

## Un caso resuelto

**Caso ficticio.** Un puerto deportivo tiene dos máquinas:

| Máquina | Dirección | Pública | Subred |
| --- | --- | --- | --- |
| `amarras`, el sitio de reservas | `10.50.1.10` | `198.51.100.80` | `muelle` |
| `cuentas`, la base de datos | `10.50.2.10` | no tiene | `oficina` |

Las dos subredes tienen una ruta a `10.50.0.0/16`, que es la red entera. Solo `muelle` tiene además una a `0.0.0.0/0`, que sale a internet. Hay una sola regla de entrada: cualquiera llega a `amarras` por el puerto 443. Lo demás que quiera entrar se rechaza, y salir se permite.

**Alguien desde su casa, `192.0.2.30`, abre `amarras:443`.**

1. Dirección: `amarras` tiene una pública.
2. Ruta: `0.0.0.0/0` contiene `192.0.2.30`, así que puede contestar.
3. Permiso: la regla lo deja entrar.

Llega.

**La misma persona prueba `cuentas:5432`.** Se corta en la primera pregunta: `cuentas` no tiene dirección pública.

**`amarras` prueba `cuentas:5432`.** Las dos están en la red, así que no hace falta una pública. La ruta a `10.50.0.0/16` sirve para las dos. Ninguna regla de entrada nombra a `cuentas`: falta permiso.

## Lo primero que falta no es lo único

Mirá otra vez el segundo caso. Falta la dirección pública. Si se la dieran, tampoco llegaría: `oficina` no tiene ruta a internet, y no hay una regla que lo permita.

Por eso, «no llega porque no tiene dirección pública» es cierto y se queda corto. Anotar **lo primero** que falta ordena el trabajo. Antes de cambiar algo, conviene mirar también las otras dos.

Una máquina sin dirección pública puede salir por otros caminos, como un servicio que traduce direcciones (NAT). En esta clase no hay ninguno.

> **Fuentes:** qué necesita una máquina para salir a internet, de [VPC networks](https://docs.cloud.google.com/vpc/docs/vpc), «Internet access requirements»; que una ruta une un destino con una salida, y que no hay un aparato físico, de [Routes](https://docs.cloud.google.com/vpc/docs/routes); que las reglas tienen estado, de [VPC firewall rules](https://docs.cloud.google.com/firewall/docs/firewalls). Son de Google Cloud, en inglés, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: resumen, traducción y ejemplos propios. El orden de las tres preguntas es de esta clase. El puerto deportivo es inventado.
