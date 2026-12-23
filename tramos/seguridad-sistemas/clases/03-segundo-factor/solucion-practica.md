# Una resolución de referencia

Las salidas son del laboratorio, corrido por su `probar.sh` en Ubuntu 24.04 con Python 3.12.3 y cryptography 51.0.1. Si la tuya dice otra cosa, vale la tuya: anotala y buscá la causa.

## 1. Un código

El segundo 59 cae en el paso 1 y el 60, en el 2.

**A mano:** el último byte es `ab`. Su segundo signo es `b`, que vale 11. Los cuatro bytes empiezan en la posición 11: `c1`, `39`, `7e` y `ea`. La cuenta da `94287082`, el valor del RFC para el segundo 59 con SHA-1.

```python
    return segundos // PERIODO
```

Coinciden los 18. `int(segundos / PERIODO)` también vale. Si usaste `/` solo, queda un número con decimales y el programa se corta con un error. Si usaste `round`, el segundo 59 cae en el paso 2.

**Lo que esto no demuestra:** que el programa sea seguro. Muestra que hace la misma cuenta que el RFC en esos seis momentos.

## 2. Las lecturas

**RFC 6238.** Aconseja aceptar como mucho un paso de demora. Quien ve el código antes de que se use puede usarlo mientras dure la ventana. Después de aceptar un código, está prohibido aceptarlo de nuevo: `MUST NOT` es una obligación.

**OWASP.**

| Punto | Dónde se mira |
| --- | --- |
| Tipo `webauthn.get` | `decidir.py` |
| Desafío igual, sin vencer y sin usar | Que sea igual, en `decidir.py`. Que no se haya usado, en `atender`, que lo gasta. Que no haya vencido, en ninguno |
| Origen en la lista | `decidir.py` |
| Huella del RP ID | `decidir.py` |
| La passkey existe y es de esa cuenta | `atender`: la busca entre las de la cuenta que está entrando |
| Está activa, su algoritmo vale y la firma pasa | El algoritmo y la firma, en `decidir.py`. Que esté activa, en `atender`, si al darla de baja se la saca de la lista |
| Presencia, y verificación si se pide | `decidir.py` |
| El identificador de usuario, si viene | En ninguno |
| Extensiones y avisos de página incrustada | En ninguno |

Le faltan al menos esos tres controles: el vencimiento, el identificador y las extensiones. Además, el desafío tiene que quedar atado a la sesión de quien lo pidió. Por eso OWASP pide usar una biblioteca mantenida.

## 3. Una sola vez

Como se entrega, falla en dos casos: acepta otra vez el mismo código, porque no recuerda, y rechaza el del paso anterior, porque no lo mira.

Al agregar solo el paso anterior, las marcas **suben a cuatro**. Se arregla una y aparecen tres: ahora un código usado sigue sirviendo también en el paso siguiente. Agrandar la ventana sin recordar agranda el problema.

```python
    for candidato in (paso, paso - 1):
        if candidato not in cuenta["usados"] and codigo(cuenta["secreto"], candidato) == recibido:
            cuenta["usados"].append(candidato)
            return True
    return False
```

Hay otras que valen:

- **Anotar el código en lugar del paso.** Rechaza los repetidos. Con el tiempo la lista crece y puede rechazar un código nuevo que coincida con uno viejo: conviene borrar los que ya salieron de la ventana.
- **Guardar solo el último paso aceptado** y exigir uno mayor. Ocupa menos. También rechaza el código anterior si ya se usó el actual, aunque nadie lo haya usado. El RFC no lo exige y no lo prohíbe.

El programa compara con `==` porque es más fácil de leer. En un sitio de verdad se usa `hmac.compare_digest`, que tarda lo mismo acierte o no: así el tiempo de respuesta no da pistas.

**Si te quedó una marca:**

- «cuando ya es el del paso anterior»: anotaste el paso del reloj, no el del código.
- «después de equivocarse»: anotás antes de comparar.
- «el primer código otra vez, después de aceptar el siguiente»: recordás solo el último y comparás si es distinto. Guardá los dos, o exigí un paso mayor.
- «un paso que todavía no empezó»: aceptás `paso + 1`. Sirve para teléfonos adelantados, y acá la consigna no lo pide.
- «empieza con cero»: convertiste el código en número y perdiste el cero.

**Las preguntas.**

- Un código sirve durante 60 segundos como máximo: los 30 de su paso y los 30 del siguiente.
- Si el panel se reinicia, `usados` queda vacía y el mismo código vuelve a entrar mientras siga en la ventana. Hay que guardar lo usado en un lugar que sobreviva al reinicio.
- Hace falta un límite de intentos fallidos por cuenta.

**Lo que esto no demuestra:** que el código lo haya mandado la dueña de la cuenta.

## 4. Diez respuestas

| Respuesta | ¿Se acepta? | Qué dato la frena |
| --- | --- | --- |
| A | Sí | |
| B | No | El origen: es la página de pruebas |
| C | No | Las banderas: valen 1, falta la verificación |
| D | No | El desafío: es de otro ingreso |
| E | Sí | 29 es 1 + 4 + 8 + 16: están las dos que se exigen |
| F | No | El RP ID: es el de todo el centro |
| G | No | La firma: se hizo con otra clave |
| H | No | El tipo: es de registro |
| I | No | El algoritmo: ES256 ya no está en la lista |
| J | No | Las banderas: valen 4, falta la presencia |

La firma pasa en **nueve** y se aceptan **dos**. Que la firma pase dice que esas partes no cambiaron y que las firmó esa clave. Las otras siete se frenan leyendo lo que dicen.

La J es rara en la práctica: un dispositivo que comprueba a la persona suele avisar también la presencia. El laboratorio la arma a mano para que cada caso falle por un solo motivo.

## 5. La decisión

Al empezar hay nueve marcas de doce.

```python
    if datos["challenge"] != esperado["desafio"]:
        return "desafio"
    if datos["origin"] not in esperado["origenes"]:
        return "origen"
    if datos["huella_rp_id"] != huella(esperado["rp_id"]):
        return "rpid"
    if not datos["banderas"] & PRESENCIA:
        return "presencia"
    if not datos["banderas"] & VERIFICACION:
        return "verificacion"
    if credencial["algoritmo"] not in esperado["algoritmos"]:
        return "algoritmo"
    if not firma_pasa(credencial, respuesta):
        return "firma"
```

En este orden, quedan 8, 5, 4, 3, 2, 1 y 0. El origen saca tres de una vez: la página de pruebas, un nombre que empieza igual y sigue, y otro puerto. El orden puede ser otro, también con la firma primero: ninguna respuesta se acepta hasta pasar todos los pasos.

**Si te quedó una marca:**

- «un origen que empieza igual y sigue»: usaste `startswith`. Se compara la dirección completa.
- «de una passkey que tiene copia»: comparaste las banderas con 5. Se mira cada una por separado.
- «con otro RP ID»: comparaste el nombre con la huella. Falta `huella(…)`.

**Sin el paso del origen** vuelven tres marcas. En los tres casos la firma es buena: el navegador anotó el origen verdadero de la página y el dispositivo lo firmó. La firma impide que alguien lo cambie, no elige cuáles valen.

**La misma respuesta dos veces:** la segunda da «sin desafío pendiente». `atender` saca el desafío en el primer intento, salga bien o mal. Es el equivalente de anotar el código usado.

## 6. El engaño

Acepta, rechaza, el navegador se niega, no tiene ninguna passkey y `origen`.

El código que se rechaza es el de Nadia, no el del otro: el que llega primero gana. Para ella la señal es un código correcto rechazado por repetido, y conviene avisar.

La firma lleva el **origen** de la página que la pidió. El código no lleva nada parecido. Si el panel ofrece un código como alternativa, la página falsa va a pedir el código.

**Lo que esto no demuestra:** cómo se comporta un navegador de verdad. `navegador` es un resumen de la regla de la norma.

## 7. El mapa de las cuevas

**Dictamen:**

1. **Sin sustento.** Nada muestra que alguien tenga una copia de la passkey, y nada lo descarta. Tampoco hace falta para explicar lo que pasó: el equipo 1 entró con un código (A y F).
2. **Equivocado.** Aceptó el primero y rechazó el segundo por repetido (A). Hizo lo que tenía que hacer.
3. **Correcto.** Bruno escribió en su computadora el código que tenía en el teléfono, y el sitio lo rechazó porque ya se había usado (A y B). El único que se había aceptado es el del equipo 1.
4. **Equivocado.** La página era otra dirección (C): `mapa-cuevas`, con guion. Un navegador que cumple la norma no le da una firma para `mapa.cuevas.example`, y si llegara una con ese origen, el sitio la rechaza (E).
5. **Equivocado.** A las 21:03:24 el código seguía en la pantalla de Bruno (B), y los relojes coinciden (D). Entonces era el del paso que empezó a las 21:03:00. A las 21:03:11 ya era el actual.

**La causa:** el sitio deja entrar con un código a quien tiene passkey, y un código se puede pasar de una página a otra.

**Ahora mismo:** cerrar la sesión del equipo 1, que sigue abierta. También hay que tratar el mapa como ya copiado, y cambiar la contraseña de Bruno si la escribió en la página falsa.

**El cambio:** las cuentas con passkey dejan de aceptar códigos. Para no quedar afuera si se pierde el teléfono, cada persona registra una segunda passkey en otro dispositivo.

**Cómo se comprueba:** Bruno entra con su passkey, y tiene que pasar. Con un código correcto y sin usar de su cuenta, se tiene que rechazar. Probar solo lo primero no muestra que la puerta esté cerrada.

**Lo que no se puede saber:** quién está detrás del equipo 1, cuánta gente más recibió el correo y qué hizo con el mapa.

El error más tentador es el 5: acortar la ventana suena a más seguridad. La constancia que lo evita es el detalle de que el código seguía en la pantalla.
