# Una resolución de referencia

Las salidas son del laboratorio, corrido en macOS con Python 3.12.16 y cryptography 51.0.1. Si la tuya dice otra cosa, vale la tuya: anotala y buscá la causa.

## 1. Hacer la cuenta a mano

**La lectura (optativa).**

1. A la vista viajan p, g y las dos claves públicas. No se mandan nunca los dos números guardados ni el secreto.
2. Uno de los dos números guardados. Con cualquiera de ellos y la clave pública de la otra parte se calcula el secreto. Encontrarlo es el problema del logaritmo discreto.
3. Puede acordar un secreto con cada parte y pasar los mensajes de un lado al otro, leyéndolos. Al intercambio le falta comprobar quién es cada una.
4. No usaría 200. Ya se resolvió un caso de 240, que es más difícil que uno de 200 del mismo tipo. El dato de la página en español quedó viejo. Que nadie haya publicado uno de 600 no demuestra que sea imposible, pero la recomendación deja mucho margen.

**La cuenta.**

- La base manda 2⁷ mod 37 = 128 mod 37 = **17**. El barco manda 2¹⁰ mod 37 = 1024 mod 37 = **25**.
- Como la base, 25⁷ mod 37: 25² → 33; 25⁴ → 33² = 1089 → 16; 25⁶ → 16 · 33 = 528 → 10; 25⁷ → 10 · 25 = 250 → **28**.
- Como el barco, 17¹⁰ mod 37: 17² = 289 → 30; 17⁴ → 900 → 12; 17⁸ → 144 → 33; 17¹⁰ → 33 · 30 = 990 → **28**.

**Escuchando.** Los restos de las potencias de 2 son 2, 4, 8, 16, 32, 27, 17, 34, **31**. La base guardaba **9**. El secreto es 23⁹ mod 37: 23² = 529 → 11; 23⁴ → 121 → 10; 23⁸ → 100 → 26; 23⁹ → 26 · 23 = 598 → **6**.

Alcanzó con 9 valores. En el peor caso son 36, de 1 a 36. También vale buscar el número del barco, que aparece en el lugar 15: 31¹⁵ mod 37 da el mismo 6.

**Lo que esto no demuestra:** que haya un atajo para números grandes. Encontraste el número porque la lista era corta.

## 2. Que pruebe la computadora (optativa)

`numeros.py 37 2 9 15` muestra 31, 23 y el secreto 6 de los dos lados. El 15 sale de seguir la lista hasta el 23.

`buscar` recibe p, g y la clave pública de la base: todo lo que está a la vista. Los números guardados no están. Como mucho hay que probar p − 1 valores: cerca de diez mil, de un millón y de cien millones, o un poco menos según el primo.

El intento cambia porque el número guardado se elige al azar: puede aparecer al principio o al final. En promedio hay que recorrer la mitad.

**La velocidad.** En una corrida de 8 cifras, 26.482.805 intentos en 0,7384 segundos son unos 36 millones por segundo. Para 10³⁰ valores:

- 10³⁰ / 36.000.000 ≈ 2,8 · 10²² segundos;
- un año tiene unos 31,5 millones de segundos: son cerca de 9 · 10¹⁴ años, unos 900 billones.

Tu número puede ser diez veces más chico o más grande, y la conclusión es la misma.

**A quien propone 30 cifras:** la cuenta está bien y la conclusión no. Mide cuánto tarda **este** método, y hay otros mucho mejores: con uno de ellos se resolvió un primo de 240 cifras. El tamaño se elige por el mejor ataque conocido, no por el que se me ocurrió probar.

## 3. Un secreto con ML-KEM-768

La base genera las dos claves y publica una. El barco crea el secreto al encapsular. Hay una sola clave pública. `alterar` recibe el encapsulado y qué cambiar: ninguna clave.

Entre dos corridas cambia el secreto, y no cambian las medidas: 1184 y 1088 bytes. En cada una, las dos partes terminan con el mismo.

**Con un byte cambiado,** no hay error. El secreto del barco ya estaba creado, así que el cambio no lo toca. La base obtiene otro. El primer mensaje se rechaza con `InvalidTag`. Da igual que el byte sea el primero o el último.

**Con el último byte perdido,** `decapsulate` da `ValueError`. El tamaño es público y se puede controlar sin mirar el contenido.

**El programa que anota «secreto acordado»** tendría que esperar a que abra un mensaje cifrado con la clave que sale de ese secreto. Recién ahí sabe que del otro lado tienen el mismo. Todavía no sabe quién está del otro lado.

**Lo que esto no demuestra:** que ML-KEM sea seguro. Muestra cómo se comporta la biblioteca. La confianza en el algoritmo viene de que mucha gente lo analizó antes de que fuera norma y lo sigue analizando.

## 4. La repetidora en el medio

Las tres líneas:

```python
def acordar(mi_numero, recibida):
    return pow(recibida, mi_numero, P)

def camino(clave):
    return publica(NUMERO_REPETIDORA)

def misma_clave(dictada, recibida):
    return dictada == huella(recibida)
```

También vale `recibida ** mi_numero % P`, que da lo mismo y tarda más.

| | ¿Mismo secreto? | ¿La repetidora tiene el de la base? | ¿Y el del barco? | ¿Misma clave? |
| --- | --- | --- | --- | --- |
| Sin sustitución | True | False | False | True las dos veces |
| Con sustitución | False | True | True | False las dos veces |

**Con quién acordó cada parte:** las dos, con la repetidora. Ninguna lo nota mirando su secreto: es un número como cualquier otro. Sabrían que son distintos si los compararan, pero para eso tendrían que decirlos.

**Por qué contestaba `True`:** la función no miraba nada. Un control que nunca se vio fallar puede no estar controlando.

**La huella por la misma radio (punto 7).** La repetidora reemplaza la huella dictada por la de su propia clave. `misma_clave` compara dos cosas que vinieron de ella y contesta `True`. La función está bien; lo que falla es el canal.

**Con ML-KEM (punto 8).** El barco compara la huella de la clave de la base. No hay clave pública del barco para comparar. La base queda sin saber quién encapsuló: haría falta otra cosa, como una firma del barco.

**Lo que esto no demuestra:** que una huella de 16 signos alcance. Acá es corta para poder leerla. En un sistema real se usa la que muestra el programa, y completa.

### Si el verificador dice «REVISAR»

- **acordar:** revisá qué elevás a qué. Se eleva la clave que llegó, no `G`.
- **camino:** tiene que devolver una clave pública, no el número guardado, y en los dos sentidos.
- **misma_clave:** las dos cosas que comparás tienen que ser huellas. Si pasa una prueba y no la otra, probablemente contesta siempre lo mismo o mira solo una parte.

## 5. La granja de ostras

**Dictamen:**

1. **Equivocado.** Las huellas terminan distinto (B), así que la boya usó otra clave. La planilla dice «coincide el comienzo» (E): se miró solo una parte.
2. **Equivocado.** Es la más tentadora. La boya no encapsuló para la clave de la central (B), así que la central no podía abrir lo que mandó la boya. Sin embargo, le abrieron 40 mediciones, y las 4 que se compararon traen los mismos datos (D). Para eso, alguien tuvo que abrirlas en el medio y cifrarlas de nuevo con otro secreto. Que abrieran no alcanzaba para saberlo: también abrirían 40 mediciones inventadas. Lo que lo muestra es que los datos coincidan.
3. **Sin sustento.** Pudo ser esa empresa, alguien que entró en sus equipos u otra señal que llegó antes que la de la central. Las constancias muestran que hubo un intermediario, no quién.
4. **Equivocado.** La boya usa la primera clave que le llega (A). Una clave de ML-KEM-1024 se sustituye igual.
5. **Correcto.** Las huellas completas difieren (B): la comparación habría fallado.

**Las 40 mediciones** hay que tratarlas como leídas. Las 36 que nadie comparó, además, como posiblemente cambiadas: quien las abrió pudo escribir otra cosa antes de cifrarlas de nuevo. No se arreglan cambiando la clave ahora.

**Dos cambios para empezar:**

| Cambio | Prueba que hoy falla |
| --- | --- |
| Que la boya traiga cargada desde tierra la huella completa de la central y no encapsule si no coincide | Ofrecerle otra clave pública: tiene que negarse, y hoy la acepta |
| Que el control compare la huella entera y lo haga el programa, no una persona a ojo | Darle una huella que cambia solo en el penúltimo signo: tiene que rechazarla, y hoy la planilla la da por buena |

También vale empezar por apagar o reinstalar la boya 6, si explicás que lo primero es cortar lo que está pasando. Otra alternativa al primer cambio es cargar la clave pública entera. Para probar cualquiera de los dos cambios, comprobá también que con la clave verdadera la boya sí funcione.

**Lo que la central seguiría sin saber:** quién encapsuló. Cualquiera puede hacerlo con su clave pública. Para saber que fue la boya 6 hace falta que la boya pruebe quién es, por ejemplo firmando.
