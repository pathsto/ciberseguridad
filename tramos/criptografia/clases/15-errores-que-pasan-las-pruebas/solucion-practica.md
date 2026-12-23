# Una resolución de referencia

Las salidas son del laboratorio, corrido en macOS con Python 3.12.8 y cryptography 51.0.1. Si la tuya dice otra cosa, vale la tuya: anotala y buscá la causa.

## 1. Leer

1. Sirven las de algoritmos viejos o débiles, claves (por defecto, débiles, reusadas, sin cambio), claves en el repositorio, *initialization vectors* y cifrado autenticado, contraseñas como claves, azar que no es para seguridad, hashes viejos, mensajes de error que ayudan a quien ataca y si el algoritmo se puede esquivar. Quedan afuera la de encabezados del navegador y la del certificado del servidor, que hablan de datos que viajan. Si dejaste alguna más afuera con una razón, está bien.
2. No de manera directa. Hay una sobre mensajes de error que le sirven a quien ataca, y es otra cosa: acá el problema es que no hay ningún mensaje. La más cercana es la última, si el algoritmo se puede esquivar (*bypassed*).
3. Para quienes desarrollan bibliotecas de criptografía. Igual te sirven: tu programa también puede arruinar lo que la biblioteca hace bien.
4. Contra el resultado esperado que trae cada caso.

## 2. La única prueba pasa

Con la copia alterada, el programa dice «Cuaderno restaurado. Renglones: 0» y deja el cuaderno vacío. Nadie necesitó la clave.

| Línea | Qué promesa rompe | Pregunta de OWASP | Cómo se ve |
| --- | --- | --- | --- |
| `NONCE = b"campanas-001"` | Que no se lea y que no se falsifique | *initialization vectors … reused* | En el resultado |
| `except Exception:` y `return ""` | Que un cambio se note | Ninguna la nombra | En el resultado, con una copia alterada |
| `random.choice(…)` | Que el código no se adivine | *randomness … not designed to meet cryptographic requirements* | Armando la situación |
| `frase.encode().ljust(…)` | Que probar frases cueste | *passwords … used as cryptographic keys* | Armando la situación |
| `bytes.fromhex("5f0c…")` | Que la clave la tenga solo quien debe | *crypto keys checked into source code repositories* | Leyendo |

La que falta en la lista de OWASP es el error ignorado. Una lista ayuda a mirar y no reemplaza la pregunta «¿qué hace si le doy algo malo?».

**Bien tomada:** la fecha va como dato asociado, así que la copia de un día no abre como si fuera de otro. También vale AES-GCM en lugar de un cifrado que no detecta cambios, o 12 bytes para el nonce.

## 3. Primero las pruebas

```python
def prueba_copia_alterada():
    copia = copias.cifrar(CLAVE, "colada 41", FECHA)
    assert copias.abrir(CLAVE, copia, FECHA) == "colada 41"
    cifrado = bytearray.fromhex(copia["cifrado"])
    cifrado[0] ^= 1
    copia["cifrado"] = cifrado.hex()
    assert se_rechaza(copias.abrir, CLAVE, copia, FECHA)


def prueba_codigo_sin_semilla():
    random.seed(7)
    uno = copias.nuevo_codigo()
    random.seed(7)
    otro = copias.nuevo_codigo()
    assert uno != otro


def prueba_frase_completada():
    copia = copias.cifrar_con_frase("bronce viejo", "colada 41", FECHA)
    assert copias.abrir_con_frase("bronce viejo", copia, FECHA) == "colada 41"
    assert se_rechaza(copias.abrir_con_frase, "bronce nuevo", copia, FECHA)
    completada = b"bronce viejo".ljust(32, b"0")
    assert se_rechaza(copias.abrir, completada, copia, FECHA)
```

Las cuatro fallan hoy. Hay otras buenas. Para la frase, sirve mirar que dos copias hechas con la misma tengan un `salt` distinto, o que dos frases con los mismos 32 primeros caracteres no se abran entre sí.

**No alcanza** con pedir mil códigos y ver que son distintos: con `random` también lo son.

**La clave.** Comparar lo que sale no la muestra: con esa clave o con otra, cifra y abre. La delata la línea `return bytes.fromhex("5f0c…")`. Para que alguien la vea alcanza con que reciba el programa. También es buena respuesta una prueba que mire de dónde sale: sin ningún archivo de clave, el programa tendría que negarse a cifrar, y hoy cifra. Si existe `clave.txt`, la prueba lo tiene que apartar mientras corre:

```python
def prueba_sin_archivo_de_clave():
    ruta = os.path.join(copias.CARPETA, "clave.txt")
    if os.path.exists(ruta):
        os.rename(ruta, ruta + ".x")
    try:
        assert se_rechaza(copias.leer_clave)
    finally:
        if os.path.exists(ruta + ".x"):
            os.rename(ruta + ".x", ruta)
```

**El punto 6.** No. Hoy `abrir` no rechaza nunca: con una clave equivocada devuelve un texto vacío, y `se_rechaza` da `False`. La prueba de la frase fallaría aunque la frase estuviera bien tratada. Recién después de corregir `abrir`, si sigue fallando, la causa es la frase. Por eso conviene empezar por ahí.

## 4. Corregir y repetir

1. Tu programa acepta los 81 y la biblioteca los rechaza a todos. La comprobación se hizo; el programa tiró el resultado. Los controles abren en los dos casos.
2. Alcanza con sacar el `try` y el `except`:

   ```python
   def abrir(clave, copia, fecha):
       nonce = bytes.fromhex(copia["nonce"])
       cifrado = bytes.fromhex(copia["cifrado"])
       return AESGCM(clave).decrypt(nonce, cifrado, fecha.encode()).decode()
   ```

   También vale atrapar el error y lanzar uno propio, más claro. Devolver `None` depende de que nadie se olvide de mirarlo. Ahora los 81 se rechazan, y las otras cuatro fallas siguen ahí: esos casos no dicen nada de ellas.
3. En `cifrar`: `nonce = os.urandom(12)`, y usar esa variable en las dos líneas que siguen.
4. `return secrets.token_hex(16)`.
5. La parte que faltaba:

   ```python
   def cifrar_con_frase(frase, texto, fecha):
       salt = os.urandom(16)
       copia = cifrar(clave_de_frase(frase, salt), texto, fecha)
       copia["salt"] = salt.hex()
       return copia


   def abrir_con_frase(frase, copia, fecha):
       return abrir(clave_de_frase(frase, bytes.fromhex(copia["salt"])), copia, fecha)
   ```

6. La copia del 2 de noviembre se rechaza con `InvalidTag`. Nadie la alteró: se cifró con la clave vieja. `InvalidTag` dice que algo no coincide, no qué. El cuaderno queda como estaba, porque el error corta antes de escribir.
7. La clave vieja ya la vieron. Mudarla de lugar no cambia quién la tiene. Hace falta una nueva, y las copias viejas se abren con la anterior en un equipo del taller, se cifran otra vez y se borran. Quien ya se llevó una copia vieja y la clave la puede leer: eso no se deshace. Además, con el nonce repetido, que una copia vieja abra no prueba que la hizo el taller.
8. «Todo pasa.»
9. No están mal. Muestran que la frase sola no abre, y con SHA-256 tampoco abre. Lo que cambia es cuánto cuesta cada intento. En la máquina donde se probó la clase, SHA-256 hizo unos 3.400.000 cálculos por segundo y Argon2id, unos 70. Lo delata la línea que convierte la frase: `hashlib.sha256(…)`. Se puede medir el tiempo, y es lo que hace el verificador con tu programa, pero un umbral así depende de la máquina.
10. Por ejemplo: borrar una copia, arruinarla para que no abra o poner una versión anterior de **la misma fecha**, que sigue siendo auténtica. Contra lo primero sirve otra copia en un lugar donde esa persona no pueda escribir.

**Lo que esto no demuestra:** que el programa sea seguro. Muestra que no tiene estas cinco fallas, vistas así.

## 5. El inventario de estampillas

1. **Sin sustento.** La prueba 2 terminó en un error porque faltaba un dato, no por la alteración (B). La 4 probó la biblioteca y no `abrir` (E). Ninguna fila dice qué hace `abrir` con un inventario alterado: puede estar bien. Si pusiste «equivocado» porque las pruebas no muestran lo que el informe dice, tu razón es la misma.
2. **Equivocado.** En una corrida no se repite (C). Pero el contador vuelve a 1 cada vez que se abre (D), se abre todos los jueves (G) y la clave es siempre la misma (F). El segundo jueves repite.
3. **Equivocado.** No está en el código y está al lado, en la misma carpeta que se publica (F).
4. **Equivocado.** No muestra que esté protegido, pero algo muestra: los 500 inventarios sanos abren y vuelven iguales (A). Es la única que lo hace. Sin ella, un programa que da error siempre parecería seguro, y la prueba 2 muestra qué fácil es que pase.
5. **Correcto.** Es lo que muestra E, ni más ni menos.

**Las pruebas:**

| Para | Control | Caso | Hoy |
| --- | --- | --- | --- |
| 1 | `abrir`, con todos sus datos, abre el inventario intacto | El mismo pedido, con un byte cambiado: se tiene que rechazar | No se sabe |
| 2 | Dos cifrados en la misma corrida tienen nonces distintos | Cifrar uno, cerrar el programa, abrirlo y cifrar otro: los nonces tienen que ser distintos | Falla: los dos usan el 1 |

**Primero la clave.** La tienen todos los socios, y con ella se leen los inventarios sin aprovechar ninguna otra falla. Hace falta una nueva, fuera del repositorio. Sacar el archivo no alcanza: ya lo vieron, y el repositorio guarda las versiones anteriores. En el mismo paso conviene corregir el nonce, para que la clave nueva no empiece a repetir. También es defendible empezar por el nonce, si aclarás que igual hay que cambiar la clave.

**No se sabe:** qué hace `abrir` con un inventario alterado, si alguien ya copió la clave ni si la usó.
