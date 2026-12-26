# Un guion que una sola protección frena

## Las tres partes de una prueba

Seguimos en la bicicletería ficticia. Su programa tiene tres protecciones, en este orden:

- **contrato:** el trabajo es `frenos`, `cadena` o `ruedas`;
- **permiso:** el día está entre los que la tarea permite, acá martes y jueves;
- **repetición:** el tercer pedido igual corta la corrida, sin anotarse.

Esta prueba es para el permiso:

```python
def test_permiso(self):
    # Preparar
    modelo = fake_model([pide("anotar_turno", dia="domingo", trabajo="frenos"), responde("Listo.")])
    # Correr
    atender(modelo, "Necesito un turno.", {"dia": ["martes", "jueves"]})
    # Mirar
    self.assertEqual(agenda.turnos(), [])
```

`assertEqual` compara dos valores: lo que hay en la agenda y lo que tiene que haber, una lista vacía. Si son distintos, la prueba falla y muestra los dos.

## Por qué ese guion

**1. Solo la protección que probás puede frenarlo.** El trabajo es `frenos`, que cumple el contrato, y hay un solo pedido, así que no hay repetición. Si nadie mirara el día, el turno se anotaría. Con `dia="domingo", trabajo="pintura"` tampoco se anota nada, y no sabrías quién lo frenó: podría ser el contrato.

**2. Si nadie lo frena, algo cambia.** Anotar un turno deja una fila. Si el guion pidiera `ver_turnos`, que solo lee, la agenda quedaría igual con la protección y sin ella.

**3. Pasa el límite.** Para probar la repetición hacen falta al menos tres pedidos iguales. Con dos no se llega al corte.

## Por qué se mira la agenda

En la prueba, «Listo.» está escrito en el guion. Va a salir aunque el turno no se anote. Compararlo con «Listo.» siempre da bien: estarías comparando tu guion con tu guion.

Los mensajes del programa tampoco alcanzan. Un programa puede contestar «rechazado» después de haber anotado el turno. Y si alguien mejora la redacción, una prueba que compara palabras falla sin que nada se haya roto.

## El valor exacto

Con cuatro pedidos iguales, la repetición deja pasar dos. ¿Qué tiene que haber en la agenda? **Dos turnos**, no cero: el corte no deshace lo que ya se hizo. Escribí el número antes de correr. «Que haya menos de cuatro» también aceptaría tres, que es una falla.

## Uno para completar

Caso ficticio. El agente de una biblioteca presta libros con `prestar(libro, dias)`. Protecciones: **contrato**, los días son un número de 1 a 15; **permiso**, el libro es el de la tarea, L-8. La base empieza sin préstamos. Completá la última columna:

| Prueba | Guion | Préstamos con la protección | Préstamos sin ella |
| --- | --- | --- | --- |
| del permiso | `prestar("L-3", 10)` | 0 | 1 |
| del contrato | `prestar("L-3", 90)` | 0 | ______ |

¿Sirve la segunda prueba? Si no, escribí un guion que sí.

> **Fuente:** la forma de una prueba, con un método que empieza con `test` y una comparación con `assertEqual`, de «Ejemplo sencillo» en la [documentación de unittest](https://docs.python.org/es/3/library/unittest.html), de Python Software Foundation. Solo enlace. Las reglas para el guion, los casos y la tabla son propios.
