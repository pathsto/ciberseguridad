# Qué se anota y qué no

## Un renglón que alcance

Un renglón del registro sirve si alguien que no estaba puede reconstruir qué pasó. La hoja de OWASP sobre registros lo resume en cuatro preguntas: cuándo, dónde, quién y qué. En la biblioteca:

```json
{"hora": "2026-09-01T14:20:07.112+00:00", "nivel": "ERROR", "suceso": "falla", "caso": "1f0c9a2e", "metodo": "POST", "ruta": "/prestamos/48/renovar", "cuenta": "rocio", "error": "Traceback (most recent call last):\n […]"}
```

- **`hora`** va con la fecha y la zona: `+00:00` es la hora universal (UTC).
- **`nivel`** dice qué tan grave es. `INFO` cuenta algo normal, como un préstamo guardado. `ERROR`, que algo no se pudo hacer. Son de `logging`, el módulo de Python para registros.
- **`error`** es el **traceback**: por qué funciones pasó el programa hasta frenarse. La última línea dice qué error fue.

Cada suceso es un objeto JSON en **un solo renglón**. Los saltos de línea del traceback quedan escritos como `\n`. Eso importa por otra razón: si un dato que mandó alguien trae un salto de línea, tampoco puede fabricar un renglón falso.

No se anotan solo las fallas. «Préstamo guardado: el 48» no es un error, y es lo que vas a buscar el día que alguien pregunte si se guardó.

## Lo que no va

Cuando algo falla, la tentación es guardar todo «por las dudas»: el pedido entero, con sus cabeceras y su formulario. Ahí viajan cosas que abren puertas:

| Está en… | Es… | Quien lo lea en el registro puede… |
| --- | --- | --- |
| La cabecera `Cookie` | Lo que prueba que ya entraste | Usar tu sesión mientras dure |
| La cabecera `Authorization` | El token de un programa | Pedir como si fuera ese programa |
| El formulario de entrada | La contraseña | Entrar, y probarla en otros sitios |

El registro lo suele leer más gente que la base, se copia para pedir ayuda y se guarda mucho tiempo. OWASP pone en su lista de lo que no se anota directamente las contraseñas, los tokens y los identificadores de sesión. También los valores sensibles que van en la dirección, después del `?`.

Hay dos maneras de cumplirlo. Una es **anotar todo y tachar** lo secreto. La otra es **elegir** qué campos van. Con la primera, una cabecera nueva entra hasta que alguien se acuerda de tacharla. Con la segunda, queda afuera hasta que alguien decide sumarla.

Dos detalles que se escapan:

- **El propio error puede traer datos.** `time data '3/9' does not match…` muestra lo que había en la base. Si un programa arma sus mensajes con una contraseña adentro, el traceback la lleva al registro.
- **Corregir el código no limpia el archivo.** Lo que ya se escribió sigue ahí, y en sus copias. Hay que borrarlo, y cambiar las contraseñas y los tokens que quedaron a la vista.

## Para completar

Caso ficticio: una cochera guarda los ingresos de los autos. Pensá qué va en cada `…` y por qué. La primera razón está escrita.

```python
def anotar(suceso, error=None, **datos):
    persona = g.get("persona")
    campos = {"metodo": request.method, "ruta": …, "cuenta": …, **datos}
    registro.log(…, suceso, exc_info=error, extra={"datos": campos})
```

`g` es un lugar que Flask prepara para cada pedido; la aplicación deja ahí a la persona que entró. `exc_info=error` le pasa a `logging` la excepción, y de ahí sale el traceback.

1. En `ruta` va `request.path`, que trae la dirección sin lo que sigue al `?`. Ahí podría viajar un dato sensible.
2. En `cuenta` va … y hay que prever que `persona` sea `None`, porque el programa puede frenarse …
3. En el nivel va … si hay un error, y … si no, porque …

> **Fuente:** las cuatro preguntas y lo que no se anota, adaptados de «Event attributes», «Data to exclude» y «Event collection», en [Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción, resumen y ejemplos propios. Los niveles, de la [guía de logging](https://docs.python.org/es/3/howto/logging.html), de Python Software Foundation; solo se enlaza. Los casos son inventados.
