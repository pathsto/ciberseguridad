# Lo que queda guardado

## La contraseña, no; su hash, sí

La base la puede ver más gente que la aplicación: quien hace las copias, quien arregla un error, quien entra sin permiso. Si ahí están las contraseñas, esa persona entra en cada cuenta, acá y en los otros sitios donde alguien la repitió.

Un **hash** es una cuenta que convierte un texto en otro de largo fijo. El mismo texto da siempre lo mismo, y no hay manera práctica de volver atrás. El servidor no necesita leer la contraseña: le alcanza con rehacer la cuenta y comparar.

Pero una contraseña la eligió una persona, y se puede **probar**: hacer la cuenta con millones de contraseñas usadas y mirar cuál coincide. Contra eso, la función para contraseñas hace dos cosas. Suma un valor al azar por cuenta, el **salt**, así dos contraseñas iguales no se ven iguales. Y es lenta a propósito, para que cada intento cueste.

Werkzeug, que llega con Flask, trae las dos partes:

```python
guardado = generate_password_hash("remo y mate a la tarde")
check_password_hash(guardado, "remo y mate a la tarde")   # True
check_password_hash(guardado, "otra cosa")                # False
```

Lo que devuelve la primera es un texto con el método, el salt y el resultado, separados por `$`. Se guarda entero. Como el salt cambia, comparar dos hashes con `==` no sirve: se usa la segunda función.

## El token también se guarda como hash

Un token que está en la base se puede copiar y usar hasta que venza. No hace falta adivinar nada. Por eso en la base queda su SHA-256, que es un hash rápido y sin salt, y no el token. Cuando llega un pedido, el servidor calcula el hash del token que vino y busca **ese** valor.

¿Por qué acá alcanza con SHA-256, que es rápido, y con la contraseña no? Porque el token no lo eligió nadie. `secrets.token_urlsafe()` usa hoy 32 bytes al azar, y no hay una lista de tokens conocidos para probar.

| | Contraseña | Token de sesión |
| --- | --- | --- |
| Quién la elige | Una persona | El servidor, al azar |
| Se puede adivinar probando una lista | Muchas veces, sí | No en la práctica |
| Qué se guarda | Hash lento y con salt | SHA-256 |
| Cómo se busca | Por la cuenta, y después se comprueba | Por el hash |

Esto protege una sola cosa: que alguien **lea** la base. Si alguien copia la cookie de tu computadora, o puede escribir en la base, este hash no lo frena.

## Una fila, tres preguntas

En la tabla del club cada sesión es una fila: `hash_token`, `persona_id` y `vence_en`. Para saber quién pide hay que contestar tres cosas: ¿vino un token?, ¿hay una fila con su hash?, ¿sigue vigente?

El vencimiento se controla **en el servidor**. La cookie puede llevar su propia duración, pero esa se la pide al navegador, y quien manda el pedido puede no hacerle caso.

La hora se guarda en UTC y siempre con la misma forma, `2027-04-05 13:30:00`. Así, comparar los textos es comparar las fechas.

## Para completar

Caso ficticio: la misma pregunta, en un taller de encuadernación. `conexion()` da la conexión de este pedido, `hash_de(token)` calcula el SHA-256 y `ahora()` devuelve la hora UTC con esa forma. Pensá qué va en cada `…` y por qué. La primera razón está escrita.

```python
def quien(token):
    if token is None:
        return None
    return conexion().execute(
        "SELECT s.nombre FROM sesiones AS x JOIN socias AS s ON s.id = x.socia_id"
        " WHERE x.hash_token = … AND x.vence_en … ?",
        (…, ahora()),
    ).fetchone()
```

1. En el primer hueco va `?`, porque el token lo mandó alguien de afuera y no tiene que ser parte del texto de la consulta.
2. En el segundo va … porque una sesión vale mientras su vencimiento …
3. En el tercero va … y no el token solo, porque en la base …

> **Fuente:** por qué se guarda un hash lento y con salt, adaptado de «Introduction» y «Salting», en [Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html); que en la base queda el hash del token, qué protege y qué no, de «Server-Side Session Token Storage», y que el vencimiento se controla en el servidor, de «Automatic Session Expiration», en [Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html). Las dos son de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Las funciones, de «Security Helpers», en [Utilities](https://werkzeug.palletsprojects.com/en/stable/utils/), de Pallets, [BSD-3-Clause](https://github.com/pallets/werkzeug/blob/main/LICENSE.txt). Cambios: traducción, resumen, tabla y casos propios. Que 32 bytes alcanzan, de la [documentación de secrets](https://docs.python.org/es/3/library/secrets.html), que solo se enlaza; que hoy es el valor por defecto se comprobó en el laboratorio.
