# Una clave para cada archivo, y otra para las claves

## El secreto se mudó

Caso ficticio. Una cooperativa busca trufas en el monte. Una **trufera** es el lugar donde crecen, y quien lo conoce puede ir a cosechar. Por eso guarda cada ubicación en un archivo cifrado con AES-GCM, el cifrado autenticado de la clase 5: abre solo con la clave que lo cifró, y si algo no coincide avisa con `InvalidTag`.

Antes había que cuidar los archivos. Ahora los puede ver cualquiera, y lo que hay que cuidar es la **clave**. El cifrado no eliminó el problema: lo achicó y lo cambió de lugar. Quedan tres preguntas, y conviene contestarlas antes de cifrar nada:

1. **¿Dónde vive?** En el código, no: lo lee quien lee el programa, y queda en cada copia. Al lado de los archivos, tampoco: quien copia la carpeta se lleva las dos cosas.
2. **¿Quién la usa?** Cada persona y cada programa que la tiene puede abrir todo lo que esa clave cifró.
3. **¿Cómo se cambia?** Algún día va a hacer falta. Ese día no es para empezar a pensarlo.

## Dos niveles

Con una sola clave para todo, cambiarla obliga a volver a cifrar todos los archivos, y dar permiso para uno es darlo para todos. Hay otra manera de ordenarlo, que se llama **envelope encryption**:

- Cada archivo se cifra con su propia **clave de datos** (*data key*), hecha al azar.
- Cada clave de datos se cifra con una **clave maestra** (*master key*). Cifrar una clave con otra se dice **envolverla** (*wrap*).

La clave de datos envuelta puede quedar al lado del archivo, porque está cifrada. La maestra vive en otro lugar. En la cooperativa se ve así:

```text
llavero, en otro lugar:   maestra m1
                              |  envuelve
ficha de ladera:          su clave de datos, cifrada      usa: m1
                              |  cifra
caja de ladera:           el texto, cifrado
```

En esta clase, la **caja** es el archivo cifrado, y la **ficha**, el papelito que lo acompaña. La ficha lleva también un **identificador**: el nombre de la maestra que se usó. No es secreto. Sirve para saber cuál buscar cuando hay más de una.

Para abrir `ladera` se hace el camino al revés: se lee la ficha, se busca `m1`, con ella se abre la clave de datos y con esa clave se abre la caja.

## Un caso resuelto

¿Qué puede leer quien se lleva cada cosa?

| Se copió… | ¿Qué lee? | Por qué |
| --- | --- | --- |
| La carpeta, con cajas y fichas | Ningún texto. Sí los nombres, los tamaños y qué maestra se usó | Las claves de datos están ahí, pero envueltas. Falta la maestra |
| La clave de datos de `ladera`, y su caja | `ladera` | Es la clave de un archivo solo, y no lleva a las demás |
| La maestra y la carpeta | Todo | Con la maestra abre cada ficha, y con cada clave de datos, su caja |

**Comprobación:** la primera fila es lo que se gana, y vale mientras la maestra esté en otro lugar. Si está en la misma carpeta, la primera fila se convierte en la última.

## Lo que no se elimina

Hay menos para esconder: una maestra en lugar de cientos de claves. Pero alguien tiene que poder usarla, y si se pierde la única copia, las cajas y las fichas no alcanzan para volver a leer nada. Nadie puede recuperarlas, tampoco quien las cifró.

> **Fuente:** que las claves no van en el código, que conviene guardarlas separadas de los datos, y los dos niveles de claves, de [Cryptographic Storage](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html); que lo cifrado con una clave perdida no se recupera, de [Key Management](https://cheatsheetseries.owasp.org/cheatsheets/Key_Management_Cheat_Sheet.html). Las dos son guías de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción, paráfrasis y ejemplo propio. Cuándo aparece `InvalidTag`, de [Authenticated encryption](https://cryptography.io/en/stable/hazmat/primitives/aead/), de la biblioteca cryptography, que solo se enlaza. El caso y los nombres «caja» y «ficha» son propios.
