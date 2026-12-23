# Una huella compara, no opina (7 min)

Una **función hash** (*hash function*) recibe datos de cualquier largo y devuelve un resultado de largo fijo. Ese resultado se llama **huella** o **hash**. Con SHA-256 son 256 bits (un bit vale 0 o 1), que se escriben como 64 dígitos hexadecimales: del 0 al 9 y de la `a` a la `f`.

Tres cosas de SHA-256 alcanzan para empezar:

- **Los mismos datos dan siempre la misma huella.** En tu máquina, en la mía y dentro de diez años.
- **Un cambio mínimo da otra huella**, muy distinta. Mirá lo que pasa al cambiar un solo dígito:

  ```text
  pieza roja, 41 x 18 mm   48eb32b8d289…
  pieza roja, 41 x 19 mm   8c1e3799d8af…
  ```

- **No lleva clave.** Quien tiene el archivo puede calcular su huella. No hace falta permiso ni ser quien lo escribió.

La tercera es la que más se olvida, y de ella sale todo lo demás.

> **Fuente:** los dos primeros párrafos y la idea de comparar dos huellas salen de [SP 800-175B Rev. 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-175Br1.pdf), §3.1, de Elaine Barker, NIST, dominio público en Estados Unidos. Cambios: síntesis en español y ejemplos propios, calculados con Python.

## Un caso resuelto

**Caso ficticio.** Un taller de vitrales publica tres plantillas de corte en una carpeta compartida. En la misma carpeta deja `HUELLAS.txt`, la lista con el SHA-256 de cada una. Otro taller baja la carpeta el miércoles y corre el control:

```text
borde.csv: OK
escalera.csv: OK
roseton.csv: OK
```

¿Se puede cortar el vidrio? Vamos por partes.

1. **Qué hizo el programa.** Calculó la huella de cada archivo que bajaste y la comparó con la que está escrita en la lista que bajaste. Nada más.
2. **Qué queda probado.** Que cada archivo coincide con **esa lista**. No mira quién la escribió ni cuándo.
3. **Quién pudo escribir la lista.** Está en la misma carpeta. Quien puede cambiar `roseton.csv` ahí también puede cambiar `HUELLAS.txt`. Le alcanza con correr el mismo comando que usó el taller.
4. **La conclusión.** Si alguien entró a la carpeta el martes, cambió una medida y rehízo la lista, el miércoles ves exactamente estos tres `OK`. Con esta salida no se distingue ese caso del normal.

La guía del NIST lo dice así: si se usa un hash solo, no hay garantía de que alguien no haya alterado los datos y calculado un hash nuevo. Por eso no recomienda usarlo solo, salvo que ese riesgo sea muy bajo. Su ejemplo es el de datos que manda una fuente confiable, cuando lo único que se quiere notar es un daño en el camino.

> **Fuente:** adaptado de [SP 800-175B Rev. 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-175Br1.pdf), §4.2.1, de Elaine Barker, NIST, dominio público en Estados Unidos. Cambios: traducción, resumen y caso propio.

## Una falla no rehace la lista

Entonces, ¿la lista de la misma carpeta no sirve para nada? Sirve para otra cosa. Si se corta la bajada y `roseton.csv` te queda por la mitad, el control da `FAILED`. Una conexión que se corta daña un archivo, pero no se toma el trabajo de actualizar la lista.

Esa es la diferencia que importa. **Una falla cambia una cosa sola. Una persona, o un programa con permiso, puede cambiar las dos.**

Y hay algo que ninguna lista te dice, esté donde esté: si las medidas son correctas. La huella de una plantilla equivocada es tan válida como la de una buena.
