# Corregir el paso, no la máquina

## El arreglo que esconde el problema

Caso ficticio. En la segunda máquina, el 3 falla: `curl` informa un 403. El sobrino mira los permisos, escribe `sudo chmod 755 /srv/ferreteria /srv/ferreteria/precios`, corre otra vez el 3 y ve `listo`. «Resuelto», dice.

Lo que quedó resuelto es **esa** máquina. Los scripts y la hoja dicen lo mismo que antes. En la tercera, el 403 va a volver. Y la segunda ya no sirve para probar nada: ahora también tiene algo que nadie escribió, como la primera.

La regla tiene tres pasos:

1. **Diagnosticar en la máquina.** Ahí se puede mirar y probar todo lo que haga falta.
2. **Corregir afuera**, en el lugar donde lo va a encontrar quien venga después.
3. **Empezar de cero** con lo corregido. La prueba vale cuando una corrida entera sale bien **sin tocar nada a mano**.

Para no reinstalar en cada vuelta, se saca una snapshot apenas termina la instalación y se vuelve a ella.

## Dónde va cada corrección

| Lo que dependía de la primera | Dónde se corrige | Ejemplo |
| --- | --- | --- |
| Un paso que faltaba | En la hoja, con su comando, o en un script | Crear `precios` con sus permisos |
| Algo que tiene que estar y nadie comprueba | En una comprobación que corre antes de cambiar nada | Que `www-data` pueda leer la lista |
| Un dato de la primera escrito como fijo | En un parámetro | El nombre del equipo adentro de una ruta |
| Un orden que se sabía de memoria | En la hoja, y si se puede, en la comprobación | La lista va antes que el 3 |
| Un dato que es de una persona | En la hoja: el script lo pide, no lo inventa | Los precios de Marta |

La última fila pone un límite. Un script podría crear un `lista.txt` vacío para que el 3 no falle. Saldría con 0 y publicaría una lista sin precios. Eso no corrige el requisito: lo esconde.

Los tres scripts de la clase 14 quedan como están. Lo que suma la práctica es uno que va antes, `0-requisitos.sh`: mira lo que los otros necesitan y ninguno crea, y no cambia nada. A diferencia del 2, no se detiene en la primera falta, y las dice todas juntas. En una máquina nueva suelen ser varias.

## Cuando todo sale con 0

Caso ficticio. La tercera máquina no es nueva: el sobrino la usaba para otra cosa y tiene un sitio viejo, `agenda`, activo en el mismo puerto. Los dos archivos dicen `listen 127.0.0.1:8080;`. Corre los tres scripts, y los tres salen con 0. El 3 dice `listo: 127.0.0.1:8080 entrega lista.txt`. Abre la dirección y lee:

```text
lunes 9 h
```

Cuando dos sitios tienen la misma dirección y el mismo puerto, y ninguno dice para qué nombre es, nginx contesta con el primero que leyó. `sites-enabled` se lee en orden alfabético, y `agenda` va antes que `ferreteria`. Según su código fuente, `nginx -t` escribe un aviso, `conflicting server name`, y sale con 0 igual.

El 3 comprueba que **alguien** entregue **un** `lista.txt`. Nunca prometió más: el 0 vale lo que mira la comprobación. Para saber si es la lista de Marta hay que comparar el contenido con el original. En la primera máquina esto nunca se notó, porque no había otro sitio.

## Comparar dos máquinas

Con las cinco fotos de la clase 13 se puede comparar la primera máquina con la segunda. No van a dar iguales, y no tienen por qué. Cada diferencia se pone en uno de tres grupos:

- **Es propia de cada máquina.** El nombre en `/etc/hostname` y el identificador de `/etc/machine-id`, que se genera al instalar o en el primer arranque. Si este último da **igual**, lo más probable es que sea un clon.
- **La primera tenía algo de más.** Un programa que instalaste para otra clase. Se anota y no se copia.
- **Cambia el resultado.** El archivo del sitio, los permisos del camino, los puertos abiertos. Se busca la causa.

Lo que escribió el 2 con el mismo puerto tiene que dar el mismo hash, el número que se calcula con el contenido, en las dos. Y lo que ninguna foto mira, no se comparó: el contenido de la lista, por ejemplo.

## Una decisión para el chequeo

Caso ficticio. El sobrino corrige la hoja, vuelve a la snapshot y empieza de cero. El 0, el 1 y el 2 salen con 0. El 3 falla con un mensaje nuevo. Lo arregla, anota el arreglo en la hoja, corre solo el 3 y sale con 0. Son las once de la noche y Marta pregunta si ya se puede montar otro servidor siguiendo la hoja. Escribí qué le contestarías y qué falta. La lectura no lo resuelve.

## Para llevarte

- Una máquina nueva prueba si lo escrito alcanza. La misma, o su clon, no.
- El código dice si falló; el mensaje y quién lo escribió dicen en qué paso. El paso que falla puede no ser donde está la causa.
- La corrección va en el script o en la hoja. Después se empieza de cero, sin tocar nada a mano.
- Un 0 vale lo que mira la comprobación. Que conteste algo no prueba que conteste lo tuyo.

> **Fuente:** que contesta el primer sitio del puerto si ninguno coincide con el nombre pedido, de [How nginx processes a request](https://nginx.org/en/docs/http/request_processing.html); el aviso, de [ngx_http.c](https://github.com/nginx/nginx/blob/release-1.26.3/src/http/ngx_http.c), y el orden de lectura, de la función `glob` que usa [ngx_files.c](https://github.com/nginx/nginx/blob/release-1.26.3/src/os/unix/ngx_files.c), los dos de nginx 1.26.3; qué guardan `/etc/hostname` y `/etc/machine-id`, de [hostname(5)](https://manpages.debian.org/trixie/systemd/hostname.5.en.html) y [machine-id(5)](https://manpages.debian.org/trixie/systemd/machine-id.5.en.html). Todo eso solo se enlaza. Los casos y las tablas son propios. Lo de los dos sitios se probó con un imitador, no con nginx.
