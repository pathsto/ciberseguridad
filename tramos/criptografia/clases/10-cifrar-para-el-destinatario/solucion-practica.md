# Una resolución de referencia

Las salidas son del laboratorio, corrido por su `probar.sh` en macOS con Python 3.12.16 y cryptography 51.0.1. Si la tuya dice otra cosa, vale la tuya: anotala y buscá la causa.

## 1. Una copia

- Las dos copias son distintas y las dos abren. Cada una lleva un secreto nuevo.
- La copia mide siempre **1136 bytes más** que el texto. Con 49, mide 1185; con 2, mide 1138.
- Quien la ve sin clave sabe cuánto mide el texto. También ve el nombre del archivo y cuándo se guardó, si están a la vista.

**Lo que esto no demuestra:** que nadie pueda abrirla sin la clave. Eso se apoya en el análisis público de los algoritmos, no en este programa.

## 2. La norma

1. En PSK, Auth y AuthPSK: «Proof of sender origin for PSK, Auth, and AuthPSK modes». Falta **Base**.
2. No: el texto lo elige cualquiera, la clave pública la puede ver cualquiera y el info no es un secreto. Coincide con Base.
3. Que la clave privada de quien recibe no se exponga nunca: «not compromised at any point in time». No alcanza con que esté a salvo el día en que se cifra.
4. Protege dentro de una serie de mensajes que comparten un mismo comienzo, porque hay que abrirlos en orden: «HPKE provides no other replay protection». Acá cada archivo empieza de cero, así que no sirve.

## 3. Las dos partes

```python
def armar_privada(bytes_mlkem, bytes_x25519):
    parte_mlkem = MLKEM768PrivateKey.from_seed_bytes(bytes_mlkem)
    parte_x25519 = X25519PrivateKey.from_private_bytes(bytes_x25519)
    return MLKEM768X25519PrivateKey(parte_mlkem, parte_x25519)


def armar_publica(bytes_mlkem, bytes_x25519):
    parte_mlkem = MLKEM768PublicKey.from_public_bytes(bytes_mlkem)
    parte_x25519 = X25519PublicKey.from_public_bytes(bytes_x25519)
    return MLKEM768X25519PublicKey(parte_mlkem, parte_x25519)
```

Las marcas van de cuatro a dos y a ninguna. También vale todo en un solo renglón.

**Si te quedó una marca:**

- «la función devuelve None»: falta `return`, o quedó el `return None` de antes.
- «Expected MLKEM768PublicKey for mlkem_key»: pasaste las partes al revés, o cargaste una privada en lugar de una pública.
- «no abre (InvalidTag)»: la clave se armó, pero no con lo que estaba guardado.
- «IndentationError»: algún renglón no tiene los cuatro espacios.

**La idea de tu compañera** da `InvalidTag` en `armar_privada`. Una parte nueva mide lo mismo y es otra clave.

## 4. Las siete pruebas

`respaldar.py` lee solo las dos partes públicas.

| Prueba | ¿Abren? | Por qué |
| --- | --- | --- |
| 1. El taller | Las tres | Es la privada que corresponde, con el mismo info |
| 2. La notebook | Ninguna (`TypeError`) | Tiene la pública, y abrir pide una privada |
| 3. Otra organización | Ninguna (`InvalidTag`) | Es una privada, pero de otro par |
| 4. Otro uso en el info | Ninguna (`InvalidTag`) | Los bytes del info no son los que se usaron al cifrar |
| 5. Dos copias intercambiadas | Solo `presupuesto.txt` | El info lleva el nombre del archivo que se busca |
| 6. `visitas.txt` inventado | **Las tres** | Para hacerlo alcanzan la clave pública y el info, que no son secretos |
| 7. Copia vieja repuesta | **Las tres** | Es auténtica, y el info no dice de cuándo es |

**La 2.** El `TypeError` lo da la biblioteca al ver que la clave no es privada. No muestra por sí solo que sea imposible: eso se apoya en que de la pública no se saca la privada. Lo que sí ves es que la notebook hizo las tres copias y no tiene con qué abrirlas.

**La 6.** Según el §9.1, probar quién mandó es una meta de los otros tres modos. En Base, abrir dice «lo cifraron para mí y no cambió». La huella de `visitas.txt` no es la del papel, y así se nota el cambio. Servía porque el papel estaba fuera del alcance de quien escribe en la carpeta: en la misma carpeta, habría cambiado las dos cosas. Una firma de la notebook hace ese trabajo sin papel.

**La 7.** Al info le falta un número de copia o una fecha. El taller tiene que sacarlo de **su propio** registro, por ejemplo «la última fue la 12, espero la 13». Si lo lee del nombre del archivo que está en la carpeta, quien repone la copia elige también ese nombre.

**Lo que esto no demuestra:** que quien puso el archivo falso quisiera hacer daño. Tampoco quién fue.

## 5. La recuperación

**Sin la mitad X25519**, `abrir.py` se detiene: falta el archivo. Con una mitad ajena, ninguna abre. Hacen falta las dos partes que se crearon.

**Si no existiera `caja`**, lo respaldado no se recupera. Al taller le queda lo que siga sin cifrar en algún lado: acá, los tres originales de la notebook. Con ellos puede hacer claves nuevas y copias nuevas. Un archivo ya borrado de la notebook se perdió, aunque su copia esté entera.

**Con `caja`** abren las tres y las huellas coinciden con las que anotaste. «ABRE» solo dice que la copia se cifró para esa clave. La comparación agrega que el contenido es el que querías respaldar: el archivo inventado de la parte 4 también decía «ABRE».

**Con las claves nuevas**, el taller no abre las copias de antes y `caja` sí. Si esa clave la tiene otra persona, sigue abriendo todo lo anterior. El cambio protege las copias que se hagan desde ahora con la pública nueva. Por eso conviene conservar la clave vieja mientras haga falta abrir lo viejo, y dar por leído lo que esa persona pudo bajar.

**Lo que esto no demuestra:** que la segunda copia vaya a servir dentro de tres años. La prueba se repite.

## 6. Los informes de las cuevas

**Dictamen:**

1. **Equivocado.** La tablet 2 estuvo sin batería del 1 al 10 (F). Y la razón no vale: abre cualquier informe hecho con la clave pública, que está en la página (B, E).
2. **Correcto.** En la computadora hay una copia de la clave privada, sin cifrar (G). Es la misma que abrió los 40 desde la copia de Bruno (H), y la carpeta la lee cualquiera que tenga el enlace (D).
3. **Equivocado.** La copia de Bruno resolvió la pérdida. No resolvió que otra persona tenga la misma clave (G): va a poder leer también los informes que se hagan con ella.
4. **Sin sustento.** Pudo ser un vecino, porque la clave y el info están a la vista (B, C). También pudo ser cualquier otra persona. Nada dice quién.
5. **Equivocado.** El info no es un secreto. Quien fabricó el informe habría escrito la fecha del 5, igual que escribió `cuevas/informe/v1`. Una fecha en el info ayuda contra un informe viejo repuesto, y este era nuevo.

**Hoy, en orden:**

1. Crear un par de claves nuevo y poner la pública en las tres tablets y en la página. En cada tablet se compara la huella completa con la de la sede, en persona.
2. Cerrar la lectura de la carpeta y revisar quién entró, si quedó registro.
3. Conservar la clave vieja para abrir los 40 informes, y guardar la nueva en dos lugares y sin dejarla suelta en un archivo.
4. Dar por conocidas las cuevas de esos informes y cuidarlas de otra manera.

El orden de 1 y 2 puede cambiar. **Lo que ya no se arregla:** que los 40 informes se puedan leer con la clave robada.

**Para saber qué tablet mandó:** cada tablet tiene su propia clave de firmar y firma el informe. La sede comprueba con una lista propia, que no sale de la carpeta. El caso que tiene que pasar es un informe firmado por la tablet 2 con su clave. El que no, uno cifrado con la clave pública del grupo y sin firma, o firmado con otra clave, aunque abra bien. Los avisos de vecinos van a seguir llegando sin firma: se guardan aparte, como lo que son. También vale que cada tablet comparta con la sede una clave propia y le ponga un MAC a cada informe.

**Lo que no se puede saber:** quién mandó el informe del 5, si la cueva que nombra existe, si quien tiene la computadora encontró la clave, y si alguien leyó los informes antes del 8.

El error más tentador es el 3: con la copia de Bruno todo volvió a abrir, y parece que el problema terminó. Perder una clave y que la copien son dos problemas. La segunda copia resuelve solo el primero.
