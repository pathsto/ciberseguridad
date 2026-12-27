# Qué se puede afirmar (8 min)

Un hash contesta una sola pregunta: **¿estos dos contenidos son iguales?** Todo lo demás sale de otro lado.

## Si dan igual

Podés escribir que la copia tiene el mismo contenido que el original **en el momento en que calculaste cada hash**. No podés escribir:

- que el disco estaba intacto antes de copiarlo;
- que nadie entró en ese equipo;
- que lo que dicen sus archivos es verdad.

Un disco alterado el lunes y copiado el martes da dos hashes iguales. La copia es buena, y es buena copia de un disco alterado.

## Si dan distinto

Podés escribir que **no son iguales**, y nada más. El hash no dice cuánto cambió: un byte y un millón dan, los dos, un número que no se parece en nada.

Para saber cuánto y dónde se comparan los bytes. `cmp -l` recorre los dos archivos y muestra un renglón por cada diferencia:

```text
$ cmp -l copia.img otra.img
 5000  60  61
 9001   0 131
```

- La primera columna es la **posición**, contada desde 1.
- Las otras dos son el valor del byte en cada archivo, escrito en base 8. `60` es el carácter `0` y `61`, el `1`.

Estas dos salidas son inventadas, para leerlas. Dicen que hay dos bytes distintos y dónde están. **No dicen** quién los cambió, cuándo ni a propósito o por error. Tampoco dicen cuál de los dos archivos es el bueno: eso sale de comparar cada uno con el hash del original.

**Pocos bytes no quiere decir poco importante.** El que pasa de `0` a `1` puede ser la hora de un turno o un permiso. Y mil bytes distintos pueden caer en espacio libre.

## La ficha

Lo que hiciste se anota mientras lo hacés:

| Qué | Para qué |
| --- | --- |
| Qué se copió y a dónde | Saber de qué disco habla |
| El programa y su versión | Que otra persona pueda repetirlo |
| Cuándo empezó y terminó, en UTC | Ubicarlo entre lo demás que pasó |
| Los tres hashes, enteros | Poder comprobarlo más adelante |
| Quién la hizo | Saber a quién preguntarle |

De un disco de verdad se anotan además la marca, el modelo, el número de serie y la capacidad.

La ficha y los hashes se guardan **en otro lugar** que la imagen. Si están juntos, quien pueda cambiar la imagen puede cambiar también el hash, y todo vuelve a coincidir.

En la **bitácora**, la lista de lo que se supo, se decidió y se hizo, la copia es una acción:

```text
numero,hora_hecho,hora_anotado,quien,tipo,que,motivo,evidencia,corrige
9,2027-03-02T15:55:00Z,2027-03-02T15:58:00Z,amalia,accion,Copió el disco de la recepción,Se estudia la copia y no el original,"ficha 1, sha256 7c1e…",
```

Las columnas son el número, cuándo pasó, cuándo se anotó, quién, el tipo, qué, el motivo, la evidencia y qué entrada corrige.

## Con un disco de verdad

En la práctica, el original es un archivo. Con un disco se agrega un **bloqueador de escritura** (*write-blocker*): un aparato que va entre el disco y la computadora y no deja pasar ninguna escritura. Hace falta porque muchos escritorios montan solos lo que se enchufa.

Y dos cuidados con `dd`, el programa que copia byte por byte:

- `if=` es de dónde lee y `of=`, dónde escribe. **Si los das vuelta, pisa el original.** Leé el comando dos veces.
- Copiar un disco ajeno pide autorización. El NIST pide que esté escrito quién puede decidirlo y quién puede hacerlo.

## Para llevarte

- Archivo por archivo se pierde lo borrado y el espacio libre. El disco entero los trae.
- Son tres hashes: el original antes, la copia y el original después.
- `ro` no le impide a ext4 completar lo pendiente. Un dispositivo de solo lectura, sí.
- Un hash igual dice que dos contenidos coinciden. No dice que el disco estuviera intacto antes.

> **Fuente:** el bloqueador de escritura, qué se documenta, guardar los hashes aparte y quién puede copiar, de los §§4.2.1 y 4.2.2 de la [SP 800-86](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf) del NIST, dominio público en Estados Unidos. Cambios: traducción y paráfrasis. **Solo enlace:** `if=` y `of=`, de [dd(1)](https://manpages.debian.org/trixie/coreutils/dd.1.en.html); `cmp -l`, de [cmp(1)](https://manpages.debian.org/trixie/diffutils/cmp.1.en.html), y que cuenta desde 1 y muestra los valores en base 8, del [manual de diffutils](https://www.gnu.org/software/diffutils/manual/html_node/cmp-Options.html). Los ejemplos son propios.
