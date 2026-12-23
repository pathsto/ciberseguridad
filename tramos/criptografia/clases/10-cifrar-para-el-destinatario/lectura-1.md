# Cifrar sin poder abrir

## La notebook que viaja

Caso ficticio. Un taller restaura órganos de tubos, los instrumentos grandes que hay en algunas iglesias. Odilia viaja con una notebook y anota medidas, presupuestos y visitas. En las visitas escribe cosas delicadas: «la llave queda bajo la maceta».

Cada noche, un programa hace una copia de esos archivos y la deja en una carpeta compartida. Ahí entra más gente, así que la copia va cifrada. La notebook pasa la semana en autos y pensiones: puede perderse o terminar en manos de otra persona.

Con el cifrado autenticado común hay **una sola clave**: la que cifra también abre. Si la notebook tiene que cifrar, lleva esa clave. Quien se la quede abre todas las copias, también las del año pasado.

## Una clave para cifrar y otra para abrir

El taller crea dos claves juntas:

- La **clave pública** cifra. Va en la notebook y la puede ver cualquiera.
- La **clave privada** abre. Se queda en el taller.

De la pública no se puede sacar la privada con ningún método práctico conocido. Entonces la notebook puede hacer una copia y no puede abrirla después, ni siquiera la que hizo hace un minuto.

| | Una sola clave | Par de claves |
| --- | --- | --- |
| Qué lleva la notebook | La clave que cifra y abre | Solo la pública |
| Quién abre las copias | La notebook y el taller | El taller |
| Qué abre quien se queda con la notebook | Todas las copias | Ninguna |

## Qué hay adentro de una copia

En esta clase se usa **HPKE** (*Hybrid Public Key Encryption*), una especificación pública que junta tres piezas conocidas:

1. Con la clave pública se crea un secreto de un solo uso, que queda **encapsulado**: solo la clave privada lo recupera.
2. De ese secreto se calcula una clave: se dice que se **deriva**.
3. Con esa clave se cifra el archivo con **AES-GCM**, que es cifrado autenticado: si algo cambia, no abre.

La copia lleva las dos cosas pegadas: el secreto encapsulado y el archivo cifrado. Como el secreto es nuevo cada vez, dos copias del mismo archivo salen distintas. Esta es una salida real del laboratorio:

```text
El texto mide 49 bytes. La copia mide 1185
Cifré dos veces el mismo texto. Las dos copias son iguales: False
```

Los 1136 bytes de más son siempre los mismos: 1120 del secreto encapsulado y 16 del control de AES-GCM. Por eso, quien ve la copia no lee el archivo, pero sabe cuánto mide.

## Un caso resuelto

El jueves se roban la notebook. ¿Qué consigue quien la tiene?

| Qué hay | ¿Lo puede leer o usar? | Por qué |
| --- | --- | --- |
| Los archivos de esta semana, sin cifrar en la notebook | **Los lee** | El programa cifra las copias, no los originales |
| Las copias de la carpeta compartida | No las abre | Falta la clave privada, que nunca estuvo en la notebook |
| Los archivos del mes pasado, que ya se borraron de la notebook y quedaron solo como copias | No los lee, si se borraron de verdad | Lo que tiene son copias cifradas |
| La clave pública | La usa | Sirve para cifrar archivos para el taller |

La primera fila es la que más se olvida. Cifrar para el taller protege las copias. Los originales necesitan otra protección, como cifrar el disco de la notebook. Y si alguien ya controla la notebook mientras Odilia trabaja, lee los archivos antes de que se cifren.

La última fila parece inofensiva. La próxima lectura muestra por qué no lo es del todo.

Antes del chequeo, tapá las tablas y decí de memoria qué protege este diseño y qué no.

> **Fuente:** las tres piezas, que cada cifrado usa un secreto nuevo y que el largo del archivo no se oculta, del resumen y los §§9.7.4 y 9.7.6 del [RFC 9180](https://www.rfc-editor.org/rfc/rfc9180.html). El uso con una clave pública y que dos copias del mismo texto salen distintas, de [HPKE](https://cryptography.io/en/stable/hazmat/primitives/hpke/), de la biblioteca cryptography. Los dos solo se enlazan. El caso es propio. La salida es de `primera_copia.py`, del laboratorio de esta clase, recortada.
