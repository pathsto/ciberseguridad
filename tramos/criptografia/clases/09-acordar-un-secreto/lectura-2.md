# La misma función con otro mecanismo

## Por qué no quedarse con Diffie-Hellman

Una computadora cuántica bastante potente podría encontrar los números guardados de Diffie-Hellman aunque sean enormes. Hoy no se conoce ninguna así. El problema es que alguien puede **grabar hoy** lo que pasa por la radio y abrirlo cuando exista.

**ML-KEM** es una norma del NIST, el instituto de normas técnicas de Estados Unidos, pensada para resistir también ese ataque. En la práctica se usa ML-KEM-768, el tamaño que el NIST recomienda por defecto. Muchos sistemas lo combinan con un método anterior, para no depender de uno solo.

## No es un Diffie-Hellman más grande

Los dos sirven para lo mismo: terminar con un secreto que quien solo mira no obtiene. El camino es otro. ML-KEM es un **mecanismo de encapsulado de claves** (*key encapsulation mechanism*, KEM):

1. La base genera un par de claves y **publica una**.
2. El barco usa esa clave pública. De esa operación salen dos cosas: un secreto nuevo, que se queda, y el **encapsulado**, que manda.
3. La base abre el encapsulado con su clave privada y obtiene el mismo secreto.

| | Diffie-Hellman | ML-KEM |
| --- | --- | --- |
| ¿Quién publica una clave? | Las dos partes | Una sola |
| ¿De dónde sale el secreto? | De una cuenta que hace cada una | Lo crea una parte y se lo manda encapsulado a la otra |
| ¿Qué se ve en el camino? | Dos claves públicas | Una clave pública y un encapsulado |

En Python, con la biblioteca `cryptography`:

```python
privada = MLKEM768PrivateKey.generate()                      # la base
secreto_barco, encapsulado = privada.public_key().encapsulate()  # el barco
secreto_base = privada.decapsulate(encapsulado)               # la base
```

La documentación llama *ciphertext* al encapsulado. Mide siempre 1088 bytes, y la clave pública, 1184. Un byte es un número de 0 a 255.

## Si lo que viaja cambia

El barco manda el encapsulado y en el camino cambia un byte. Uno esperaría un error, y no lo hay. La norma pide lo contrario: la base obtiene **otro secreto**, que no se parece al del barco, y ningún aviso. Se llama **rechazo implícito** (*implicit rejection*).

¿Cuándo se nota, entonces? Al usar el secreto. Los mensajes se cifran con **cifrado autenticado**, una forma de cifrar que rechaza lo que no abre bien. Con dos secretos distintos, el primer mensaje se rechaza. En `cryptography`, ese rechazo se llama `InvalidTag`.

## Del secreto a la clave

Conviene no usar el secreto directamente para todo. **HKDF** es una función que, de un secreto fuerte, saca claves separadas, una para cada uso. Se le pasa un texto que dice para qué es la clave, como «avistaje: mensajes». Con otro texto sale otra clave. El programa de la práctica lo hace así.

## Para completar

Copiá la tabla. La primera fila está resuelta. Completá las otras antes del chequeo:

| Qué pasó en el camino | ¿`decapsulate` da error? | ¿Las dos partes tienen el mismo secreto? | ¿Cuándo se nota? |
| --- | --- | --- | --- |
| Nada | No | Sí: es el que creó el barco | No hay nada que notar |
| Cambió un byte del encapsulado | No, porque la norma pide… | | |
| Se perdió el último byte: llegaron 1087 | | No hay secreto en la base | |

Para la última, pensá si la base puede darse cuenta sin usar ninguna clave.

> **Fuente:** el riesgo cuántico, que se graba hoy para abrir después, el tamaño recomendado y que se suele combinar con otro método, adaptado de [Post-Quantum Cryptography Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Post_Quantum_Cryptography_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción y resumen. Los pasos, las medidas (tabla 3) y el rechazo implícito (§6.3), del [FIPS 203](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.203.pdf) del NIST, de dominio público en Estados Unidos. El uso en Python, de [ML-KEM key encapsulation](https://cryptography.io/en/stable/hazmat/primitives/asymmetric/mlkem/), y para qué sirve el texto de HKDF, del §3.2 del [RFC 5869](https://www.rfc-editor.org/rfc/rfc5869.html): los dos solo se enlazan.
