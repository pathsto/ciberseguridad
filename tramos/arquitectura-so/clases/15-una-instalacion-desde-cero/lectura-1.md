# Otra máquina es otra pregunta

## «Acá anda» no es una prueba

Caso ficticio. El sobrino de Marta corre los tres scripts de la clase 14 en el servidor de la ferretería. El 2 dice `igual` tres veces y el 3 termina en `listo`. «Con esto monto otro servidor cuando quiera», dice. La semana siguiente instala Debian en una segunda máquina virtual, copia los scripts y corre el segundo:

```text
$ sudo ./2-sitio.sh / 8080; echo "salida: $?"
./2-sitio.sh: falta /srv/ferreteria/precios, o no la puedo ver. No cambié nada.
salida: 1
```

El script no se rompió: hizo lo que tenía que hacer. Lo que falló es la idea de que los tres scripts eran **todo** lo que hacía falta. En la primera máquina, la carpeta estaba desde la clase 9. Nadie la volvió a mirar, porque siempre estuvo.

Repetir en la misma máquina contesta una pregunta: ¿correrlo de nuevo deja lo mismo? Montar otra contesta una distinta: ¿**lo que está escrito alcanza**, o el resultado dependía de algo que la primera ya tenía?

## Qué segunda máquina sirve

No cualquier máquina contesta la segunda pregunta. Lo que importa es qué trae puesto:

| Dónde se prueba | Qué trae de la primera | Qué puede mostrar |
| --- | --- | --- |
| La misma, otra vez | Todo | Que se puede repetir |
| Un clon hecho hoy | Todo: el disco es una copia | Que el clon arranca y sigue andando |
| Una snapshot de la primera, de antes de instalar nginx: un estado guardado al que se puede volver | La carpeta de la clase 9, las cuentas, lo que hayas instalado antes | Que alcanza **desde ahí** |
| Una instalación nueva | Nada, salvo lo que elijas igual al instalar | Que alcanza lo escrito, desde un Debian recién instalado |

La última es la que más cuesta y la que más dice. La anteúltima queda a mitad de camino: sirve si anotás desde dónde partió. Un clon parece otra máquina, y para esta pregunta es la misma.

Se puede empezar todavía más barato, en una carpeta que imite una máquina recién instalada. Encuentra los requisitos y el orden, que son buena parte de los problemas. No dice nada de apt, de nginx ni de systemd.

## Un caso resuelto: qué dependía de la primera

El sobrino hace una lista de lo que la primera máquina ya tenía y nadie había escrito como un paso:

| Qué tenía la primera | Qué pasa en una nueva | Dónde se nota |
| --- | --- | --- |
| `/srv/ferreteria/precios`, desde la clase 9 | No está | En el 2, antes de cambiar nada |
| `lista.txt` adentro | No está | Recién en el 3: el 2 mira la carpeta, no la lista |
| Carpetas en 751 y 755 | Quedan como las cree la cuenta que las haga | En el 3, con un 403, **si quedaron cerradas para las demás cuentas** |
| nginx y curl ya instalados | Hay que bajarlos | En el 1, si no hay red |
| Los scripts con permiso de ejecución | Puede perderse al copiarlos | Antes de la primera línea del script |
| El 8080 sin otro sitio | Puede haber otro | **Quizás en ningún lado** |

1. **Una fila puede tapar a otra.** El 2 se detiene en la primera carpeta que falta. En una máquina nueva tampoco está `/etc/nginx/sites-available`, si no se corrió el 1, y el mensaje no lo dice. Un requisito que falta no prueba que sea el único.
2. **No todo aparece donde está la causa.** La lista falta desde el principio y se nota al final. El paso que falla es el primero que **necesitó** lo que no estaba.
3. **La última fila es la peor.** Si otro sitio contesta en el mismo puerto y también tiene un `lista.txt`, los tres scripts salen con 0. La lectura 3 vuelve sobre eso.

`ORDEN.md` nombraba la carpeta y los permisos en «Antes de empezar». Pero decía que tenían que estar, no cómo dejarlos. En la primera máquina esa línea se leía y se pasaba de largo.

## Dependencias que son un nombre

Hay otra clase de dependencia que no es un archivo que falta, sino un dato de la primera máquina escrito adentro del script: su nombre, su dirección de red, la carpeta de quien lo escribió. Los tres de la clase 14 no tienen ninguna. Se buscan leyendo: `hostname`, `/home/`, una dirección que no sea `127.0.0.1`. En la máquina donde se escribió, ese dato siempre acierta.

Antes de seguir, sin volver a la tabla: si el sobrino crea ahora la carpeta vacía y corre otra vez el 2, sin haber corrido el 1, ¿qué va a decir?

> **Fuente:** qué copia un clon y qué guarda una snapshot, de «Cloning a Virtual Machine» y «Snapshots» en el [manual de VirtualBox](https://www.virtualbox.org/manual/topics/working-with-vms.html), que solo se enlaza. El mensaje de `2-sitio.sh` es el de la clase 14; se observó en una carpeta de prueba, sin `sudo`, y acá se muestra con la ruta que tendría en el servidor. El caso y las tablas son propios. Nada de esta clase se corrió en una segunda máquina virtual.
