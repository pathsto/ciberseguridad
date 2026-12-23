# Direcciones que pasan por una tabla

En una computadora corren varios programas a la vez, y cada uno se escribió como si tuviera toda la memoria para él, empezando por la dirección 0. Además, la suma de lo que piden puede no entrar en la memoria principal. El disco tiene lugar de sobra, pero según el curso del MIT es unas 100 000 veces más lento que la DRAM, como dijo el video del disco magnético.

La solución, que según Wikipedia es parte esencial de la mayoría de los sistemas operativos actuales, es la **memoria virtual** (*virtual memory*).

## Dos clases de direcciones

- La **dirección virtual** (*virtual address*) es la que usa el programa: la que aparece en sus instrucciones y en su contador de programa.
- La **dirección física** (*physical address*) es la del lugar real en la memoria principal.

Entre la CPU y la memoria hay un circuito, la **unidad de gestión de memoria** (*memory management unit*, MMU), que traduce cada dirección virtual a una física, en cada acceso: al buscar una instrucción y al leer o escribir un dato. La traducción cambia **la dirección**, el nombre del lugar, no el valor que hay adentro: es la diferencia entre dirección y valor de la clase anterior, ahora con un paso más.

## Páginas y frames

Traducir dirección por dirección pediría una tabla enorme. Por eso la memoria virtual se divide en **páginas** (*pages*) y la física en **frames** (marcos) del mismo tamaño. Una dirección virtual tiene dos partes:

- el **número de página**, que dice en qué página está;
- el **offset** (desplazamiento), que dice en qué lugar de la página.

Para cada programa, el sistema operativo arma una **tabla de páginas** (*page table*) que dice, para cada página, si está en la memoria principal y en qué frame. La MMU busca el número de página en esa tabla, obtiene el frame y le pega el mismo offset. El offset no cambia: el lugar dentro del frame es el mismo que dentro de la página.

## El modelo de esta clase

Seguimos en decimal, para hacerlo a mano. Es un modelo ficticio:

- Cada programa ve 100 direcciones virtuales, de 00 a 99, en páginas de 10. La **primera cifra es el número de página** y la **segunda, el offset**: la dirección 47 está en la página 4, en el lugar 7.
- La memoria física tiene 300 lugares, de 000 a 299, en 30 frames de 10, numerados de 00 a 29.
- La dirección física es

$$
\text{física} = \text{frame} \times 10 + \text{offset}
$$

Esta es la tabla de páginas de un programa, el programa A:

| Página | ¿En memoria? | Frame |
| --- | --- | --- |
| 0 | sí | 12 |
| 1 | sí | 07 |
| 2 | no: está en el disco | |
| 3 a 9 | sin asignar | |

```mermaid
flowchart LR
  accTitle: Cómo se traduce la dirección virtual 05 del programa A
  accDescr: La dirección virtual 05 se separa en página 0 y offset 5. La tabla de páginas del programa A dice que la página 0 está en el frame 12. Con el frame 12 y el mismo offset sale la dirección física 125.
  V[Dirección virtual 05] --> P[Página 0]
  V --> D[Offset 5]
  P --> T[Tabla de A: página 0 en el frame 12]
  T --> F[Dirección física 125]
  D --> F
```

Un caso resuelto: el programa A lee su dirección 05. La página es la 0 y el offset, 5. La tabla dice que la página 0 está en el frame 12. La física es $12 \times 10 + 5 = 125$.

Ahora completalo vos en papel, sin seguir leyendo: el programa A lee su dirección 18. Anotá la página, el offset, el frame y la dirección física. Después anotá qué pasa si lee su dirección 27. Los dos van al chequeo.

## En binario

Las computadoras reales hacen lo mismo en binario. El tamaño de página es una potencia de 2: si una página tiene $2^p$ lugares, los $p$ bits de abajo de la dirección son el offset y el resto es el número de página. Con direcciones de $n$ bits hay

$$
2^{n-p}
$$

páginas virtuales, y la tabla de páginas tiene una entrada por cada una. El curso del MIT da como tamaño típico de página entre 4 KB y 16 KB. Con páginas de $2^{12} = 4096$ bytes y direcciones virtuales de 32 bits, el offset ocupa 12 bits y el número de página, $32 - 12 = 20$: la tabla tiene $2^{20}$ entradas, alrededor de un millón.

## Una caché para la tabla

La tabla de páginas está en la memoria principal. Entonces, cada acceso costaría dos: uno para leer la entrada de la tabla y otro para el dato. Para evitarlo, la CPU guarda las traducciones usadas hace poco en una caché propia, el **TLB** (*translation lookaside buffer*). Según el curso del MIT, suele haber un hit en más del 99 % de los accesos: un programa usa pocas páginas a la vez.

> **Fuente:** adaptado de [Memoria virtual](https://es.wikipedia.org/w/index.php?title=Memoria_virtual&oldid=171377864) y de [Paginación de memoria](https://es.wikipedia.org/w/index.php?title=Paginaci%C3%B3n_de_memoria&oldid=164595704), de colaboradores de Wikipedia, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). El disco 100 000 veces más lento, el tamaño típico de página, la cuenta de 32 bits con páginas de 4 KB y los hits del TLB salen de las [diapositivas anotadas de la unidad 16](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c16/c16s1/) de Computation Structures, de Chris Terman, MIT OpenCourseWare, que solo se enlazan ([CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.es)). Cambios: recorte y traducción; el modelo decimal, la tabla del programa A, el diagrama y el caso a completar son propios.
