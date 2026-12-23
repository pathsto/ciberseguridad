# Elegirlo al azar

## Sin ponerse de acuerdo

Una forma de no repetir es pedirle a la computadora un nonce al azar para cada aviso. Es cómodo: el puesto no recuerda nada y no se pone de acuerdo con los otros. Pero el azar puede repetir. La pregunta es cuándo.

## Lo que se compara son parejas

Suponé un nonce de 16 **bits**. Cada bit puede ser 0 o 1, así que hay 2^16 = 65.536 nonces posibles. Parece que habría que mandar decenas de miles de avisos para ver una repetición.

No es así, porque cada aviso nuevo se compara con **todos** los anteriores. El aviso 100 tiene 99 oportunidades de coincidir. Lo que hay que contar son **parejas**:

```text
parejas = avisos x (avisos - 1) / 2
```

Con 100 avisos hay 100 x 99 / 2 = 4.950 parejas. Cada pareja coincide una vez de cada 65.536.

## Dos cuentas que alcanzan

**Cuándo aparece la primera.** Si se repite el experimento muchas veces, la primera coincidencia aparece, en promedio, cerca de

```text
1,25 x raíz cuadrada de los nonces posibles
```

Para 16 bits, la raíz de 65.536 es 256, y 1,25 x 256 = 320. Es un promedio: una corrida puede repetir en el aviso 60 y otra en el 800.

**Qué probabilidad hay con cierta cantidad.** Dividí las parejas por los nonces posibles. Con 100 avisos, 4.950 / 65.536 da 0,076: algo más de 7 de cada 100. Sirve mientras dé mucho menos que 1. Si da cerca de 1 o más, la repetición es algo que hay que esperar.

Una raíz cuadrada se calcula fácil con potencias: la mitad del exponente. La raíz de 2^16 es 2^8.

## Para completar

La primera fila está resuelta. Completá la segunda antes de seguir:

| Bits | Nonces posibles | Raíz | Primera repetición, en promedio | Con 10.000 avisos |
| --- | --- | --- | --- | --- |
| 24 | 16.777.216 | 4.096 | cerca de 5.100 | 49.995.000 / 16.777.216, casi 3: hay que esperarla |
| 32 | 4.294.967.296 | … | … | … |

Los bits que se agregan rinden mucho: con 8 bits más, la raíz se multiplica por 16.

## Cuánto alcanza en la práctica

AES-GCM se usa casi siempre con nonces de 96 bits, que son 12 bytes. La norma del NIST para GCM pide que, si se eligen al azar, no se cifre más de **2^32 veces con la misma clave**: unas 4.300 millones.

Está muy lejos del promedio, que sería cerca de 1,25 x 2^48. Es a propósito. La norma no busca el momento en que la repetición es esperable, sino que casi no exista. Con 2^32 mensajes hay unas 2^63 parejas. Divididas por 2^96 dan 2^-33: una en más de ocho mil millones.

Dos detalles de esa regla:

- **El límite es de la clave, no del equipo.** Si tres puestos comparten una clave, se suma lo que cifran los tres.
- **El azar tiene que ser el del sistema.** En Python, `os.urandom(12)` pide 12 bytes al sistema operativo. Un número sacado de la hora no es un nonce al azar.

Llamar IV (*initialization vector*) al nonce, como hace esa norma, no cambia nada: acá es lo mismo.

> **Fuente:** la fórmula de las parejas y el valor 1,25, adaptados de [Ataque de cumpleaños](https://es.wikipedia.org/wiki/Ataque_de_cumplea%C3%B1os), de colaboradores de Wikipedia, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). El 1,25 es de la edición en inglés del mismo artículo; la edición en español usa 1,2. Cambios: recorte, versión simplificada y aplicación a nonces. El límite de 2^32 y que se cuenta entre todos los equipos, del §8.3 de la [SP 800-38D](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-38d.pdf), de Morris Dworkin (NIST), [dominio público en EE. UU.](https://www.nist.gov/open/license#techpubs); la paráfrasis es propia. Las cuentas con 2^63 parejas y las de la tabla son propias.
