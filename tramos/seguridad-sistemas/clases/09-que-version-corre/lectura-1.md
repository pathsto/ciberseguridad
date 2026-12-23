# De dónde viene el paquete

## Tres preguntas

Sale el aviso de un fallo de seguridad en un programa que usás. Actualizás, el comando termina sin errores y alguien pregunta: «¿ya estamos cubiertos?». Para contestar hacen falta tres respuestas, y cada una tiene su propia evidencia:

1. **¿De dónde viene el paquete?** ¿Lo publicó Debian y llegó sin cambios?
2. **¿La versión instalada trae el arreglo?** Un número más alto no alcanza para saberlo, y uno que parece viejo tampoco.
3. **¿Lo que está corriendo ya es lo nuevo?** Cambiar un archivo no cambia el programa que ya estaba andando.

Una respuesta no contesta las otras. En esta lectura va la primera.

## Una firma y dos hashes

Un **paquete** es un archivo `.deb` con un programa y sus instrucciones de instalación. En Debian los instala `apt`, que los baja de un **repositorio**: un sitio con los paquetes y sus listas.

Los `.deb` de Debian no suelen llevar una firma propia. Lo que se firma es una lista, y desde ahí se llega a cada paquete con **hashes**. Un hash, como los de SHA-256, es un número que se calcula con el contenido de un archivo: si cambia una letra, da otro.

| Archivo | Qué trae | Cómo se comprueba |
| --- | --- | --- |
| `InRelease` | El hash de cada lista `Packages` | Con su **firma**, que viene en el mismo archivo |
| `Packages` | Nombre, versión y hash de cada paquete | Su hash tiene que estar en `InRelease` |
| `sudo_….deb` | El programa | Su hash tiene que estar en `Packages` |

La **firma digital** se hace con una clave privada, que guarda Debian, y se comprueba con la clave pública que forma pareja con ella. Las públicas de Debian están en tu máquina, en `/usr/share/keyrings`, desde que la instalaste.

`apt` recorre esta cadena solo. En Debian 13 le pide la comprobación de la firma a un programa llamado `sqv`. En la práctica lo vas a usar a mano.

## Un caso resuelto

Caso ficticio. Ofelia cuida el servidor de una cooperativa de apicultores. Baja las listas y un paquete desde un **espejo**, una copia del repositorio que mantiene otra organización. Alguien con acceso a ese espejo cambió el paquete. ¿Dónde se corta?

1. **Cambió solo el `.deb`.** Su hash ya no es el que dice `Packages`. Se corta ahí.
2. **Cambió también `Packages`**, para que coincida. Ahora el hash de `Packages` no es el que dice `InRelease`. Se corta un paso antes.
3. **Cambió también `InRelease`.** La firma ya no verifica, porque el texto firmado era otro. Para hacer una firma nueva hace falta la clave privada de Debian, que el espejo no tiene.

Por eso alcanza con una firma para miles de paquetes, y por eso se puede bajar de un espejo ajeno.

## Qué se firma exactamente

`InRelease` es un texto común con dos marcas. Lo firmado está entre la primera marca y el bloque de la firma:

```text
-----BEGIN PGP SIGNED MESSAGE-----
Hash: SHA256

Origin: Debian
Label: Debian
…
-----BEGIN PGP SIGNATURE-----
…
-----END PGP SIGNATURE-----
```

Lo que alguien escriba **antes** de la primera marca no forma parte de lo firmado. Tampoco cuentan los espacios al final de una línea. Por eso, después de comprobar la firma, hay que usar el texto que salió verificado, y no el archivo entero.

## Lo que la firma no dice

- **Que el programa no tenga fallos.** Dice quién publicó la lista y que nadie la cambió. En marzo de 2024 se descubrió código malicioso en `xz`, metido en los archivos que publicaba el proyecto original. Debian avisó que esas versiones habían llegado a sus ramas de prueba, `testing` y `unstable`. La cadena de la que hablamos funcionaba: entregó sin cambios lo que Debian había empaquetado.
- **Que sea la última lista.** Un espejo atrasado entrega un índice viejo con su firma buena. Por eso algunos índices traen una fecha de vencimiento, `Valid-Until`.
- **Que sea el paquete de quien vos querés.** Al sumar un repositorio ajeno, sumás también su clave. Desde ahí, sus paquetes pasan igual de bien.
- **Que los archivos instalados sigan iguales.** Se comprueba lo que se baja. Después, quien tenga permisos de administración puede cambiarlos.

Antes del chequeo, tapá la tabla y decí de memoria qué archivo lleva la firma y cómo se llega desde ahí hasta el `.deb`.

> **Fuente:** la cadena de la firma a los hashes y que los paquetes no suelen ir firmados, adaptado de [El manual del Administrador de Debian, §6.6](https://debian-handbook.info/browse/es-ES/stable/sect.package-authentication.html), de Raphaël Hertzog y Roland Mas, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.es). Cambios: paráfrasis, tabla y caso propios. Qué protege la cadena y que confiar en un repositorio no es confiar en que sus paquetes no traigan código malicioso, de [apt-secure(8)](https://manpages.debian.org/trixie/apt/apt-secure.8.en.html). Que `apt` usa `sqv`, de las dependencias de [su paquete en Debian 13](https://packages.debian.org/trixie/apt). Los espacios al final de línea, del §7.2 del [RFC 9580](https://www.rfc-editor.org/rfc/rfc9580.html#section-7.2). El caso de `xz`, del aviso [DSA-5649-1](https://lists.debian.org/debian-security-announce/2024/msg00057.html). Para qué sirve `Valid-Until`, de [sources.list(5)](https://manpages.debian.org/trixie/apt/sources.list.5.en.html). Estos cinco solo se enlazan.
