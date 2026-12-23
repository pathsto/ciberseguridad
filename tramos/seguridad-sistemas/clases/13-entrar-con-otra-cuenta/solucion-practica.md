# Una resolución de referencia

Las letras y las fechas son de la corrida guardada en la práctica. En la tuya cambia el orden: compará por motivo, no por letra.

## 1. Emitir y leer

La función `parte` no usa ninguna clave: solo da vuelta el base64url. Quien tenga el token lee todo lo que dice. Por eso un secreto no va en un campo.

**Lo que esto no demuestra:** que lo leído sea cierto. `leer.py` no comprueba nada.

## 2. Las lecturas

**OpenID Connect.**

- El emisor tiene que coincidir **exactamente** (*exactly match*). Que empiece igual no alcanza.
- Se rechaza si la aplicación no figura entre los destinatarios, y también si figura alguno más en el que ella no confía.
- El nonce tiene que estar en el token si la aplicación lo mandó en el pedido, y con el mismo valor.
- La firma: si el token llegó directo del proveedor, se puede validar el emisor con la conexión TLS en su lugar.

**RFC 9700.**

- Lo comprueba el servicio que recibe el token (*resource server*, la API), en **cada pedido**. Si no era para él, tiene que negarse.
- Si se filtra, limitar los permisos achica el daño: sirve para menos cosas y en menos lugares.

La frase: el token de identidad lo comprueba **la aplicación**, para saber **quién entró**. El de acceso lo comprueba **la API**, para decidir **si cumple ese pedido**.

## 3. Los mensajes

**M, O, S, Q, T, K, R, N, L, P.**

- Van directo entre servidores **R** y **N**. **P** también, si `botes` le habla a la API desde su servidor. Lo que va en una dirección pasa por el navegador y puede quedar en su historial. El código también pasa por ahí, pero sirve una sola vez y quien lo cambia por tokens tiene que identificarse como `botes`.
- Que es Nadia lo decide el proveedor, en **Q**. `botes` se entera recién en **L**, cuando comprueba el token. Que el navegador haya vuelto con un código (K) todavía no le dice quién es.
- Sin el nonce guardado, `botes` no puede comprobar que el token responda a **este** intento.

## 4 y 5. Los ocho tokens

| Token | ¿Se acepta? | Qué decide |
| --- | --- | --- |
| A | No | El tipo: `at+jwt` en la cabecera. Todo lo demás coincide |
| B | No | `exp`: venció el día anterior |
| C | No | `iss`: `/vela` no es `/remo`. La firma pasa |
| D | **Sí** | Pasa todo. Trae `aud` en una lista y no trae `typ` |
| E | No | `nonce`: es de otro intento |
| F | **Sí** | Pasa todo |
| G | No | La firma: lo firmó otra clave |
| H | No | `aud`: es para `regatas` |

**El que no se decide leyendo** es el de la firma. Por lo que dicen, D, F y G están bien. Falta la clave pública y un programa que haga la cuenta. Es la razón por la que leer un token no alcanza.

**El válido que se ve distinto** es D. Una lista con un solo destinatario vale igual que un texto, y `typ` es opcional.

`comprobar.py` como se entrega acepta seis: rechaza el de la firma y el vencido, que sale como `otro: ExpiredSignatureError` porque todavía no tiene su `except`. Una solución:

```python
    try:
        partes = jwt.decode_complete(
            token,
            clave_publica,
            algorithms=["ES384"],
            issuer=EMISOR,
            audience=CLIENTE,
            options={"require": ["exp"]},
        )
    except jwt.InvalidSignatureError:
        return "firma"
    except jwt.ExpiredSignatureError:
        return "vencido"
    except jwt.InvalidIssuerError:
        return "emisor"
    except jwt.InvalidAudienceError:
        return "destinatario"
    except jwt.InvalidTokenError as error:
        return "otro: " + type(error).__name__

    cabecera, campos = partes["header"], partes["payload"]
    if campos.get("nonce") != nonce_enviado:
        return "nonce"
    if cabecera.get("typ", "JWT").upper() != "JWT":
        return "tipo"
    return "acepta"
```

De las 11 marcas del principio quedan 8 con el paso 2, 5 con el paso 3, 3 con el nonce y ninguna con el tipo. Si escribiste antes el tipo que el nonce, la cuenta del medio es otra. También vale comparar `iss` y `aud` a mano, o mirar el tipo primero: con un solo motivo por token, el orden no cambia el resultado.

**Si te quedó una marca:**

- «uno sin vencimiento»: falta `"require": ["exp"]`. Es la que aparece en el punto 8.
- «uno de acceso, con el tipo escrito at+JWT» o «application/at+jwt»: buscaste `at+jwt` y nada más. Esos nombres no distinguen mayúsculas y tienen una forma larga. Decí qué aceptás, en lugar de qué rechazás.
- «uno válido, con el destinatario en una lista y sin tipo»: exigiste que haya `typ`, o que `aud` sea un texto.
- «uno sin nonce», con un error `KeyError`: usaste `campos["nonce"]`, que se corta si falta. Va `campos.get("nonce")`.

**Un token que pasa y sería un problema.** Hay varios:

- El mismo token válido, usado dos veces. Se frena borrando el nonce de la sesión después de usarlo.
- Uno con `aud` `["botes", "regatas"]`. PyJWT lo acepta porque `botes` está. Si `botes` no confía en `regatas`, OpenID Connect manda rechazarlo: hay que mirar la lista completa.
- El de una persona a la que le cerraron la cuenta hace un minuto. En ese mismo intento, pasa hasta que vence. Un vencimiento corto achica ese rato.

**Lo que esto no demuestra:** que el ingreso completo sea seguro. Probaste la decisión sobre un token, no cómo llegó ni cómo se guarda la sesión.

## 6. La fonoteca

1. **Equivocado.** El token pasó todas las comprobaciones (A, E), y no decía ser de Teo: el `sub` es `u-88`, y el de Teo es `u-31` (C).
2. **Correcto.** Pasaron los controles de A, y E muestra el emisor y el destinatario esperados. La comprobación contesta si el token es bueno, y lo era.
3. **Equivocado.** Son dos cuentas: `u-31` y `u-88` (C, E), y la de Abril es la segunda (D). Lo que comparten es la dirección de correo.
4. **Equivocado.** El token de acceso solo permitía leer, y el pedido era de borrado (F). Que un token sea válido no alcanza: el RFC 9700 pide comprobar también que sirva para esa acción.
5. **Sin sustento.** Las constancias muestran que se abrió la ficha 12 y que hubo un pedido de borrado. No dicen qué buscaba nadie. La aplicación abrió esa ficha sola.

**La causa:** `fonoteca` reconoce a la persona por su correo, y el correo pasó a otra.

**El arreglo:** guardar en cada ficha el par `iss` y `sub`, y buscar por ese par. El correo queda como un dato para mostrar. A las fichas viejas hay que ponerles el `sub` que registró su primer ingreso, no el de quien tenga hoy ese correo.

**Cómo se comprueba:** un token con `sub` `u-31` y otro correo abre la ficha 12. Uno con `sub` `u-88` y `locucion@radio.example` no la abre: crea o abre la de Abril.

**Lo que no se puede saber:** si Abril llegó a escuchar algo, quién apretó «borrar» y para qué, y si pasó lo mismo con otras direcciones.

El error más tentador es el 1: alguien vio lo ajeno, así que el token tiene que ser falso. La constancia que lo evita es la E, leída campo por campo. Agregar más comprobaciones al token no habría cambiado nada.
