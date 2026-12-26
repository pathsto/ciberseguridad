# Que no arranque

## Un error al arrancar es barato

Falta un dato de la configuración. El programa puede hacer tres cosas:

| Qué hace | Quién se entera, y cuándo |
| --- | --- |
| No arranca y dice qué falta | Quien lo instala, en el momento |
| Arranca y falla en el primer pedido que lo necesita | Quien abre la página, quizás otro día |
| Arranca con un valor por defecto que no era el que se quería | Quizás nadie |

La tercera parece la más amable y es la más cara. Pero un valor por defecto no es siempre malo. Para decidir, preguntá: **si el valor por defecto no es el que hacía falta, ¿alguien se da cuenta?**

En el club, prestar por 15 días en lugar de 20 se nota y se corrige. Con la base es distinto. Si falta la ruta y el programa crea y usa una base cualquiera, la página anda, muestra una lista vacía y acepta préstamos que quedan en otro archivo. Por eso los días pueden faltar y la base no.

Un valor mal escrito merece el mismo trato que uno que falta. `ocho` en lugar de un puerto tiene que frenar el arranque y nombrar la variable.

## La ruta que depende de dónde estás parado

`telescopios.db`, sin carpeta, es una **ruta relativa**: se busca en la carpeta desde la que se corre el programa. El mismo valor abre un archivo u otro según dónde esté parada la terminal. Una **ruta completa**, como `/srv/club/telescopios.db`, nombra siempre el mismo. En Python, `Path(texto).is_absolute()` dice si es completa.

## Leer un valor no es usarlo

Caso ficticio. El club suma `CLUB_DIAS_DE_PRESTAMO` a `leer`, con sus controles. La configuración dice 20. La página sigue prestando por 15, porque la función que anota el préstamo tiene un `15` escrito desde el primer día.

Mirar el diccionario no alcanza. Hay que mirar **el efecto**: pedir un telescopio y leer la fecha de devolución.

En la práctica, un efecto que vas a mirar es una **cookie**: un dato que el servidor manda en la cabecera `Set-Cookie` y que el navegador devuelve en cada pedido. La aplicación la usa para reconocer a quien ya entró. Si lleva el atributo `Secure`, el navegador la manda solo por HTTPS, la conexión cifrada. Conviene cuando hay HTTPS. En tu máquina no hay, y ahí los navegadores no coinciden: según MDN, hay una excepción para `localhost`, y Safari no la tiene. Con `Secure` prendido, puede que entres en un navegador y en otro no.

Por eso es configuración. Y para comprobarla sin depender del navegador, Flask trae un **cliente de prueba**: le hace pedidos a la aplicación sin levantar un servidor.

```python
cliente = app.test_client()
respuesta = cliente.post("/entrar", data={"usuario": "…", "clave": "…"})
print(respuesta.headers["Set-Cookie"])
```

Hay que probar **los dos valores**. Una prueba que solo mira que `Secure` esté cuando se pide también pasa si el programa lo pone siempre.

## Para completar

Caso ficticio: una sala de ensayo avisa por correo cada reserva, y en la computadora de pruebas no quiere mandar nada. Pensá qué va en cada `…` y por qué. La primera razón está escrita.

```python
def si_o_no(entorno, nombre):
    texto = entorno.get(nombre, "")
    if texto not in (…):
        sys.exit(f"{nombre} tiene que ser true o false.")
    return texto == …
```

1. En el primer hueco van `"true", "false"`, porque son los dos únicos textos que se aceptan: si falta la variable, `texto` es `""` y también frena.
2. En el segundo va …, porque la función tiene que devolver …
3. Con `return bool(texto)`, `SALA_AVISOS=false` haría que …

> **Fuente:** las opciones de cookies y el prefijo, de [Configuration Handling](https://flask.palletsprojects.com/en/stable/config/), y el cliente de prueba, de [Testing Flask Applications](https://flask.palletsprojects.com/en/stable/testing/), de Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt). `Secure`, `localhost` y Safari, de «Block access to your cookies», en [Using HTTP cookies](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Cookies), de colaboradores de MDN, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es); la edición en español no nombra esa excepción. Cambios: traducción, resumen y ejemplos propios. Los casos son propios.
