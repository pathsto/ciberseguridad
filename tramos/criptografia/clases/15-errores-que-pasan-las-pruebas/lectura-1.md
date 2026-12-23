# Qué separa una prueba

## El programa del taller

Caso ficticio. Un taller que funde campanas anota cada trabajo en un cuaderno: para quién es y cuánto pesa. Algunos encargos son reservados. El taller le pidió a un asistente de IA un programa que guarde copias cifradas de ese cuaderno.

El programa llegó con una prueba y un mensaje: «Listo. Usa AES-256-GCM y las pruebas pasan». Es cierto. La prueba cifra un texto, lo abre y compara. Se llama **ida y vuelta** (*round trip*):

```python
copia = copias.cifrar(CLAVE, "colada 41; 78 kg", FECHA)
assert copias.abrir(CLAVE, copia, FECHA) == "colada 41; 78 kg"
```

`assert` quiere decir «esto tiene que ser cierto». Si no lo es, corta con un error, y la prueba **falla**. Una **colada** es cada vez que se vuelca el metal.

## Para qué sirve una prueba

Una prueba sirve si separa un programa bueno de uno malo. Imaginá cuatro programas y pasales la misma:

| El programa | ¿Pasa la ida y vuelta? | ¿Protege? |
| --- | --- | --- |
| Usa bien el cifrado autenticado | Sí | Sí |
| No cifra: escribe el texto de otra forma, que cualquiera revierte | Sí | No |
| Cifra, y no avisa si la copia fue alterada | Sí | No |
| Cifra con una clave que todos conocen | Sí | No |

Los cuatro pasan. Entonces, cuando ves «pasa», no sabés cuál de los cuatro tenés.

La ida y vuelta no es inútil: un programa que pierde renglones no la pasa. Muestra que **quien tiene la clave recupera el texto**. De quien no la tiene, no dice nada.

## Darle algo que tiene que rechazar

Lo que falta es un **caso de rechazo** (*negative test*): le das al programa algo malo y mirás que no lo acepte. Una cerradura se prueba con su llave y también con otra.

Hay dos palabras que se confunden:

- **Rechazar** lo hace el programa. Frente a algo malo, es lo que está bien.
- **Fallar** le pasa a la prueba, cuando el programa no hizo lo que tenía que hacer.

En un caso de rechazo, si el programa rechaza, la prueba **pasa**.

## Un caso resuelto

¿Qué hace el programa del taller con una copia alterada?

1. **¿Qué promete?** AES-GCM comprueba la copia con la clave. Si algo cambió, la biblioteca `cryptography` corta con un error, `InvalidTag`, y no entrega ningún texto.
2. **¿Qué le doy?** Una copia sana, con un solo bit cambiado. Para eso no hace falta la clave.
3. **Predicción:** un error, y el cuaderno como estaba.
4. **¿Qué pasó?** Es una salida real del laboratorio:

```text
primer byte cifrado, antes:   1b
primer byte cifrado, después: 1a
Cuaderno restaurado. Renglones: 0
```

No hubo ningún error. El programa dijo «restaurado» y dejó el cuaderno **vacío**.

**Comprobación:** AES-GCM no falló. Detectó el cambio y avisó. El que falló fue el programa, que recibió el aviso y lo tiró:

```python
    except Exception:
        # Así una copia dañada no corta el programa.
        return ""
```

`except` dice qué hacer cuando aparece un error. Acá, devolver un texto vacío y seguir. El comentario suena razonable, y por eso cuesta verlo.

## La idea

Casi nunca se rompe el algoritmo. Se usa mal, y el mal uso no molesta a quien lo usa bien: los datos van y vuelven. Molesta cuando llega alguien más. Por eso hay que probar como si fueras esa otra persona, con tus propios datos.

> **Fuente:** que AES-GCM avisa con `InvalidTag` y no devuelve el texto, de [Authenticated encryption](https://cryptography.io/en/stable/hazmat/primitives/aead/), de la biblioteca cryptography; solo se enlaza. Que los problemas de criptografía incluyen usarla mal o no usarla, y no solo algoritmos débiles, de [A04:2025](https://top10.owasp.org/2025/A04_2025-Cryptographic_Failures/), de OWASP Top 10, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/deed.es), con paráfrasis en español. El caso, la tabla y el programa son propios. La salida es del laboratorio de esta clase, corrido en macOS con Python 3.12.8 y cryptography 51.0.1.
