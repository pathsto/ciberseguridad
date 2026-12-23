# La semilla decide

## Dos módulos que parecen iguales

Python trae muchas funciones ya escritas, guardadas en archivos que se llaman **módulos**. Para usar uno se lo pide por su nombre con `import`. Hay dos que dan valores al azar:

```python
import random
import secrets
```

**`random` hace una cuenta.** Parte de un número, la **semilla** (*seed*), y calcula a partir de él una lista larguísima de valores que parecen desordenados. No lo son: con la misma semilla sale la misma lista. Para una simulación o un juego es una ventaja, porque se puede repetir. Para un token es la falla: quien consigue la semilla consigue el token.

**`secrets` le pide el valor al sistema operativo.** Windows, macOS y Linux tienen una fuente pensada para esto: mezcla datos del equipo para que nadie de afuera pueda reconstruir el resultado. No hay una semilla que vos elijas ni que otro pueda probar. `secrets.token_hex(16)`, por ejemplo, le pide 16 bytes. Un byte son 8 bits: da 128 bits, escritos con 32 dígitos hexadecimales.

La documentación de Python lo dice sin vueltas: `random` es para modelar y simular; para contraseñas, tokens y secretos, `secrets`.

¿Y si a `random` no le das ninguna semilla? Entonces la toma del sistema operativo, y la búsqueda de esta clase no encontraría nada. Igual no sirve para un token: sigue siendo una cuenta que no fue pensada para resistir a alguien que mira varios resultados e intenta calcular el siguiente.

Lo mismo vale para una **clave**, el valor secreto que usan las herramientas del resto del tramo. Una clave hecha con la hora se busca igual que un token hecho con la hora. `secrets.token_bytes(32)` da una de 256 bits.

## Complicar la cuenta no agrega valores

Un arreglo que se propone seguido es pasar la hora por una función complicada, como SHA-256: un hash, que convierte un dato en 64 caracteres y siempre da lo mismo para el mismo dato.

El resultado se ve mejor. Pero quien ataca hace la misma cuenta con cada hora posible. Antes tenía 7.201 horas y ahora tiene 7.201 horas. **Lo que cuenta es cuántas entradas puede haber, no cuántos pasos hay en el medio.**

## Qué dice una búsqueda que no encuentra

Probás las 7.201 horas contra un token y no aparece. ¿Qué sabés?

| Conclusión | ¿Se sostiene? |
| --- | --- |
| Este token no salió de ese programa con un segundo de esa ventana | Sí, si tu búsqueda funciona y recorrió todo |
| Este token no se puede adivinar | No. Pudo salir de otra semilla que no probaste |

Una búsqueda descarta **los candidatos que probó**. Para confiar en un token hay que mirar cómo se fabrica: de dónde sale el azar y cuánto se pidió. Eso se lee en el código, no en el token.

Y antes de creerle a una búsqueda que no encuentra, hay que verla encontrar. Si tiene un error, tampoco va a encontrar nada.

## Para completar

Ventana de 7.201 segundos y alguien que conoce el programa. La primera fila está resuelta; completá las otras en una hoja:

| Cómo se fabrica el token | Valores para probar | Por qué |
| --- | --- | --- |
| `random` con la hora en segundos | 7.201 | Una semilla por segundo |
| SHA-256 de la hora en segundos | … | … |
| `random` con la hora en milisegundos | … | … |
| `random` con la hora en segundos, y al final las letras `BDN` | … | … |
| `secrets.token_hex(16)` | … | … |

> **Fuente:** para qué es cada módulo, de la documentación de Python: [secrets](https://docs.python.org/es/3/library/secrets.html) y [random](https://docs.python.org/es/3/library/random.html), con su advertencia y la función `seed`. Que una cuenta complicada no arregla una semilla que se puede probar, del §6.1.1 del [RFC 4086](https://www.rfc-editor.org/rfc/rfc4086.html); que de una parte de los valores se puede llegar a deducir el resto, del §6.1.3. Todos solo se enlazan. Las tablas son propias.
