# Dos lectores para una misma falla

## Lo que necesita cada quien

Caso ficticio. Una biblioteca popular deja renovar libros desde una página. Un martes, Rocío aprieta «Renovar» y ve esto:

```text
ValueError: time data '3/9' does not match format '%d/%m/%Y'
  File "/srv/biblioteca/prestamos.py", line 48, in renovar
```

No sabe si renovó. Llama, y quien atiende le pide que lea la pantalla en voz alta.

Una **excepción** es la señal con la que Python avisa que no puede seguir. Si nadie la atiende, el pedido termina ahí. De esa falla hay dos lectores, y cada uno necesita otra cosa:

| Quién lee | Qué necesita | Dónde lo encuentra |
| --- | --- | --- |
| La persona que usa la página | Saber que algo falló, qué puede hacer ahora y qué dato pasar si pide ayuda | En la página |
| Quien mantiene la aplicación | Cuándo, en qué dirección, con qué cuenta y cuál fue el error, completo | En el **registro** (*log*), un archivo donde el programa anota lo que pasa |

Mostrarle a Rocío el error no la ayuda, y además cuenta cómo está hecho el programa a cualquiera que lo provoque. Mostrarle solo «Error» deja a la otra persona sin nada para buscar. Lo que une las dos partes es un **número de caso**: el mismo en la página y en el registro.

## La biblioteca, resuelta

El servidor usa **Flask**, una biblioteca de Python que recibe un pedido HTTP y llama a la función que le corresponde. Si esa función se frena, Flask contesta 500, el código que dice que falló el servidor. Con `errorhandler` se puede elegir qué hacer en ese momento:

```python
@app.errorhandler(InternalServerError)
def contestar_falla(error):
    caso = secrets.token_hex(4)
    anotar("falla", error=error.original_exception or error, caso=caso)
    return render_template("falla.html", caso=caso), 500
```

- **`InternalServerError`** es el nombre que le da Flask al 500. Esta función atiende lo que nadie más atendió. Un 404 o un 422 siguen su camino, porque ahí el programa no falló: contestó lo que tenía que contestar.
- **`secrets.token_hex(4)`** arma ocho caracteres al azar, como `1f0c9a2e`. Se pueden dictar por teléfono y no dicen cuántas fallas hubo antes.
- **`error.original_exception`** es la excepción que frenó el programa. Flask la envuelve en el 500, y acá se la recupera. Puede no haber ninguna, si alguien contestó 500 a propósito; por eso el `or error`.
- **`anotar`** es una función de la biblioteca, que escribe un renglón en el registro. La ves en la próxima lectura.
- **`, 500`** mantiene el código. Sin ese número saldría un 200, y un programa que hizo el pedido creería que anduvo bien.

## Qué dice el mensaje

«Algo falló. No se renovó ningún libro.» Suena bien, pero ¿cómo lo sabe la página? El programa pudo frenarse antes de guardar o después. `contestar_falla` no tiene ese dato. Un mensaje honesto dice lo que se sabe y qué hacer con eso:

> No pudimos terminar lo que pediste. Antes de repetirlo, mirá en «Mis préstamos» si ya figura. Si vuelve a pasar, avisanos con este número: 1f0c9a2e.

## Con el modo debug, otra cosa

El **modo debug** de Flask muestra en el navegador el error con partes del código, para quien está programando. Mientras está activo, Flask no usa la función que atiende el 500. En una aplicación que usa otra gente va apagado.

> **Fuente:** el pase de la excepción original y el modo debug, adaptados de «Unhandled Exceptions», en [Handling Application Errors](https://flask.palletsprojects.com/en/stable/errorhandling/), de Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt). Cambios: traducción, resumen y ejemplo propio. El caso es inventado.
