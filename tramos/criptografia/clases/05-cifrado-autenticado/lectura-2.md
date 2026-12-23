# Cifrar y comprobar a la vez

## Un código que solo sale con la clave

Hace falta algo que diga si el texto cifrado es el que se guardó. Ese algo es un **MAC** (*message authentication code*): un código corto que se calcula con una clave y un mensaje. Quien tiene la clave lo vuelve a calcular y compara. Si cambió el mensaje, no coincide. Quien no tiene la clave no puede fabricar el código que corresponde a otro mensaje.

Un hash común no alcanza. No lleva clave, así que quien cambia el archivo puede recalcularlo y reemplazar los dos.

## Las dos cosas en una operación

El **cifrado autenticado** (*authenticated encryption*) cifra y calcula ese código en una sola operación. En esta clase se usa **AES-GCM**. Por dentro cifra con una variante de CTR y agrega 16 bytes, el **tag**, que cumplen la función del MAC.

| | Entra | Sale |
| --- | --- | --- |
| **Cifrar** | clave, nonce, texto, datos asociados | texto cifrado con su tag |
| **Descifrar** | clave, nonce, texto cifrado con su tag, datos asociados | el texto, **o** un rechazo |

La próxima lectura explica los datos asociados. Por ahora van vacíos.

Mirá la última casilla. No hay una tercera salida, como «el texto, pero dudoso». Si algo no coincide, no se entrega nada.

El nonce no es secreto y se guarda junto al texto cifrado. Tiene que ser distinto cada vez que se cifra con la misma clave. Repetirlo puede arruinar la protección, incluso la del tag. En el laboratorio se generan 12 bytes al azar para cada cifrado.

## Cómo se ve en Python

La biblioteca `cryptography` avisa el rechazo con una **excepción**: una señal que corta el programa en ese punto, salvo que el código diga qué hacer con ella. Esta se llama `InvalidTag`.

```python
try:
    texto = AESGCM(clave).decrypt(nonce, cifrado, None)
except InvalidTag:
    print("RECHAZADO")
```

`try` quiere decir «intentá esto». Si aparece `InvalidTag`, se saltea el resto y se corre lo que está en `except`. La variable `texto` no recibe nada. El `None` del final dice que no hay datos asociados.

## Un caso resuelto

La oficina cifra `monto=0100 pesos; octubre` con AES-GCM. Alguien da vuelta el mismo bit que antes, en el lugar 6.

1. **¿Cambió el texto cifrado?** Sí, un byte.
2. **¿El tag corresponde a lo que hay ahora?** No: se calculó con el texto cifrado original.
3. **¿Puede ponerle el tag correcto?** Necesita la clave.
4. **Predicción:** rechazo, y ningún monto en pantalla.

```text
RECHAZADO: InvalidTag. No hay ningún texto para mostrar.
```

## Para completar

La primera fila está resuelta. Completá las otras con «abre» o «se rechaza», y la razón:

| Qué pasó antes de abrir | Resultado y por qué |
| --- | --- |
| Cambió un byte del texto cifrado | Se rechaza: el tag era de otro texto cifrado |
| Cambió un byte del tag, y el texto cifrado quedó intacto | … |
| Se usa el nonce de otro registro | … |
| Se copió el registro entero, sin tocarlo, a otra carpeta | … |

## Qué dice un resultado y qué no

- **Un rechazo** dice que algo no coincide: la clave, el nonce, el texto cifrado, el tag o los datos asociados. No dice cuál, ni si fue un ataque o un error.
- **Que abra** dice que alguien con la clave cifró exactamente eso. No dice quién, si la clave la tienen varios. Tampoco dice que sea lo último que guardó.

Por eso un rechazo no se tapa. Si el programa sigue con un valor viejo o inventado, le devuelve a quien hizo el cambio parte de lo que el tag le había quitado.

> **Fuente:** las cuatro entradas y la única salida, de los §§2.1 y 2.2 del [RFC 5116](https://www.rfc-editor.org/rfc/rfc5116.html). Que GCM usa una variante del modo contador, del §5.3 de la [SP 800-38D](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-38d.pdf), de Morris Dworkin (NIST), [dominio público en EE. UU.](https://www.nist.gov/open/license#techpubs); qué se pierde al repetir el nonce, de su apéndice A, y qué asegura cada resultado, del B. Los 16 bytes del tag, y que `InvalidTag` aparece también si la clave, el nonce o los datos asociados son otros, de [Authenticated encryption](https://cryptography.io/en/stable/hazmat/primitives/aead/), de la biblioteca cryptography. El RFC y la documentación solo se enlazan; de la SP se hizo una paráfrasis en español. El caso es propio, y la salida es de `gcm.py`, del laboratorio de esta clase.
