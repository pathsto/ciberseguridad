# Entera o nada, y sin contar de más

## El tercer paso falla

Cuando Tomás termina de cambiar una batería, el programa hace tres cambios en la base: marca la reparación como terminada, deja el comentario «Lista para retirar» y descuenta una batería del depósito. Después de cada uno llama a `con.commit()`, que guarda. `con` es la conexión con la base.

Hoy no quedan baterías. La base tiene una regla, nunca menos de cero, y rechaza el tercer cambio:

| Paso | ¿Quedó guardado? |
| --- | --- |
| Estado: terminada | Sí |
| Comentario: «Lista para retirar» | Sí |
| Una batería menos | No |

El cliente lee que puede pasar a buscar el teléfono, y a ese teléfono nadie le puso una batería. La regla del depósito funcionó. Lo que faltó es decirle a la base que los tres cambios son uno solo.

Eso es una **transacción**: un grupo de cambios que se guarda entero o no se guarda. En Python, con `sqlite3`, se puede escribir así:

```python
with con:
    con.execute("UPDATE ...")
    con.execute("INSERT ...")
```

Si el bloque termina bien, `with con:` hace el `commit`. Si adentro se lanza una excepción, hace el `rollback`, que deshace todos los cambios del grupo. **Después, la excepción sigue su camino:** alguien tiene que contestarle a Tomás.

Cambiar el orden de los pasos no arregla la causa. Con el depósito primero, este caso no deja nada a medias. Pero la base también puede fallar en el segundo paso o en el tercero, por otro motivo.

Una transacción deshace lo que pasó en la base. No deshace un correo que ya salió ni un renglón que ya se escribió en otro archivo.

## Dónde se anota que salió bien

Coordinación asigna una reparación a otra persona. Son dos cambios, y además el programa lo anota en el **registro**, el archivo donde queda qué pasó. Hay tres lugares posibles para esa anotación:

```python
def asignar(con, numero, tecnico, cuenta):
    # A
    with con:
        con.execute("UPDATE reparaciones SET tecnico_id = ? WHERE id = ?", (tecnico, numero))
        con.execute("INSERT INTO comentarios (reparacion_id, cuenta_id, texto) VALUES (?, ?, ?)",
                    (numero, cuenta["id"], "Cambió quién la repara."))
        # B
    # C
```

Pensá dónde iría un evento que dice `hecho`, y qué diría el registro en cada caso si falla el segundo cambio. El registro es otro archivo.

## Lo que se ve cuando algo falla

A Tomás le aparece una página como esta, recortada:

```text
Traceback (most recent call last):
  File "/home/taller/app/taller/trabajo.py", line 13, in terminar
    con.execute("UPDATE repuestos SET cantidad = cantidad - 1 WHERE tipo = ?", (tipo,))
sqlite3.IntegrityError: CHECK constraint failed: cantidad >= 0
```

Es un **traceback**: el camino que hizo el programa hasta fallar. Alguien lo puso en la página para encontrar rápido los problemas. A quien programa le sirve. A Tomás no le dice qué hacer. Y a cualquiera que pueda provocar una falla le cuenta cómo se llaman las tablas, qué consulta se corre y dónde están los archivos.

La información tiene dos destinos distintos:

| Quién | Qué necesita |
| --- | --- |
| La persona | Saber que no se pudo, y con qué volver a preguntar |
| Quien mantiene el programa | Qué falló, dónde y durante qué pedido |

Los une una **referencia**: un código al azar que aparece en la página y en el registro. Con «7c1e09b2d4f6» se encuentra el evento, y ese código no dice nada del programa. Tampoco da permisos: para leer el registro hay que poder entrar al registro.

Un mensaje previsto puede ser más claro. «Ya estaba terminada» le sirve a Tomás y no muestra nada interno. El mensaje general es para lo que nadie esperaba.

## Un solo lugar

Flask, la herramienta con la que está hecha la aplicación, permite escribir una función para todo lo que nadie atrapó. Se marca con `@app.errorhandler(Exception)`. Así, una página nueva queda cubierta aunque quien la escriba no se acuerde de los errores.

Hay un detalle. En Flask, un 403 o un 404 también viajan como excepciones, del tipo `HTTPException`. Esas ya son una respuesta: la función las devuelve como están.

Y una advertencia: el **modo debug** de Flask abre una página desde la que se puede ejecutar código. Es para la máquina de quien programa, nunca para una aplicación que usan otras personas.

> **Fuente:** deshacer la operación entera, atrapar lo que nadie previó y hacerlo siempre en el mismo lugar, adaptados de «How to prevent» en [A10:2025 Mishandling of Exceptional Conditions](https://top10.owasp.org/2025/A10_2025-Mishandling_of_Exceptional_Conditions/), de OWASP Top 10, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/deed.es). El mensaje general sin consultas ni rutas, del requisito 16.5.1 de [ASVS 5.0](https://github.com/OWASP/ASVS/blob/master/5.0/en/0x25-V16-Security-Logging-and-Error-Handling.md), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen, traducción y ejemplos propios. Qué hace `with con:`, de la [documentación de sqlite3](https://docs.python.org/es/3/library/sqlite3.html#how-to-use-the-connection-context-manager), de Python Software Foundation. `errorhandler` y `HTTPException`, de [Handling Application Errors](https://flask.palletsprojects.com/en/stable/errorhandling/), y el modo debug, de [Debugging Application Errors](https://flask.palletsprojects.com/en/stable/debugging/), las dos de Pallets; solo se enlazan. El caso y los programas son propios.
