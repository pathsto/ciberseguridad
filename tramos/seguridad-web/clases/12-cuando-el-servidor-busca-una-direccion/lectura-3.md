# De la revisión a la conexión

## Dos preguntas, dos respuestas

Con la revisión hecha, parece que alcanza con esto:

```python
revisar(red.resolver(nombre))
return red.abrir(enlace)
```

`red.abrir` recibe el enlace, no la dirección. Así que vuelve a preguntar al DNS. Entre una pregunta y la otra pasa un instante, y la respuesta puede ser distinta: pública la primera vez, interna la segunda. Se revisó una dirección y se usó otra. Se conoce como **DNS rebinding**.

Preguntar dos veces y comparar no lo cierra: el cliente pregunta una tercera. Lo que lo cierra es que haya **una sola respuesta** y que la conexión use una dirección de esa respuesta:

```python
direcciones = red.resolver(nombre)
revisar(direcciones)
respuesta = red.conectar(direcciones[0], nombre, ruta, 10)
```

El nombre se sigue mandando. El servidor de destino lo necesita para saber qué página dar, y el certificado se comprueba contra ese nombre, no contra la dirección. En un programa real, fijate cómo lo permite tu cliente HTTP; con `curl`, por ejemplo, está la opción `--resolve`.

## El destino que cambia después

La página pública contesta: «esto se mudó, está en `https://127.0.0.1/panel`». Es una **redirección**, y un cliente común la sigue solo. La dirección nueva la escribió el otro servidor, y nadie la revisó.

La regla del taller es no seguirlas. Si algún día hicieran falta, cada una es un enlace nuevo y pasa por **toda** la revisión, con un máximo de saltos.

Vale también para un proveedor de la lista. La lista dice en quién confiamos para el primer pedido. No dice adónde nos puede mandar.

## Cuánto y hasta cuándo

Un destino público también puede hacer daño sin ser interno: con una página enorme, o con una que manda un poco cada tanto y no termina nunca. Mientras tanto, el servidor está ocupado.

- **Tamaño.** Se cuenta lo que va llegando y se corta al pasar el máximo. El tamaño que anuncia el otro lado es un dato ajeno.
- **Tiempo.** El tiempo de espera de una conexión suele valer **por cada espera**. Una página que manda un pedazo cada 4 segundos nunca llega a los 10. Hace falta además un tope **total**, medido desde el principio.

## Dos funciones, las mismas reglas

El agente usa la misma función que las fichas, sin la lista. No importa quién eligió el enlace: el agente lo tomó de un comentario, y el comentario lo escribió otra persona. Pedirle al agente que «no abra páginas internas» no pone ningún límite. El límite está en la herramienta.

Lo que vuelve también es texto ajeno. Se muestra como texto, y no se obedece.

## Qué agrega la red

Las reglas del programa pueden fallar, o alguien puede escribir mañana otra función que no las use. Un filtro en la red limita adónde puede conectarse ese servidor, sin importar qué función lo pidió. Por ejemplo: hacia afuera, solo el puerto 443; hacia la red interna, nada.

Tiene sus límites. Un pedido a `127.0.0.1` **no sale de la máquina**, así que un filtro puesto en el router no lo ve. Y el filtro no sabe si un destino público es el que correspondía. Son dos defensas, y una no reemplaza a la otra.

También importa qué hay del otro lado. Un panel que pide una cuenta no se abre solo porque el pedido venga de adentro.

## Para decidir sin ayuda

Caso ficticio. Un centro de copiado imprime documentos desde un enlace. El programa revisa todas las direcciones, se conecta a la que revisó y rechaza las redirecciones. Después le pasa la página a otro programa que la convierte en PDF, y ese programa baja por su cuenta las imágenes que la página nombra. ¿Queda algún destino que elija otra persona? Pensalo antes del chequeo.

## Para llevarte

- El pedido lo hace el servidor. Lo que importa es qué alcanza el servidor.
- Si los destinos se conocen, una lista con nombres completos. Si no, solo direcciones públicas, revisadas todas.
- Conectate a la dirección que revisaste. No sigas redirecciones. Poné un tope de tamaño y uno de tiempo total.
- La red limita lo que el programa dejó pasar, y no ve lo que no sale de la máquina.

> **Fuente:** *DNS rebinding*, conectarse a la dirección revisada sin perder el nombre, desactivar las redirecciones y el filtro en la red, adaptados de «Case 1» y «Case 2» en [Server-Side Request Forgery Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Las redirecciones que esquivan la revisión y separar el servicio que hace pedidos, de [Server-side request forgery (SSRF)](https://developer.mozilla.org/en-US/docs/Web/Security/Attacks/SSRF), de colaboradores de MDN, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es). Que los límites de una herramienta no dependen del agente, de los §§1 y 2 de [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), de OWASP, con la misma licencia. Cambios: resumen, traducción y ejemplos propios. Los topes de tamaño y de tiempo total, el caso y los programas son propios.
