# Un número que no puede volver atrás

## Contar en lugar de sortear

La otra forma es llevar la cuenta: aviso 1, aviso 2, aviso 3. Mientras el **contador** avance, no se repite. No depende de la suerte, pero depende de la memoria. El puesto se apaga cuando se queda sin batería, así que el número tiene que estar guardado en un archivo.

Guardado en `contador.txt` está el próximo número para usar. Hoy dice 41.

## El orden importa

| Paso | Si guarda **después** | Si guarda **antes** |
| --- | --- | --- |
| 1 | Lee 41 | Lee 41 |
| 2 | Cifra y manda con 41 | Guarda 42 y espera la confirmación |
| 3 | Guarda 42 | Cifra y manda con 41 |

Suponé que la batería se corta entre los pasos 2 y 3.

- **Guarda después:** el aviso 41 ya salió y el archivo sigue diciendo 41. Al volver, el próximo aviso sale con 41. **Se repite.**
- **Guarda antes:** el archivo ya dice 42 y el 41 nunca se usó. Queda un hueco, y un hueco no hace daño. El nonce viaja con cada aviso, así que la oficina abre el 42 sin necesitar el 41.

## Lo que ese orden no arregla

**Una copia restaurada.** La tarjeta de memoria se rompe y alguien pone una copia de la semana pasada. En la copia el contador dice 30, y ya se habían usado los números hasta el 41. Los próximos avisos repiten del 30 en adelante. Guardar antes no ayuda: el archivo está entero y bien escrito, pero es viejo.

**Dos puestos con la misma clave.** Cada uno lleva bien su cuenta y los dos empiezan en 1. Repiten desde el primer día, sin ningún corte.

## Cómo se arregla cada cosa

| Problema | Un arreglo que alcanza |
| --- | --- |
| Reinicio | Guardar el próximo número antes de usar el actual, y esperar la confirmación |
| Dos equipos con la misma clave | Una parte del nonce distinta para cada equipo, o una clave para cada uno |
| Copia restaurada | Poner una **clave nueva** antes de volver a cifrar |

La regla es que no se repita **la pareja** de clave y nonce. Con una clave nueva, el contador puede volver a 1 sin peligro.

Si sabés cuál fue el último número usado y ninguno se repitió, también sirve adelantar el contador más allá de ese número. Con una copia vieja casi nunca se sabe: ante la duda, clave nueva.

En los 12 bytes de AES-GCM entran las dos partes. El NIST sugiere 4 bytes para el equipo y 8 para el contador:

```text
[ equipo: 4 bytes ][ contador: 8 bytes ]
```

El número de equipo también es algo que se puede copiar sin querer.

## Azar o contador

| | Al azar, 12 bytes | Contador |
| --- | --- | --- |
| Tiene que recordar algo | No | Sí, el último número |
| Un reinicio lo hace repetir | No | Solo si guarda después de usar |
| Restaurar los archivos lo hace repetir | No | Sí, si sigue con la misma clave y el número de la copia |
| Límite | 2^32 usos por clave, sumando equipos | Hasta que se acaben los números |

## Si ya se repitió

Saltear ese número y seguir no alcanza. Como viste, en AES-GCM se pierde la confianza en el tag para **esa clave**. Hay que dejar de usarla y poner una nueva. Los dos avisos repetidos se dan por leídos, y lo que haya llegado después con esa clave ya no se puede dar por auténtico solo porque abre.

Volver a mandar un aviso no es repetir un nonce, si son **los mismos bytes cifrados**. Quien escucha recibe dos veces lo mismo y no gana nada. El problema es cifrar otro texto con ese nonce.

## Para decidir sin ayuda

Caso ficticio. El grupo arma el puesto 4. Para ahorrar tiempo, alguien copia entera la tarjeta del puesto 2, que funciona perfecto: usa AES-GCM, guarda el contador antes de usarlo y lleva su número de equipo en el nonce.

Antes del chequeo, escribí qué tres cosas viajaron en esa copia y cuál cambiarías antes de encender el puesto 4. La lectura no lo resuelve.

## Para llevarte

- El nonce puede verse. Lo que no puede es repetirse con la misma clave.
- Con uno de los dos textos, un nonce repetido entrega el otro. En AES-GCM, además, permite falsificar.
- Al azar, la repetición depende de las parejas y llega mucho antes de lo que parece. Con 12 bytes y menos de 2^32 usos por clave, casi no existe.
- Un contador es tan bueno como su memoria. Después de restaurar una copia, clave nueva.

> **Fuente:** guardar el número siguiente y esperar la confirmación antes de cifrar, la parte distinta para cada equipo y cambiar la clave cuando coordinar es difícil, de los §§3.1 y 3.2 del [RFC 5116](https://www.rfc-editor.org/rfc/rfc5116.html), que solo se enlaza. Las dos partes de 4 y 8 bytes, del §8.2.1 de la [SP 800-38D](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-38d.pdf), de Morris Dworkin (NIST), [dominio público en EE. UU.](https://www.nist.gov/open/license#techpubs), con paráfrasis en español. El caso, la comparación y el ejemplo de la copia restaurada son propios.
