# Un número que vuelve en cada pedido

## El servidor no recuerda

Caso ficticio. Un club de remo tiene una página con los turnos de los botes. Julia escribe su cuenta y su contraseña, y la página dice «Hola, Julia». Toca «Mis turnos». Ese es otro pedido HTTP, y el servidor lo recibe sin nada que lo una al anterior. ¿Cómo sabe que sigue siendo Julia?

HTTP no lo resuelve solo. Una salida mala sería mandar la contraseña en cada pedido. La habitual es otra: al entrar, el servidor inventa un valor, se lo da al navegador y anota de quién es. El navegador lo devuelve en cada pedido, y el servidor busca en su lista.

- El valor es el **token**.
- Lo que el servidor anotó es la **sesión**: de quién es ese token y hasta cuándo vale.
- La **cookie** es el sobre: un dato con nombre que el servidor manda y el navegador guarda y devuelve solo.

En el protocolo son dos cabeceras. El servidor contesta con la primera, y el navegador manda la segunda en los pedidos que siguen:

```text
Set-Cookie: turno=Zk3…; HttpOnly; Path=/; SameSite=Lax
Cookie: turno=Zk3…
```

## El token no dice nada

¿Y si la cookie dijera `cuenta=julia`? Cualquiera puede escribir esa cabecera con otro nombre: la manda el navegador, pero nadie obliga a usar un navegador. Tampoco sirve un número que sube de a uno, porque se adivina el del vecino.

El token tiene que salir al azar y ser largo. En Python, `secrets.token_urlsafe()` da un texto hecho para esto. El módulo `random` no: sirve para juegos y simulaciones, y lo que da se puede predecir. Quién es la persona queda del lado del servidor.

Así entra alguien en el club, resuelto. `comprobar` devuelve la persona, o `None` si la cuenta o la contraseña no coinciden:

```python
@app.post("/entrar")
def entrar():
    persona = comprobar(request.form.get("cuenta", ""), request.form.get("clave", ""))
    if persona is None:
        return render_template("entrar.html", error="No coinciden."), 422
    token = secrets.token_urlsafe()
    guardar_sesion(token, persona["id"])
    respuesta = redirect("/turnos", 303)
    respuesta.set_cookie("turno", token, httponly=True, samesite="Lax")
    return respuesta
```

- **El token se crea después de comprobar**, y uno nuevo cada vez. No se acepta uno que haya traído el navegador.
- **`redirect("/turnos", 303)`** dice «pedí esta otra dirección con GET». Así, recargar la página no manda otra vez la contraseña.
- **`set_cookie`** va sobre la respuesta: agrega la cabecera `Set-Cookie`.
- **422** es el código que esta aplicación usa cuando un formulario se lee bien y no cumple una regla. Es una elección; otras contestan 401 o 200.

## Lo que se le pide al navegador

| Atributo | Qué le pide | Qué no resuelve |
| --- | --- | --- |
| `HttpOnly` | No mostrarle la cookie al JavaScript de la página | El navegador la sigue mandando en cada pedido |
| `SameSite=Lax` | No mandarla en los formularios con POST que vienen de otro sitio. Sí al seguir un enlace | No es una defensa completa contra esos envíos |
| `Secure` | Mandarla solo por HTTPS | Quien puede leer el disco de esa computadora la ve igual |
| `Path=/` | Mandarla en todas las direcciones del sitio | No protege: solo dice dónde va |

Son pedidos al **navegador**. Un programa propio puede ignorarlos todos. Lo que decide si un token vale está siempre en el servidor.

`Secure` hace falta en cualquier aplicación que usen otras personas. En tu máquina, sin HTTPS, no todos los navegadores aceptan esa cookie: MDN avisa que Safari no hace la excepción para `localhost`. Por eso en la práctica queda anotado como pendiente.

> **Fuente:** qué es una cookie y qué limita cada atributo, adaptado de «Cookies Secure y HttpOnly» y «Cookies SameSite», en [HTTP cookies](https://developer.mozilla.org/es/docs/Web/HTTP/Guides/Cookies), y de «Block access to your cookies», en [Using HTTP cookies](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Cookies), de colaboradores de MDN, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es). Que el valor no tiene que decir nada y sale de un generador para secretos, adaptado de «Session ID Content» y «Session ID Entropy», en [Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción, resumen y caso propios. `secrets`, de la [documentación de Python](https://docs.python.org/es/3/library/secrets.html), que solo se enlaza.
