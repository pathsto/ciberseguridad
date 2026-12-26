# Una resolución de referencia

Las salidas son del laboratorio, corrido el 23 de diciembre de 2026 en macOS con Python 3.12.8 y cryptography 51.0.1. Las de `contar.py` son al azar: las tuyas van a ser otras.

## 1. Leer las normas (optativa)

1. Distintos para una misma clave: «*for any fixed value of the key*». Con otra clave se puede volver a usar un nonce.
2. Un formato con un campo distinto para cada equipo: «*a field that is distinct for each one of the devices*».
3. Se guarda el nonce siguiente, y se espera la confirmación de que quedó guardado antes de cifrar. Para no esperar cada vez, el RFC propone guardar un número varios lugares más adelante.
4. La confidencialidad de los dos mensajes que comparten nonce, y toda la autenticidad y la integridad que da esa clave. El segundo daño es más amplio.
5. No: «*it is acceptable to input the same nonce value multiple times to the decryption operation*». Lo que no se puede repetir es cifrar.
6. 2^32 usos de la función de cifrar con una clave. Se cuentan entre todos los equipos: «*all instances of the authenticated encryption function with the given key*».

## 2. Leer un aviso sin la clave

Los diez `00` del principio quieren decir que los dos avisos empiezan con las mismas diez letras. El conocido empieza con `puesto 3: `, así que el secreto también. Eso se sabe sin completar nada.

**A mano:** `0001 1110` con `0111 0000` da `0110 1110`, que es la **n**.

**La función:**

```python
return combinar(combinar(cifrado_1, cifrado_2), conocido)
```

El orden no importa. También vale sacar primero la secuencia, con `combinar(cifrado_1, conocido)`, y combinarla con el segundo cifrado.

```text
aviso conocido:      puesto 3: prueba de la tarde, todo en orden, sigo
aviso recuperado:    puesto 3: nido en la pared norte, hay 4 huevos
```

El verificador termina en «Todo pasa».

| Captura | Qué se lee | Por qué |
| --- | --- | --- |
| `corto.txt` | `puesto 8: vi a dos person` | El conocido tiene 25 letras. Después no hay con qué sacar la secuencia |
| `nuevo.txt` | Nada: signos sueltos | Las secuencias son distintas y no se cancelan. Tampoco hay `00` al principio |
| `gcm.txt` | `puesto 6: cambio el nido, ahora esta en el p` | AES-GCM cifra con una variante de CTR. El tag no esconde nada |

**Con tus avisos (optativa),** el secreto se lee entero si el conocido es igual de largo o más largo. Una letra con acento ocupa dos bytes. Con `avisos.py gcm`, si el conocido es más largo, al final pueden aparecer signos sueltos: son los tags, que no tienen un texto que recuperar.

La oficina no recibe ningún error. Podría enterarse si guarda los nonces recibidos y busca repetidos. Eso avisa tarde: los avisos ya salieron.

**Lo que esto no demuestra:** que se pueda leer un aviso con un nonce que no se repitió, ni que AES esté roto. Tampoco vimos la falsificación en AES-GCM: eso lo sabemos por las normas.

## 3. Contar hasta la primera repetición (optativa)

La cuenta es 1,25 x 256 = 320. Si tu primera predicción fue la mitad de 65.536, es lo más común: es pensar en que se repita **uno dado**, no en una pareja cualquiera.

```text
nonces posibles: 65536
corrida  1: se repitió en el mensaje 209
corrida  2: se repitió en el mensaje 232
corrida  3: se repitió en el mensaje 152
corrida  4: se repitió en el mensaje 395
corrida  5: se repitió en el mensaje 828
corrida  6: se repitió en el mensaje 303
corrida  7: se repitió en el mensaje 414
corrida  8: se repitió en el mensaje 258
corrida  9: se repitió en el mensaje 160
corrida 10: se repitió en el mensaje 169
en 10 corridas: la más corta, 152; la más larga, 828
promedio: 312
```

Con una sola corrida se podría concluir 152 o 828. En mil corridas, el promedio dio 319; la más corta repitió en el mensaje 3 y la más larga, en el 942.

Con 24 bits se espera 1,25 x 4.096 = 5.120. Diez corridas dieron 5.559 de promedio. Se multiplica por 16, la raíz de 256, porque las parejas crecen mucho más rápido que los mensajes. Con diez corridas, un promedio entre 3.500 y 7.000 es normal.

**El límite del NIST:** 4.294.967.296 / 500 son unos 8,6 millones de días, más de 23.000 años. No es el momento en que se espera una repetición, que sería cerca de 1,25 x 2^48 avisos. Es un tope puesto mucho antes para que casi no exista.

**Lo que esto no demuestra:** que el generador del sistema sea bueno. Que el promedio coincida es compatible con eso, y nada más.

## 4. Tres diseños en papel

| Diseño | Funcionando normal | Después de un reinicio | Después de restaurar la copia |
| --- | --- | --- | --- |
| A | No repite: 12 bytes y muy lejos de 2^32 | No repite: no hay nada que recordar | No repite: en los archivos no hay ningún contador |
| B | No repite: es un solo equipo y avanza | **Repite** si el corte cae entre mandar y guardar | **Repite:** el archivo volvió atrás |
| C | **Repite** desde el primer día: los dos mandan con 1, con 2, con 3 | **Repite** igual que antes; el reinicio no agrega nada, porque guarda antes | **Repite**, y además cada puesto repite sus propios números |

«No repite» en A quiere decir que es tan improbable que se lo da por descartado. Si en C, después de un reinicio, pusiste «no repite por el reinicio» y aclaraste que ya repetía, es la misma respuesta.

**Ejemplos.** En B, el aviso 41 sale, la batería se corta y el archivo sigue en 41: el siguiente también sale con 41. Con la copia que dice 30 salen otra vez del 30 al 41. En C, el primer aviso de cada puesto lleva el 1.

**B, guardando antes:** cambia solo la casilla del reinicio. La de la copia sigue en «repite».

**C, con el número de puesto:** la primera columna pasa a «no repite», y la del reinicio también. La de la copia sigue en «repite»: cada puesto vuelve sobre sus propios números.

**Después de restaurar:** en B y en C, poner una clave nueva en el puesto y en la oficina antes de mandar. En C la cambian los dos puestos, y hace falta también el número de puesto del punto 4: sin él, la clave nueva se repite desde el primer aviso. En A no hace falta por los nonces. En B, y en C si ya tenía el número de puesto, también sirve adelantar el contador a un número mayor que todos los usados, con dos condiciones: que haya cómo saberlo y que con esa clave todavía no se haya repetido ningún nonce. El último que recibió la oficina puede no ser el último que salió, así que conviene dejar un margen amplio. En C tal como está, adelantarlo no sirve: los dos puestos siguen repitiendo, y esa clave ya está dañada.

**Lo que esto no demuestra:** que A sea siempre mejor. Pide un buen generador al azar y vigilar el límite de todos los equipos. Una copia de la memoria de una máquina en marcha, que acá no entraba, podría repetir también números al azar.

## 5. El teleférico

**Dictamen:**

1. **Correcto.** Los primeros 4 bytes son distintos (A, D).
2. **Equivocado.** Es el que más se cree. La hora del mundo avanza; la del reloj de la estación vuelve al año 2000 cada vez que se enciende (C). La fila E lo muestra. Además, una alarma puede salir en el mismo segundo que el mensaje de cada diez (B): dos textos distintos con un nonce, sin ningún corte.
3. **Equivocado.** AES-GCM no lleva la cuenta de los nonces. Cada mensaje abre bien por separado, y por eso los dos abrieron.
4. **Correcto.** Lo que expone los mensajes es repetirlo, no verlo.
5. **Equivocado.** Corregir el nonce hace falta y no alcanza. Ya hubo una repetición con textos distintos, y eso daña la autenticidad de todo lo que use esa clave (§5.1.1 del RFC). Hay que cambiarla.

**Dos cambios para empezar:**

| Cambio | Por qué primero | Prueba que hoy falla |
| --- | --- | --- |
| Poner una clave nueva | Con la actual, alguien que grabó esos dos mensajes podría fabricar otros que abran | Mandar a la sala un mensaje cifrado con la clave vieja: hoy abre y se tiene que rechazar |
| Armar el nonce sin el reloj: 12 bytes al azar, o el número de estación y un contador que se guarda antes de usarlo | Si no, la clave nueva se arruina en el próximo encendido | Apagar y encender una estación dos veces, y apretar la alarma varias veces en el mismo segundo: hoy hay nonces iguales y no tiene que haber ninguno |

Van juntos. Si se cambia la clave y se deja el reloj, vuelve a pasar. Si se arregla el nonce y se deja la clave, el daño sigue. También vale empezar por el nonce si la clave se cambia enseguida y se explica por qué.

Si elegiste al azar, las cuatro estaciones suman para el límite de 2^32. Si elegiste contador, una copia restaurada pide otra clave.

**Qué se puede afirmar de la fila E:** que esos dos mensajes abren con la misma clave y el mismo nonce, y que sus contenidos son distintos. Quien los haya grabado y conozca uno puede leer el otro. No se puede afirmar que alguien los haya grabado, ni que haya habido un mensaje falso. Tampoco que sea la única repetición: es la que se encontró. Tampoco que los dos sean auténticos: si antes hubo otra repetición, alguien pudo fabricar uno, y que abra ya no lo descarta.
