# Dos tablas para cada dirección

Las instrucciones del guest corren en la CPU real, así que sus accesos a memoria pasan por la MMU real. Pero el Linux de Norte cree tener una memoria física propia, que empieza en 0, y arma sus tablas como si fuera el dueño de la máquina. Esa memoria es, en realidad, memoria del host que le dio el hipervisor.

## Tres clases de direcciones

- La **dirección virtual** de un programa del guest: la que usan sus instrucciones.
- La **dirección física del guest** (*guest physical address*): la que el sistema guest cree que es física. La escribimos «física» entre comillas cuando hace falta recordarlo.
- La **dirección real** (*host physical address*, o *machine address*): el lugar de verdad en la memoria del host.

Por eso hay **dos tablas**:

1. La del sistema guest, una por programa: página del programa → frame del guest.
2. La del hipervisor, una por máquina virtual: frame del guest → frame real.

En los dos pasos el offset se conserva.

## El modelo de esta clase

Usamos un modelo decimal, ficticio: páginas de 10, la primera cifra de una dirección virtual es la página y la segunda, el offset. La memoria real del host tiene 300 lugares, en 30 frames de 10, numerados de 00 a 29.

La máquina virtual Norte tiene 100 lugares de memoria «física», en 10 **frames del guest**, numerados de 0 a 9. Dentro de Norte corre un programa, J. Estas son las dos tablas:

| Página de J | La arma el Linux de Norte |
| --- | --- |
| 0 | frame del guest 3 |
| 1 | frame del guest 7 |
| 2 | en el disco de Norte |
| 3 a 9 | sin asignar |

La tabla que arma el hipervisor para Norte, frame del guest → frame real: 0 → 04; 1 → 09; 2 → 13; 3 → 21; 4 → 02; 5 → en el disco del host; 6 → 16; 7 → 18; 8 → 27; 9 → 12.

## Un caso resuelto

J lee su dirección 14.

```mermaid
flowchart LR
  accTitle: Cómo llega la dirección 14 de J a la memoria real
  accDescr: La dirección virtual 14 de J está en la página 1, offset 4. La tabla de J, que arma el Linux de Norte, pone la página 1 en el frame del guest 7: la dirección física del guest es 74. La tabla del hipervisor para Norte pone el frame del guest 7 en el frame real 18: la dirección real es 184.
  A[Virtual 14 de J] -->|tabla de J: página 1 en el frame 7| B[Física del guest 74]
  B -->|tabla de Norte: frame 7 en el frame real 18| C[Real 184]
```

1. La 14 está en la página 1, con offset 4.
2. La tabla de J pone la página 1 en el frame del guest 7: la física del guest es $7 \times 10 + 4 = 74$. Hasta acá, todo lo que el Linux de Norte sabe.
3. La tabla de Norte pone el frame del guest 7 en el frame real 18: la dirección real es $18 \times 10 + 4 = 184$.

El 4 del final pasa intacto por las dos tablas: real = frame real × 10 + offset.

Ahora completalo vos en papel, sin seguir leyendo: J lee su dirección 06. Anotá la página, el frame del guest, la física del guest, el frame real y la dirección real. Después anotá qué pasa si J lee su dirección 25, y quién tiene que resolverlo. Los dos van al chequeo.

## Quién recorre las dos tablas

Traducir dos veces encarece cada acceso. Una solución por software es la **shadow page table** (tabla sombra), que va directo de la dirección virtual del guest a la real, pero el hipervisor tiene que actualizarla cada vez que el guest cambia sus tablas. Hoy las CPU recorren las dos tablas por hardware: es la **traducción de segundo nivel** (*Second Level Address Translation*, SLAT), que Intel llama EPT; AMD, RVI; y ARM, tablas de etapa 2. El costo aparece cuando hay que recorrer las tablas: con tablas de varios niveles, si la física del guest tiene el mismo tamaño que la virtual y las páginas de las dos tablas también, se duplica la cantidad de niveles a recorrer. Por eso importa más guardar en caché los valores de los niveles intermedios de las dos tablas.

## Lo que el guest no puede nombrar

El Linux de Norte manda en la tabla de J: puede poner cualquier página en cualquiera de sus frames del guest, del 0 al 9. Pero no escribe la tabla del hipervisor. Es lo mismo que pasa con un programa, que no escribe la tabla que le arma su sistema operativo, un nivel más abajo.

> **Fuente:** las tres clases de direcciones y las dos tablas, una del sistema guest por programa y otra del hipervisor por máquina virtual, salen del apéndice B, «Virtual Machine Monitors», de [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/vmm-intro.pdf), de Remzi y Andrea Arpaci-Dusseau, que solo se enlaza (sin licencia abierta). La memoria del guest como memoria del host, la shadow page table, la traducción de segundo nivel, sus nombres en Intel, AMD y ARM y la duplicación de niveles con la caché de los niveles intermedios se adaptaron de [Second Level Address Translation](https://en.wikipedia.org/w/index.php?title=Second_Level_Address_Translation&oldid=1389216975), en inglés, de colaboradores de Wikipedia, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: recorte y traducción; el modelo decimal de Norte, sus tablas, el diagrama y el caso a completar son propios.
