# Quién, qué y sobre cuál

## Una pregunta con tres partes

Caso ficticio. Una sala de ensayo tiene una aplicación para sus reservas. Cada banda pide horarios y ve los suyos. Quien atiende la sala ve todas las reservas y las confirma. Hay una cuenta más, de alguien que arregla equipos, que todavía no usa nada.

Dos cosas distintas pasan cuando llega un pedido. Primero, el servidor reconoce **quién** lo manda. En una aplicación con sesiones, el navegador guarda un dato en una **cookie** al entrar y lo manda en cada pedido; el servidor lo busca y encuentra la cuenta. Eso ya está resuelto acá.

Después hay que decidir **si puede**. Esa pregunta tiene tres partes:

- **quién** es: una cuenta, con su rol;
- **qué** quiere hacer: ver, confirmar, pedir;
- **sobre cuál** dato: la reserva 40, que es de una banda y no de otra.

Si falta la tercera, la respuesta sale mal. «Las bandas pueden ver reservas» es cierto y no alcanza: con esa regla, cada banda ve las de todas.

## La tabla, antes que el código

La tabla dice lo mismo que las reglas, sin dejar huecos:

| Rol | Pedir | Ver una propia | Ver una ajena | Confirmar |
| --- | --- | --- | --- | --- |
| `banda` | sí | sí | no | no |
| `sala` | no | sí | sí | sí |
| `equipos` | no | no | no | no |

Escribirla obliga a contestar lo que nadie dijo. ¿Quien atiende puede pedir una reserva? Las reglas no lo dicen, así que va un **no**. Si hace falta, alguien lo decide y se cambia. Al revés es peor: un permiso que nadie decidió no avisa.

## La función

```python
def puede(persona, accion, reserva=None):
    if persona is None:
        return False
    if persona["rol"] == "sala":
        return accion in ("ver", "confirmar")
    if persona["rol"] == "banda":
        if accion == "pedir":
            return True
        if accion == "ver" and reserva is not None:
            return reserva["pedida_por"] == persona["id"]
    return False
```

- **Recibe las tres partes.** `reserva=None` quiere decir que se puede llamar sin una reserva, porque pedir un horario nuevo no es sobre ninguna.
- **`persona is None`** es alguien que no entró.
- **`reserva["pedida_por"] == persona["id"]`** compara de quién es la reserva con quién pide. Los dos datos salen de la base y de la sesión, no de algo que mandó el navegador.
- **El último `return False`** contesta por todo lo que no está escrito: el rol `equipos`, una acción nueva, un rol que se invente mañana.

Ese último renglón es la idea central. Se llama **negar por defecto** (*deny by default*): lo que no está previsto, no se puede. La versión contraria prohíbe casos y termina en `return True`. Las dos pueden contestar igual hoy. La diferencia aparece con el primer caso que nadie pensó.

Tener una sola función también importa. Si cada página repite su propia condición, un cambio de regla hay que hacerlo en todas, y alguna queda vieja.

> **Fuente:** negar lo no previsto y poder justificar cada permiso, adaptado de «Deny by Default»; preguntar por el dato concreto y no solo por el tipo de dato, de «Ensure Lookup IDs are Not Accessible Even When Guessed or Cannot Be Tampered With», en la [Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción, resumen y ejemplo propio. El caso y el código son propios, y la función se corrió en la prueba del laboratorio.
