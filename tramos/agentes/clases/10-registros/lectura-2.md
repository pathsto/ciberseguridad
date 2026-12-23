# Lo que no tiene que quedar escrito

## Un registro se lee mucho

Un registro se guarda bastante tiempo, se copia y lo abren personas que no estaban en la conversación. Si adentro hay una contraseña, la tiene toda esa gente.

La guía de OWASP pone en la lista de lo que normalmente no va directo a un registro las contraseñas, los tokens de acceso (códigos que hacen de llave), los datos de tarjetas y los datos personales sensibles, entre otros. Sobre algunos más, como un nombre o un teléfono, dice que quizás haya que tratarlos de una manera especial antes de anotarlos. Propone sacarlos, taparlos o cifrarlos, entre otras opciones.

## Un caso resuelto

En la mesa de ayuda, el modelo pide este aviso:

```python
{"area": "Administración", "texto": "Vamos a actualizar E-2. PIN provisorio: 4071."}
```

El `area` sirve para reconstruir la corrida y no es reservada. El `texto` lo redacta el modelo y puede traer cualquier cosa; hoy trae un PIN. Al registro va esto:

```python
{"area": "Administración", "texto": "[tapado]"}
```

- **El nombre del campo queda.** Se sabe que hubo un texto.
- **Se tapa una copia.** La herramienta recibe el original: si no, Administración recibiría un aviso que dice «[tapado]».

Tiene un costo. Con este registro se sabe que salió un aviso y para qué área, y no qué decía. Eso está en la tabla de avisos, que conviene que lean menos personas.

## ¿Qué lista escribir?

Hay dos maneras de decirle al programa qué tapar:

| | Lista de lo que se tapa | Lista de lo que se copia |
| --- | --- | --- |
| Ejemplo | `texto`, `contacto` | `equipo`, `area`, `accion`, `tarea` |
| Aparece un campo nuevo, `clave` | Se copia, hasta que alguien se dé cuenta | Se tapa, hasta que alguien lo sume |
| El error se nota porque | Alguien encuentra una clave en el registro | Falta un dato que hacía falta |

En la práctica usamos la segunda. Los dos olvidos son posibles, pero uno se arregla agregando un nombre, y el otro deja una clave en archivos que ya se copiaron.

La lista mira el **nombre** del campo, no lo que hay adentro. Si el modelo escribe un PIN en `accion`, que está permitido, el PIN queda anotado. Para eso ayuda que cada campo acepte pocos valores.

Por la misma razón, el registro no copia el pedido de la persona ni el mensaje final: son texto libre. Se guardan aparte, con la conversación.

## Un caso para completar

Caso ficticio. El agente de un albergue de viajeros le abre a cada huésped su casillero. La herramienta es `abrir_casillero(numero, codigo)` y devuelve `{"abierto": true, "huesped": "..."}`. Completá las dos últimas filas:

| Campo | ¿Se copia? | Por qué |
| --- | --- | --- |
| `numero` | Sí | Dice cuál se abrió, y solo no alcanza para abrirlo |
| `abierto` | Sí | Es el resultado |
| `codigo` | ______ | ______ |
| `huesped` | ______ | ______ |

Escribí también qué no se va a poder contestar después con ese registro, y dónde habría que buscarlo.

> **Fuente:** qué no va directo a un registro, qué puede necesitar un trato especial y las maneras de tratarlo adaptan «Data to exclude», de [Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html), de OWASP, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción parcial y resumen. La comparación de las dos listas y los casos son propios.
