# Lo que tiene que leerse y no puede cambiar

## La cuadrilla en la etiqueta

Sigue el caso ficticio. La oficina manda mensajes cifrados a sus cuadrillas por una radio. Quien atiende la radio no tiene la clave, pero necesita saber a qué cuadrilla pasar cada mensaje. Entonces el mensaje lleva una etiqueta sin cifrar: `cuadrilla=3`.

Si la etiqueta va suelta al lado del texto cifrado, cualquiera la cambia y el mensaje abre igual, porque el tag no la tuvo en cuenta.

Los **datos asociados** (*associated data*) resuelven eso. Son datos que entran en el cálculo del tag y **no se cifran**. Al cifrar se pasa `cuadrilla=3`. Al descifrar hay que pasar los mismos bytes. Si no son iguales, se rechaza.

| | ¿Se puede leer sin la clave? | ¿Se nota si cambia? |
| --- | --- | --- |
| Texto | No | Sí |
| Datos asociados | **Sí**, si se los guarda o se los manda | Sí |
| Una etiqueta suelta, que no se pasó al cifrar | Sí | **No** |

## Tres cosas que se confunden

- **No son un lugar para secretos.** Van a la vista.
- **No vienen adentro del texto cifrado.** La biblioteca no los guarda ni los devuelve. Quien abre tiene que conseguirlos por su cuenta.
- **No alcanza con que estén.** Protegen solo lo que se pasó. Si se pasó la cuadrilla y no la fecha, la fecha sigue suelta.

## ¿De dónde salen al abrir?

Quien abre puede sacar esos datos de dos lugares, y no significan lo mismo:

- **De lo que ya sabe.** La cuadrilla 3 abre siempre con `cuadrilla=3`. Un mensaje para la 5 se rechaza.
- **De lo que vino con el mensaje.** El programa lee la etiqueta y la usa. Si abre, la etiqueta es auténtica: es la que puso quien cifró. Falta preguntarse si es **la que se esperaba**.

En el segundo caso, si el programa buscaba algo en particular, tiene que comparar. Si no esperaba nada, y solo quiere saber a dónde va el mensaje, la etiqueta comprobada le alcanza.

## Cómo se escriben

En `cryptography`, los datos asociados son el tercer dato de `encrypt` y de `decrypt`. Van en bytes, y `.encode()` convierte un texto en bytes:

```python
cifrado = AESGCM(clave).encrypt(nonce, texto.encode(), "cuadrilla=3".encode())
texto = AESGCM(clave).decrypt(nonce, cifrado, "cuadrilla=3".encode())
```

Tienen que ser iguales byte por byte: `cuadrilla=3` y `cuadrilla = 3` no lo son. Si van varios datos, escribilos con su nombre y un separador, como `cuadrilla=3;dia=12`. Pegados, `1` y `12` darían lo mismo que `11` y `2`.

## Para decidir sin ayuda

Caso ficticio. Un depósito de muebles guarda en un archivo un registro cifrado por cada cofre, con lo que hay adentro. Al lado de cada registro se ve una etiqueta con el número de cofre, y ese número entró como dato asociado. Hay un cliente en el mostrador que pide ver el cofre 8.

Antes del chequeo, escribí qué dos números tiene a mano el programa, cuál usarías para abrir y qué pasaría si alguien hubiera cambiado de lugar dos registros con sus etiquetas. La lectura no lo resuelve.

## Para llevarte

- Que un texto no se pueda leer no quiere decir que no se pueda cambiar.
- El cifrado autenticado entrega el texto o un rechazo. Un rechazo no se tapa.
- Los datos asociados se leen y no se pueden cambiar sin que se note. Protegen solo lo que se pasó.
- Que abra dice que lo hizo alguien con la clave. A quién corresponde lo tiene que comprobar quien abre.

> **Fuente:** para qué sirven los datos asociados, y que se autentican sin cifrarse, del §2.1 del [RFC 5116](https://www.rfc-editor.org/rfc/rfc5116.html); que al descifrar hay que darlos otra vez, de su §2.2. Cómo se pasan en Python, de [Authenticated encryption](https://cryptography.io/en/stable/hazmat/primitives/aead/), de la biblioteca cryptography. Los dos solo se enlazan. Los casos y la forma de escribir varios datos son propios.
