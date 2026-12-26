# Dos números a la vista y dos guardados

## La radio que todos escuchan

Caso ficticio. Un barco de avistaje de ballenas le avisa a su base en la costa dónde vio animales. Si la posición se conoce, se llenan de lanchas. El barco y la base quieren cifrar los avisos, pero nunca acordaron una clave, y la única radio que tienen la escucha cualquiera.

Parece imposible: todo lo que oye la base lo oye también el resto. La salida es que cada parte **guarde un número que nunca dice** y mande solo el resultado de una cuenta.

## La cuenta, con números chicos

El intercambio de **Diffie-Hellman** usa restos. «31 módulo 11» es lo que sobra al dividir 31 por 11: 9. Se escribe `31 mod 11 = 9`.

Las dos partes eligen a la vista un número primo, p = 29, y una base para las potencias, g = 2.

| Paso | La base | El barco |
| --- | --- | --- |
| Guarda un número | 5 | 8 |
| Calcula y **manda** | 2⁵ mod 29 = 32 mod 29 = **3** | 2⁸ mod 29 = 256 mod 29 = **24** |
| Recibe | 24 | 3 |
| Eleva lo que recibió a su número | 24⁵ mod 29 = **7** | 3⁸ mod 29 = **7** |

Los dos llegan a 7 y ninguno lo dijo. No es casualidad. La base calculó (2⁸)⁵ y el barco, (2⁵)⁸. Las dos cuentas son 2⁴⁰, y tomar el resto en cada paso no cambia el resultado.

Lo que cada parte manda se llama **clave pública**. Lo que guarda es su **clave privada**. El 7 es el **secreto compartido**. En esta clase, «el secreto» es siempre ese 7, y «el número guardado» es el 5 o el 8.

## Qué tiene quien escucha

Escuchó 29, 2, 3 y 24. Le falta uno de los dos números guardados. Para encontrar el de la base tiene que contestar: ¿a qué potencia hay que elevar 2 para que el resto sea 3?

Con el 29 alcanza con probar: 2, 4, 8, 16, 3. A la quinta aparece. Con el 5 y el 24 calcula el secreto igual que la base.

Entonces, los números chicos **no protegen nada**. Lo que protege es el tamaño: elevar y tomar el resto sigue siendo rápido con números de cientos de cifras, y para volver atrás no se conoce ningún método práctico si están bien elegidos. Ese camino de vuelta se llama **logaritmo discreto**.

## Cuidado con la prueba

En una parte optativa de la práctica podés probar todos los valores y medir cuánto tarda. Cada cifra que se agrega a p multiplica por diez los valores por probar.

Eso muestra que un número chico no sirve. **No** muestra qué tamaño alcanza, porque hay métodos mucho mejores que probar de a uno. En 2019 se resolvió el caso de un primo de 240 cifras, un tamaño que nadie puede recorrer probando. Por eso se piden bastantes más: la página de Wikipedia en inglés habla de unas 600 cifras.

> **Fuente:** adaptado de [Intercambio de claves de Diffie-Hellman](https://es.wikipedia.org/wiki/Diffie-Hellman), «Versión básica» y «Ataques pasivos», y de [Diffie–Hellman key exchange](https://en.wikipedia.org/wiki/Diffie%E2%80%93Hellman_key_exchange), «Cryptographic explanation», de colaboradores de Wikipedia, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). El primo de 240 cifras, de [Discrete logarithm records](https://en.wikipedia.org/wiki/Discrete_logarithm_records), «Integers modulo p», con la misma licencia. Cambios: traducción, recorte y otros números. El caso es propio.
