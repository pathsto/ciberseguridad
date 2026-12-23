# Reglas en el servidor, y lo que no arreglan

## Leer, comprobar y recién después usar

Una función de validación sigue siempre el mismo orden:

1. **Leer** cada dato, sabiendo que puede faltar.
2. **Convertirlo**, si no es un texto. La conversión puede fallar, y hay que atender esa falla.
3. **Comprobar** que esté permitido.
4. Si algo no cumple, **rechazar el envío entero** y decir qué corregir.
5. Guardar **el valor que se comprobó**, no el texto que llegó.

Este ejemplo es de otro formulario: alguien pide turno en el mostrador del taller, y dice en qué local y cuántas personas van. Falta una parte:

```python
LOCALES = {"centro", "puerto"}

def revisar_turno(datos):
    errores = []
    local = datos.get("local", "")
    if local not in LOCALES:
        errores.append("Elegí un local de la lista.")
    try:
        personas = int(datos.get("personas", ""))
    except ValueError:
        errores.append("Escribí cuántas personas van.")
    else:
        if ____:
            errores.append("Pueden ir entre 1 y 4 personas.")
    if errores:
        return None, errores
    return {"local": local, "personas": personas}, []
```

`int` convierte el texto en un número. Si no puede, lanza `ValueError`, y `except` lo atiende. `else` corre solo si la conversión salió bien: ahí recién hay un número para comparar. La función devuelve dos cosas, los valores comprobados y la lista de errores, y una de las dos viene vacía.

Fijate en el último paso. `int(" 3 ")` da `3`. Si guardaras `datos["personas"]`, guardarías `" 3 "`: un texto que nadie comprobó tal como quedó. Con las fechas pasa lo mismo. `date.fromisoformat("2027-03-15")` devuelve una fecha, y desde Python 3.11 también acepta `20270315`. Para guardar siempre la misma forma, se escribe de nuevo a partir de la fecha: `fecha.isoformat()`.

## Rechazar, no arreglar

Si el título tiene 300 caracteres, ¿conviene cortarlo en 80? La persona creería que se guardó lo que escribió. Es mejor rechazar, mostrar el motivo y devolverle el texto para que lo acorte. Sacar los espacios de las puntas es distinto: no cambia lo que quiso decir.

## Que siga entrando lo que tiene que entrar

Una aplicación que rechaza todo pasa cualquier prueba de rechazo. Por eso hacen falta pruebas de lo contrario: datos poco comunes y legítimos.

- `D'Ávila` lleva un apóstrofo y una tilde. Es un apellido.
- `No carga 🔋` lleva un emoji. Es un título.
- `Li` tiene dos letras. También es un apellido.

«Solo letras de la A a la Z» deja afuera a los dos primeros, y «por lo menos tres letras», al último. Ninguna de esas reglas arregla la causa de una falla: si una consulta pega el dato en el texto, hay que cambiar la consulta. En un texto libre alcanza con que no falte y que tenga un largo máximo. Si algún campo necesita una regla más estricta, tiene que salir de ese campo, no del miedo a un carácter.

## Lo que validar no arregla

`D'Ávila` cumple todas las reglas. Si después alguien arma una consulta pegando ese apellido en el medio, el apóstrofo corta el texto y la consulta se rompe. Otro texto permitido podría cambiarla. Es la **inyección** (*injection*): un dato que se lee como parte de una orden.

Con la página pasa algo parecido. `Cambiar <b>vidrio</b>` es un título válido. Pegado en el HTML, el navegador lee `<b>` como una etiqueta.

Prohibir el apóstrofo y el signo `<` dejaría afuera datos buenos y no cubriría lo demás. Las dos defensas contestan preguntas distintas:

| Pregunta | Dónde se contesta | Con qué |
| --- | --- | --- |
| ¿Este dato sirve para lo que hacemos? | Al recibirlo | Lista, rango, largo, obligatorio |
| ¿Se puede leer como una orden? | En cada lugar donde se usa | Parámetros en la consulta, escape en la página |

El segundo renglón depende de dónde cae el dato, y al recibirlo no se sabe: el mismo apellido puede terminar en una consulta, en una página y en un archivo.

Validar tampoco decide **quién** puede hacer algo. Que `7` sea un número de reparación correcto no dice que esa reparación sea tuya.

## Decidí vos

El taller quiere que cada cliente pueda dejar un teléfono para avisarle. Antes del chequeo, pensá qué regla le pondrías, qué dato legítimo podría dejar afuera y qué prueba lo mostraría.

## Para llevarte

- Los límites de la página los aplica el navegador de la otra persona. Cada uno se repite en el servidor.
- Lo que el servidor ya sabe, como un costo, no se toma del envío.
- La prueba va antes del arreglo: tiene que fallar por el motivo que esperabas. Un control muestra que los pedidos llegan.
- Validar no reemplaza los parámetros ni el escape. Un dato correcto también puede romper una consulta mal hecha.

> **Fuente:** convertir antes de comprobar, usar el valor comprobado, rechazar con un error claro, no bloquear apóstrofos y que validar no reemplaza los parámetros, el escape ni los permisos, adaptados de [Input Validation Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen, traducción y ejemplos propios. Qué textos acepta `date.fromisoformat` en cada versión, de la documentación de [datetime](https://docs.python.org/es/3/library/datetime.html), de Python Software Foundation; solo se enlaza. El caso y los programas son propios.
