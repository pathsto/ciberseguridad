# Ocho tokens para una aplicación

La práctica suma 175 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 4.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta en ningún proveedor.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Elegí una vía** y anotala:

- **Con Python:** en Debian 13 u otro Linux, macOS o Windows. Hacés todo.
- **Sin instalar nada:** leés los mismos programas, escribís las mismas decisiones y usás las salidas guardadas del final. Junto a cada resultado anotá «leído», no «ejecutado».

No abras las salidas guardadas antes de escribir tu decisión. Todo pasa en tu computadora: ningún programa se conecta con nadie. La única conexión es la que instala las bibliotecas.

## 1. Instalar y emitir (25 min)

La **terminal** es una ventana donde escribís un comando, apretás Enter y leés la respuesta.

1. Conseguí el laboratorio: descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo.
2. Abrí la terminal y entrá en la carpeta con `cd`, un espacio y la ruta hasta `tramos/seguridad-sistemas/labs/13-ocho-tokens`. Si la ruta tiene espacios, va entre comillas. Para confirmar, `ls` muestra los archivos: tiene que estar `proveedor.py`.
3. Instalá dos bibliotecas: **PyJWT**, que arma y comprueba tokens, y **cryptography**, que hace las firmas.

   En **Debian 13**, con los paquetes del sistema. `apt install` instala programas y `sudo` le da permiso de administrador para hacerlo:

   ```sh
   sudo apt install python3-jwt python3-cryptography
   ```

   Donde la clase dice `python`, escribí `python3`.

   En **otro Linux o macOS**, en un **entorno virtual**: una carpeta con su propio Python, para no tocar el resto de la computadora. El primer comando la crea, el segundo la activa y el tercero instala. Va uno por renglón:

   ```sh
   python3 -m venv trabajo/entorno
   source trabajo/entorno/bin/activate
   python -m pip install --only-binary=:all: "PyJWT[crypto]>=2.10.1"
   ```

   `--only-binary=:all:` pide una versión ya preparada, para no compilar nada. En **Windows**, los comandos están en el README del laboratorio.

   Si algo falla, mirá «Si algo falla» en ese README. Si no sale en 15 minutos, pasá a la vía sin instalar: aprendés lo mismo.
4. Corré `python proveedor.py`. Hace de proveedor: crea una clave P-384, emite ocho tokens y los mezcla. No guarda cuál es cuál. Dejá sin abrir `check.py` y `probar.sh`: muestran más de lo que conviene ver ahora.
5. Mirá uno por dentro con `python leer.py A`. Abrí `leer.py` y buscá la función `parte`. ¿Usa alguna clave? ¿Qué te dice eso sobre poner un secreto en un token?

Los tokens valen 30 días, para que puedas cortar cuando quieras.

**Para retomar:** no vuelvas a correr `proveedor.py`; los tokens quedan en `trabajo/`. Si usás un entorno virtual, en cada terminal nueva repetí el `cd` y el comando que lo activa.

## 2. Dos lecturas en inglés (25 min)

1. Abrí [OpenID Connect Core 1.0](https://openid.net/specs/openid-connect-core-1_0.html), buscá «3.1.3.7» y leé esa sección. Al proveedor le dice *OP*; a la aplicación, *Client* o *RP*. Contestá:
   - ¿Con qué palabra dice que tiene que coincidir el emisor? ¿Alcanza con que empiece igual?
   - ¿Qué dos situaciones con `aud` obligan a rechazar?
   - ¿Cuándo tiene que estar el nonce en el token?
   - ¿Qué comprobación se puede reemplazar por la conexión TLS, y en qué caso?
2. Abrí el [RFC 9700](https://www.rfc-editor.org/rfc/rfc9700.html) y leé el §2.3, «Access Token Privilege Restriction». Contestá:
   - ¿Quién comprueba el destinatario de un token de acceso, y cada cuánto?
   - El primer párrafo habla de limitar permisos. ¿Qué pasa si el token se filtra?
3. Con las dos lecturas, completá: «El token de identidad lo comprueba… para saber…. El de acceso lo comprueba… para decidir…».

**Para retomar:** guardá tus respuestas.

## 3. Los mensajes, en orden (20 min)

En papel. Nadia entra en `botes`. Estos son los diez pasos, desordenados:

| | Paso |
| --- | --- |
| K | El navegador le entrega el código a `botes` |
| L | `botes` comprueba el token de identidad y abre la sesión |
| M | Nadia toca «Entrar con la cuenta de la federación» |
| N | El proveedor le contesta a `botes` con un token de identidad y uno de acceso |
| O | `botes` inventa un nonce, lo guarda en la sesión del navegador y contesta con una redirección al proveedor |
| P | Con la sesión ya abierta, `botes` pide las reservas a la API con el token de acceso |
| Q | Nadia le muestra al proveedor que es ella, con su contraseña o su passkey |
| R | `botes` le manda el código al proveedor, directo, y se identifica como `botes` |
| S | El navegador abre la página del proveedor, y le lleva el nombre `botes` y el nonce |
| T | El proveedor contesta con una redirección de vuelta a `botes`, con un código que sirve una sola vez |

1. Ordenalos y dibujá cuatro columnas: la persona con su navegador, `botes`, el proveedor y la API. Poné una flecha por cada paso que va de una columna a otra.
2. Marcá los que van directo entre servidores. ¿Por qué conviene que los tokens viajen por ahí y no en la dirección del navegador?
3. ¿En qué paso se decide que es Nadia? ¿En cuál se entera `botes`?
4. Si `botes` se olvidara el nonce después del segundo paso, ¿qué comprobación no podría hacer?

**Para retomar:** guardá el dibujo.

## 4. Decidir antes de correr (30 min)

1. Corré `python leer.py`. Arriba está lo que `botes` ya sabe; abajo, lo que **dice** cada token. No comprueba nada.
2. **La decisión.** Son dos válidos y seis que hay que rechazar, cada uno por un solo motivo: vencido, de otro emisor, para otra aplicación, con el nonce de otro intento, de acceso, y uno firmado con otra clave. Copiá la tabla y completala:

   | Token | ¿Se acepta? | Campo que decide | ¿Estás segura o seguro? |
   | --- | --- | --- | --- |
   | A | | | |
   | … | | | |
   | H | | | |

3. Uno de los ocho **no se puede decidir leyendo**. ¿Entre cuáles está? ¿Qué te falta para saberlo?
4. Uno de los válidos se ve distinto del otro. ¿Qué dos cosas cambian en su forma, y por qué no son un motivo para rechazarlo?

El token de acceso trae también el nonce. Lo pusimos para que falle por un solo motivo: no esperes encontrarlo en uno de verdad.

Sin instalar: usá las **salidas A**.

**Para retomar:** guardá la tabla. No la corrijas después: la vas a comparar.

## 5. Escribir la comprobación (45 min)

`comprobar.py` está empezado. La función `decidir` ya comprueba la firma con el algoritmo ES384.

1. Leelo. Esto es lo que puede ser nuevo:

   | En el programa | Qué hace |
   | --- | --- |
   | `jwt.decode_complete(…)` | Comprueba el token y devuelve sus partes. Si algo no pasa, no devuelve nada: lanza una **excepción** |
   | `algorithms=["ES384"]` | La lista de algoritmos que acepta la aplicación |
   | `try:` … `except X:` | Intenta lo primero; si aparece la excepción `X`, hace lo segundo en lugar de cortar el programa |
   | `jwt.InvalidTokenError` | La excepción general: cualquier motivo que no tenga su propio `except` más arriba |

2. Predecí cuántos de tus ocho tokens acepta esta versión. Corré `python comprobar.py` y compará. ¿Cuál quedó identificado que antes no podías decidir?
3. Corré `python check.py`. Le manda a tu función quince tokens nuevos y marca con `REVISAR` los que contesta mal.
4. **Paso 2.** Reemplazá el renglón `options={"verify_aud": False},` por estos tres, y completá los puntos con los nombres que ya importa el programa:

   ```python
               issuer=…,
               audience=…,
               options={"require": ["exp"]},
   ```

   Predecí qué marcas se van y corré `python check.py`.
5. **Paso 3.** Agregá los tres `except` que faltan, debajo del primero y antes del general. Las excepciones son `jwt.ExpiredSignatureError`, `jwt.InvalidIssuerError` y `jwt.InvalidAudienceError`. Cada uno devuelve su motivo: `"vencido"`, `"emisor"` o `"destinatario"`, escrito igual.
6. **Paso 4.** Escribí las dos comparaciones que PyJWT no hace. `campos.get("nonce")` da el nonce del token, o `None` si no hay. `cabecera.get("typ")` hace lo mismo con el tipo. `texto.upper()` lo pasa a mayúsculas; con `None` se corta, así que fijate primero si hay tipo. Devolvé `"nonce"` o `"tipo"`. Predecí y corré después de cada una.
7. Cuando diga «Todo coincide», corré `python comprobar.py` y compará con tu tabla de la parte 4. Para cada diferencia, anotá qué habías mirado y qué había que mirar.
8. **Una prueba más.** Cambiá `{"require": ["exp"]}` por `{}`. Predecí qué marca aparece, corré `python check.py`, y volvé a dejarlo como estaba.
9. Escribí **un token que tu función acepta y que igual sería un problema**. ¿Qué dato o qué control haría falta para frenarlo?

`bash check.sh` hace lo mismo que `python3 check.py`. En una aplicación de verdad, el ingreso completo se hace con una biblioteca de OpenID Connect mantenida: esta función sirve para saber qué tiene que comprobar.

Sin instalar: leé `comprobar.py` y las **salidas B**. Escribí los pasos en papel, seguí con el dedo los ocho tokens y decí qué devuelve tu versión en cada uno. Los puntos 8 y 9 se contestan igual.

**Para retomar:** guardá tu `comprobar.py` y la comparación. Al terminar la clase, borrá la carpeta `trabajo`.

## 6. La ficha de la fonoteca (30 min)

En papel y **sin ayuda**. Caso ficticio.

Una fonoteca guarda grabaciones de radio. Su aplicación, `fonoteca`, deja entrar con las cuentas de un proveedor, `https://cuentas.example/radio`. Su API, `grabaciones`, entrega los audios. Todas las fechas son de 2026.

| | Constancia |
| --- | --- |
| A | Desde enero, `fonoteca` comprueba firma, algoritmo, emisor, destinatario, vencimiento, nonce y tipo. El 9 de octubre se probó con un token malo de cada clase, y rechazó todos |
| B | Cuando acepta un token, busca la ficha de la persona por el campo `email` |
| C | La ficha 12 se creó en marzo, con el primer ingreso de Teo: `sub` `u-31`, `email` `locucion@radio.example`. Tiene grabaciones privadas |
| D | Teo dejó la radio en agosto. En septiembre, el proveedor le dio la dirección `locucion@radio.example` a Abril, que tiene su propia cuenta, `u-88` |
| E | El 14 de octubre a las 10:02 se aceptó un token: `iss` correcto, `aud` `fonoteca`, `sub` `u-88`, `email` `locucion@radio.example`. Se abrió la ficha 12 |
| F | A las 10:05, la API recibió un pedido para borrar una grabación de esa ficha, con un token de acceso vigente, para `grabaciones`, que solo permitía leer. Lo rechazó |

Este es el informe que circula:

1. «Alguien falsificó un token para hacerse pasar por Teo.»
2. «La comprobación del token contestó bien: era auténtico, vigente y para `fonoteca`.»
3. «Abril entró con la cuenta que Teo tenía en el proveedor.»
4. «La API hizo mal en rechazar el borrado: el token era válido.»
5. «Abril buscaba las grabaciones privadas de Teo.»

Entregá:

- un dictamen de cada punto y con qué constancia: **correcto** si las constancias lo muestran, **equivocado** si alguna lo contradice, **sin sustento** si ninguna lo muestra ni lo contradice;
- la causa, en una frase;
- un cambio en `fonoteca` para que no vuelva a pasar;
- cómo comprobarías el arreglo, con un caso que tiene que abrir la ficha 12 y otro que no;
- qué no podés saber con estas constancias.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

## Salidas guardadas para la vía sin instalar

Son de una corrida real de este laboratorio, hecha el 23 de diciembre de 2026 en macOS, con Python 3.12.8, PyJWT 2.14.0 y cryptography 50.0.1. En la tuya cambian el orden, el nonce y las fechas.

**Salidas A.** Lo que mostró `leer.py`, pasado a una tabla. `botes` espera el emisor `https://entrada.example/remo`, se llama `botes` y mandó el nonce `4T3G0Ym8-IFn3cyc`. Son las 18:52 UTC del 23 de diciembre de 2026. Los ocho traen `alg` `ES384`, `kid` `entrada-1` (el nombre de la clave) y `sub` `r-2071`; todos los `iss` empiezan con `https://entrada.example`.

| | `typ` | `iss` termina en | `aud` | `exp` (UTC) | `nonce` |
| --- | --- | --- | --- | --- | --- |
| A | `at+jwt` | `/remo` | `"botes"` | 2027-01-22 18:52 | `4T3G0Ym8-IFn3cyc` |
| B | `JWT` | `/remo` | `"botes"` | 2026-12-22 18:52 | `4T3G0Ym8-IFn3cyc` |
| C | `JWT` | `/vela` | `"botes"` | 2027-01-22 18:52 | `4T3G0Ym8-IFn3cyc` |
| D | no trae | `/remo` | `["botes"]` | 2027-01-21 18:52 | `4T3G0Ym8-IFn3cyc` |
| E | `JWT` | `/remo` | `"botes"` | 2027-01-22 18:52 | `ZnJBZPttsuXl6V0O` |
| F | `JWT` | `/remo` | `"botes"` | 2027-01-22 18:52 | `4T3G0Ym8-IFn3cyc` |
| G | `JWT` | `/remo` | `"botes"` | 2027-01-22 18:52 | `4T3G0Ym8-IFn3cyc` |
| H | `JWT` | `/remo` | `"regatas"` | 2027-01-22 18:52 | `4T3G0Ym8-IFn3cyc` |

El A trae tres campos más: `client_id` `"botes"`, `scope` `"reservas:leer"` y `jti` `"70a29d9fd54c"`.

**Salidas B.** `comprobar.py` como se entrega, con esos ocho tokens:

```text
A acepta
B otro: ExpiredSignatureError
C acepta
D acepta
E acepta
F acepta
G firma
H acepta
```

`check.py`, con esa misma versión:

```text
bien     uno válido
bien     uno válido, con el destinatario en una lista y sin tipo
REVISAR  uno vencido ayer. Tu programa devolvió: otro: ExpiredSignatureError
REVISAR  uno para otra aplicación. Tu programa devolvió: acepta
REVISAR  uno de otro emisor, firmado con la misma clave. Tu programa devolvió: acepta
bien     uno firmado con otra clave
REVISAR  uno con el nonce de otro intento. Tu programa devolvió: acepta
REVISAR  uno de acceso. Tu programa devolvió: acepta
REVISAR  uno de acceso, con el tipo escrito at+JWT. Tu programa devolvió: acepta
REVISAR  uno de acceso, con el tipo escrito application/at+jwt. Tu programa devolvió: acepta
REVISAR  uno sin vencimiento. Tu programa devolvió: acepta
REVISAR  uno sin nonce. Tu programa devolvió: acepta
REVISAR  uno sin destinatario. Tu programa devolvió: acepta
REVISAR  uno sin emisor. Tu programa devolvió: acepta
bien     uno sin firma, con el algoritmo none
Casos para revisar: 11 de 15
```

> **Fuente:** las dos lecturas de la parte 2 son el §3.1.3.7 de [OpenID Connect Core 1.0](https://openid.net/specs/openid-connect-core-1_0.html) y el §2.3 del [RFC 9700](https://www.rfc-editor.org/rfc/rfc9700.html). Los pasos de la parte 3 siguen el §3.1.1 de OpenID Connect Core y el §4.1 del [RFC 6749](https://www.rfc-editor.org/rfc/rfc6749.html), que dice que el código se usa una sola vez. Las opciones y las excepciones de PyJWT, de sus [ejemplos de uso](https://pyjwt.readthedocs.io/en/stable/usage.html). Todas solo se enlazan. El laboratorio y los casos son propios.
