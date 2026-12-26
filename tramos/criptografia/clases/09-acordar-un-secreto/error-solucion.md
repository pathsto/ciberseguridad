# Solución: la guía de la radio

Las equivocadas son la **2**, la **6** y la **9**.

## Las tres equivocadas

**2. En ML-KEM publica una sola parte.** Eso es Diffie-Hellman. En ML-KEM la base publica su clave, y el barco la usa para crear el secreto y mandarlo encapsulado. **Evidencia:** en `encapsular.py` hay un solo `generate`, el de la base, y lo que manda el barco sale de `encapsulate`. **Prueba mínima:** correr `encapsular.py` y mirar qué viaja: una clave de 1184 bytes y un encapsulado de 1088. **Qué hacía falta:** no suponer que lo que cumple la misma función trabaja igual. Importa en la práctica: quien espere una clave pública del barco va a buscar una huella que no existe.

**6. La misma radio no comprueba nada.** Quien puede cambiar la clave puede cambiar también la huella que viene detrás. La comparación da bien, y completa, porque las dos cosas son de quien está en el medio. **Evidencia:** la guía de la EFF advierte que, si se pide la huella por el mismo canal, el atacante manda la suya. **Prueba mínima:** en papel, con la salida de `camino.py` con sustitución, reemplazar la huella dictada `b6a0 cb4f 76c7 5fea` por `93e4 98b9 1aae 6193`, que es lo que haría la repetidora. Coincide con la clave que le llegó al barco, y esa clave no es la de la base. **Qué hacía falta:** preguntarse quién maneja cada canal, no solo si los dos textos son iguales.

**9. Que abran no dice con quién.** Con un intermediario hay dos secretos, y los mensajes abren en los dos tramos. **Evidencia y prueba mínima:** `camino.py` con sustitución. La repetidora tiene el secreto de la base y el del barco, así que puede abrir cada mensaje y volver a cifrarlo para que el otro lo abra. **Qué hacía falta:** separar «del otro lado tienen mi mismo secreto» de «del otro lado está quien yo creo». Que un mensaje abra prueba lo primero.

## Las correctas que se les parecen

- **1** es correcta y se parece a la 2: describe Diffie-Hellman, y la 2 le atribuye lo mismo a ML-KEM.
- **3** es correcta: un encapsulado alterado da otro secreto sin avisar, y se nota en el primer mensaje. Es lo que muestra `encapsular.py 0`. Dice «puede ser» porque el dañado también pudo ser el mensaje.
- **4** es correcta, aunque suene alarmante. Con p, g y las dos claves públicas el secreto queda determinado: en la parte 1 lo encontraste con eso solo. Si hiciste la optativa, `adivinar.py` también. Con números grandes, lo que falta es un método que termine a tiempo.
- **5** es correcta y se parece a la 6. En las dos la huella está a la vista. La diferencia es que oírla no permite cambiarla, y manejar el canal sí.
- **7** es correcta: la huella comprobó aquella clave, no a la base para siempre.
- **8** es correcta: es el motivo para dejar Diffie-Hellman aunque los números sean grandes. Dice «podría», porque depende de que exista una computadora cuántica bastante potente.

Los atajos no sirven acá: las equivocadas no son las más largas, y no hay una por cada par.
