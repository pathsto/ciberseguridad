# ¿Es el archivo que se publicó?

## Un hash por archivo

El club de relojes (caso ficticio) consigue el modelo en safetensors. Ahora la pregunta es otra: ¿es el que publicó su autora, o cambió en el camino?

Un **hash** es un resumen de un archivo, de largo fijo. Con **SHA-256** son 64 dígitos, del 0 al 9 y de la `a` a la `f`. El mismo contenido da siempre el mismo hash, y cambiar un solo número da otro.

Un modelo rara vez es un archivo solo. Por eso se hace un **manifiesto** (*manifest*): una lista con el hash de cada archivo de la carpeta. El que publicó la autora, con los hashes recortados e inventados, es este:

```text
4b1e…  modelo.safetensors
c07a…  sonidos.txt
```

`sonidos.txt` dice qué quiere decir cada respuesta. Si alguien invierte sus renglones, el modelo contesta al revés sin que cambie un solo peso. Por eso va en la lista.

## Qué se compara

Quien recibe la carpeta calcula los hashes de nuevo y compara dos listas: lo **anotado** en el manifiesto y lo **hallado** en la carpeta. Hay tres diferencias posibles:

| Diferencia | Cómo se ve |
| --- | --- |
| **Cambiado** | El nombre está en las dos y el hash es otro |
| **Falta** | Está en el manifiesto y no en la carpeta |
| **Sobra** | Está en la carpeta y no en el manifiesto |

La última se escapa seguido. Un programa que recorre solo el manifiesto revisa que esté todo lo anotado, y nunca se entera de un archivo de más. Hay que recorrer también la carpeta.

## El manifiesto viene en la misma carpeta

Supongamos que todo coincide. ¿Qué quedó probado? Que la carpeta coincide **con el manifiesto que vino adentro**.

Una bajada que se corta daña un archivo y no se ocupa de rehacer la lista: ese caso se detecta. Pero quien puede cambiar los pesos en esa carpeta también puede calcular el hash nuevo y anotarlo. Entonces vuelve a coincidir todo.

La salida es conseguir **un hash por otro camino**: uno que no pueda cambiar quien cambió la carpeta. Alcanza con el del manifiesto, porque adentro están los demás. La autora lo muestra en su página:

```text
hash de MANIFIESTO.txt, versión 3.2: 91d0…
```

Ahora son dos comparaciones, y hacen falta las dos:

1. el hash del manifiesto que llegó, contra el de la página;
2. los archivos de la carpeta, contra ese manifiesto.

Y si alguien pudo cambiar también la página, este control no lo ve. Dice «es lo que muestra la página», ni más ni menos.

## Uno para completar

El club recibe esta carpeta, con el manifiesto de arriba:

```text
4b1e…  modelo.safetensors
c07a…  sonidos.txt
e552…  leer.py
```

El hash de `MANIFIESTO.txt` es 91d0…, como en la página. Completá en papel:

> Contra el manifiesto, la carpeta tiene ¿…? de más. Un programa que recorre solo el manifiesto diría ¿…?. El hash de la página dice que ¿…? es el publicado, y no dice nada de ¿…?.

Guardá tu respuesta: la vas a comparar en el chequeo.

> **Fuentes:** juntar los archivos de un modelo en una lista con el hash de cada uno está en «OMS Signature Format» de la [especificación OpenSSF Model Signing](https://github.com/ossf/model-signing-spec), de la OpenSSF. Solo enlace; contado con palabras propias. El manifiesto de la clase es más simple y no sigue ese formato. El caso y los hashes son inventados.
