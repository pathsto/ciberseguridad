# Lo que una regla de red no protege (7 min)

Ya podés decir si alguien llega a una máquina. Queda lo que no está en ninguna máquina tuya.

## Hay otra puerta

El almacenamiento de archivos, el panel donde se cambia la configuración y las claves que se crean ahí son servicios del proveedor. Se usan a través de su **API**, la puerta por la que entran los pedidos, y esa puerta está en internet.

Un pedido de afuera para leer un archivo de un depósito va de quien pide al proveedor. **No pasa por tus máquinas ni por tu red**, así que tus reglas de firewall no lo ven. Lo que decide ahí es la **política de acceso**: quién puede pedir qué, y con qué credencial.

| Problema | ¿Lo frena cerrar puertos en tu red? | Qué lo frena |
| --- | --- | --- |
| Cualquiera entra a una máquina por el puerto 22 | Sí | Una regla, o sacarle la dirección pública |
| Un depósito quedó público | No | Su política |
| Alguien copió una clave de acceso | No: la usa desde su casa | Retirar la clave, y achicar lo que podía |
| Alguien que se fue entra al panel | No | Sacarle el acceso a su cuenta |

## A veces, las dos

Una máquina tiene la administración abierta a internet y corre con una identidad que lee todos los depósitos. Son dos excesos. Si cerrás el puerto, la identidad sigue leyendo de más. Si achicás la identidad, el puerto sigue abierto. Para dejar las dos cosas como corresponde hay que tocar **la red y la política**.

La pregunta que separa los casos: **si arreglo solo esto, ¿queda algo de lo que me preocupa sin arreglar?**

## La palabra «red» también aparece en una política

Algunos proveedores dejan escribir, en la configuración de un depósito, desde qué direcciones se aceptan pedidos. Google lo llama *bucket IP filtering*. Eso sí mira direcciones, pero es una opción del depósito, y no una regla de firewall de tu red. En esta clase cuenta como política de acceso, porque la decisión se toma en la puerta del proveedor.

Por eso la frase correcta no es «la red no importa». Es más corta: **cerrar puertos en tus máquinas no cierra la API**.

## Un caso para decidir

**Caso ficticio.** En una cantera, la base de datos no tiene dirección pública y nadie llega a ella desde afuera. Cada noche, un programa guarda una copia en un depósito. En el informe pone: «Los datos no se pueden leer desde internet, porque la base está en una red cerrada». Anotá qué parte está comprobada, qué parte no, y qué archivo pedirías para saberlo.

## Para llevarte

- Dirección, ruta y permiso, en ese orden. Lo primero que falta puede no ser lo único.
- Decide el número más chico, aunque otra regla sea más específica. Y hay que saber qué pasa si no habla ninguna.
- Una regla que nombra una identidad vale para toda máquina que la reciba.
- Tus reglas de firewall cuidan tus máquinas. El almacenamiento, el panel y las claves se cuidan con la política de acceso.

> **Fuentes:** el filtro por dirección de un depósito, de [Bucket IP filtering](https://docs.cloud.google.com/storage/docs/ip-filtering-overview), de Google Cloud, en inglés, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: resumen y traducción. La tabla y los casos son propios. La cantera es inventada.
