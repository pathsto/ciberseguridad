# Una resolución de referencia

Las salidas son del laboratorio, corrido en macOS con Python 3.12.8 y cryptography 51.0.1. Si la tuya dice otra cosa, vale la tuya: anotala y buscá la causa.

## 1. Leer la norma (optativa)

1. La clave K, el nonce N, el texto P y los datos asociados A. La secreta es K, y el texto es lo que se quiere mantener secreto. A se autentica y no se cifra: *“authenticated, but not encrypted”*. El nonce tampoco se cifra: puede ir a la vista. Si lo marcaste, está bien.
2. El texto P o FAIL: *“either a plaintext value P or a special symbol FAIL”*. No hay una tercera.
3. No. El §2.1 dice que el nonce ya se autentica adentro del algoritmo. Se puede incluir si le sirve a la aplicación.
4. Direcciones, puertos, números de secuencia y versiones del protocolo: lo que hace falta leer para llevar o procesar el mensaje.

## 2. Cambiar un monto sin la clave

`cambiar` recibe los bytes, el lugar y la máscara. La clave no está. Los dígitos ocupan los lugares 6, 7, 8 y 9. Con `6 8` cambia un solo byte y no hay ningún error.

| Lugar | Máscara | Cuenta | Aparece |
| --- | --- | --- | --- |
| 7 | 8 | `0001` → `1001` | 0900 |
| 7 | 1 | `0001` → `0000` | 0000 |
| 7 | 4 | `0001` → `0101` | 0500 |
| 6 | 10 | `0000` → `1010` | `:100` |

La última no deja un número: `1010` es 10, y no hay un dígito para el 10. Ese byte es el signo `:`.

**Las otras máscaras (optativa):**

- De `0100` a `0200`: lugar 7. De `0001` a `0010` cambian los dos últimos bits, que valen 2 y 1: máscara **3**.
- De `0100` a `9100`: lugar 6. De `0000` a `1001`, máscara **9**.

**Qué necesitó.** El lugar del dígito y qué decía. No necesitó la clave, ni el nonce, ni leer el resto.

**Lo que esto no demuestra:** que AES esté roto o que se pueda leer el texto. Muestra que CTR solo no detecta cambios.

## 3. El mismo cambio con AES-GCM

Son 41 bytes: 25 del texto y 16 del tag. El byte 40 es el último del tag. Las dos veces se rechaza, y nunca aparece un monto. El mensaje no dice qué cambió.

No se puede decir que hubo un ataque. Una copia cortada, otra clave, otro nonce u otros datos asociados dan el mismo `InvalidTag`.

**Lo que esto no demuestra:** que sea imposible inventar un tag. Con 16 bytes y sin la clave es tan improbable que se lo da por descartado, siempre que no se repita el nonce.

## 4. Dos registros cambiados de lugar

`guardar` y `abrir` reciben `persona` y no la usan. Por eso los dos registros abren cambiados: cada uno es auténtico, nadie tocó un byte y la clave es la misma. AES-GCM comprobó que cada registro es el que se guardó. Nadie le dijo de quién era.

La corrección son dos líneas:

```python
cifrado = AESGCM(clave).encrypt(nonce, texto.encode(), persona.encode())
```

```python
texto = AESGCM(clave).decrypt(registro["nonce"], registro["cifrado"], persona.encode())
```

También vale `("persona=" + persona).encode()`, si es igual en las dos.

Con solo `guardar` cambiado, la libreta sin tocar da «RECHAZADO» en las dos filas: los registros se cifraron con el nombre y se abren sin él. Con las dos funciones cambiadas:

```text
Después de intercambiar los dos registros, sin usar la clave:
  Ilda: RECHAZADO (InvalidTag)
  Tomasa: RECHAZADO (InvalidTag)
```

El verificador termina en «Todo pasa».

**La propuesta de guardar el nombre en el registro.** Con `registro["persona"]`, `intercambiar` vuelve a mostrar los montos cruzados. El registro de Tomasa llega con su nombre, se abre con su nombre y la comprobación da bien. La pregunta era por Ilda, y nadie la hizo. El nombre puede guardarse al lado, pero para abrir hay que usar el de la persona que se busca, o comparar los dos.

**Otra solución que protege:** escribir el nombre dentro del texto y compararlo después de descifrar. Funciona si nadie se olvida de comparar. El verificador la acepta con un aviso, porque la consigna pedía datos asociados. En cambio, comparar un nombre guardado al lado que no entró en los datos asociados no protege: quien escribe en la carpeta también puede cambiar ese nombre.

**Lo que esto no demuestra:** que el monto sea correcto. Quien tiene la clave puede cifrar cualquier cosa para Ilda.

## 5. El registro de octubre

Abre y muestra 0900. Es de Ilda, con sus datos asociados y la clave correcta: para AES-GCM no hay nada raro. La palabra «octubre» está protegida, pero no frena nada si nadie la compara. Una persona atenta quizás la vea; un programa que solo toma el monto, no.

Hay que agregar el mes, por ejemplo `persona=Ilda;mes=2026-11`. Al abrir, el mes sale de lo que se está por pagar, no del registro.

Con eso todavía se puede:

- **borrar** un registro: AES-GCM no avisa que falta algo;
- **volver a una versión anterior del mismo mes**, si hubo una corrección. Para eso haría falta un número de versión que quien abre conozca por otro lado.

También vale «romper un registro»: se nota, pero ese pago no se puede leer.

## 6. El banco de semillas

**Dictamen:**

1. **Correcto.** La cámara es parte de los datos asociados (B), y el receptor usa la que viene en el mensaje (C). Con `camara=3` el tag no coincide.
2. **Equivocado.** Es el más tentador, porque se parece a la propuesta de la parte 4. La diferencia es que el receptor no buscaba una cámara en particular: llegan mensajes de las tres en cualquier orden y usa la etiqueta para saber dónde anotar. Un mensaje de la 2 con su etiqueta va al renglón de la 2 (C), y con otra etiqueta se rechaza.
3. **Equivocado.** La hora viaja a la vista (A) y no está en los datos asociados (B). Se puede cambiar y el mensaje abre igual, anotado a otra hora.
4. **Sin sustento.** Los tres equipos tienen la misma clave (E). Cualquiera puede cifrar con `camara=2`. Lo que se sabe es que lo hizo alguien con la clave. También está bien «equivocado», si citás E: como regla es falsa, porque otro equipo puede hacer un mensaje que abra igual. Lo que no se sabe es si pasó con un mensaje en particular.
5. **Equivocado.** Los mensajes arruinados se descartan sin aviso (D), y queda a la vista el último número bueno.

**Dos cambios para empezar:**

| Cambio | Por qué primero | Prueba que hoy falla |
| --- | --- | --- |
| Que el tablero avise cuando una cámara lleva más de veinte minutos sin una lectura válida, y que los rechazos queden anotados | Una cámara puede calentarse mientras el tablero muestra −18 | Arruinar un byte de cada mensaje de la 2: tiene que aparecer el aviso |
| Agregar la hora a los datos asociados, y rechazar las que no sean posteriores a la última de esa cámara | Sin eso, una lectura vieja pasa por nueva | Cambiar la hora de un mensaje: se tiene que rechazar. Repetir uno viejo sin tocarlo: también |

La segunda necesita las dos mitades. Con la hora en los datos asociados y sin mirar si es nueva, un mensaje viejo repetido entero sigue abriendo.

También es defendible empezar por una clave para cada equipo, si se explica qué problema se atiende primero. La prueba sería cifrar con la clave del equipo 3 y `camara=2`, y ver que se rechaza.

**Qué dice un número en ese tablero:** que en algún momento alguien con la clave cifró esa temperatura para esa cámara. No dice que sea de ahora, ni qué equipo la mandó, ni que el sensor mida bien.
