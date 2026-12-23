# Esconder un botón no cierra una ruta

## Dos preguntas distintas

Caso ficticio, el mismo de toda la clase. Un taller de reparaciones tiene una aplicación con tres **roles**. Un rol es un nombre para lo que alguien hace en el taller, y los permisos se dan al rol:

- **cliente**: trae cosas para arreglar. Alma y Bruno son clientes.
- **tecnico**: repara. Es el rol de Tere.
- **coordinacion**: reparte el trabajo y mira los costos. Es el rol de Cora.

Cuando llega un pedido, el servidor se tiene que hacer dos preguntas:

1. **¿Este rol puede hacer esto?** Un cliente no asigna reparaciones, ni las suyas. Es el permiso sobre una **función**.
2. **¿Puede hacerlo con este dato?** Un cliente puede editar reparaciones, pero no la de otra persona. Es el permiso sobre un **dato**.

Una no contesta la otra. Bruno tiene permiso para editar reparaciones y no lo tiene para editar la de Alma. Alma es dueña de la suya y no puede asignarla.

En esta clase se arregla la primera pregunta, y al final se le suma una tercera: en qué campos. La segunda ya viene resuelta en el código, y tiene que seguir funcionando cuando termines.

## El botón que no está

La página de una reparación muestra el botón «Asignar» solo a quien coordina:

```html
{% if session.rol == "coordinacion" %}
<form method="post" action="/reparaciones/{{ r.numero }}/asignar">
  <input name="tecnico" required>
  <button>Asignar</button>
</form>
{% endif %}
```

Alma abre su reparación y no ve el botón. Parece que no puede asignar.

El botón arma un pedido: un `POST` a `/reparaciones/1/asignar` con un número en `tecnico`. Ese pedido lo puede mandar cualquier programa, también uno que nunca abrió la página. Y la dirección no es un secreto: la conoce quien coordinó alguna vez, y está en el historial y en el código.

**Un botón ayuda a no equivocarse. La puerta es la ruta.** En Flask, la herramienta con la que está escrita la aplicación, una ruta es una dirección con su método, unida a la función que contesta. La pregunta se tiene que hacer ahí, en el servidor, cada vez que llega un pedido.

## Escribir quién puede qué, antes de mirar el código

Para saber si una ruta está mal hay que saber primero qué estaría bien. Eso no lo dice el código: lo dice el taller. Se escribe en una **matriz de permisos**, con una fila por ruta y una columna por cada clase de persona. Quien no entró con una cuenta también es una columna.

Este es un caso resuelto, con dos frases del taller:

> Los costos los mira solo quien coordina. Cualquiera, aunque no haya entrado, puede preguntar si la aplicación está en marcha.

| Ruta | sin entrar | cliente | técnico | coordinación |
| --- | --- | --- | --- | --- |
| ver los costos | no | no | no | **sí** |
| preguntar si está en marcha | **sí** | **sí** | **sí** | **sí** |

1. **«Solo quien coordina»** da un sí y tres no. Los tres no también se escriben: son los que nadie se acuerda de probar.
2. **«Aunque no haya entrado»** da cuatro sí. Es una ruta **pública**, y queda dicho a propósito.
3. **Lo que ninguna frase nombra** va con «no» hasta que alguien del taller decida. Esa regla se llama **negar por defecto** (*deny by default*).

Las celdas con «no» son las que muestran una falla. Las celdas con «sí» también se prueban: una aplicación que rechaza todo tendría bien todos los «no», y nadie podría trabajar.

## Leer una celda en la respuesta

Cada celda se comprueba con un pedido. La respuesta trae un código:

| Código | Qué dice |
| --- | --- |
| Menos de 400, como `200` o `201` | Pasó |
| `401` | No se sabe quién pide: falta entrar |
| `403` | Se sabe quién pide, y no tiene permiso |
| `404` | No existe, o no se quiere decir que existe |

El `404` pide cuidado. Si Bruno pide la reparación de Alma y recibe `404`, eso contesta la pregunta sobre el **dato**. Para probar la función hay que usar un dato que esa persona sí puede usar: Alma con la suya. Si no, un rechazo por el dato se confunde con un rechazo por el rol, y la celda queda sin probar.

> **Fuente:** que cada pedido se comprueba venga de donde venga, y que un permiso se justifica en lugar de darse por hecho, adaptados de «Validate the Permissions on Every Request» y «Deny by Default» en [Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Que un control que vive en la página se puede saltear, de [A01:2025 Broken Access Control](https://top10.owasp.org/2025/A01_2025-Broken_Access_Control/), de OWASP Top 10, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/deed.es). Cambios: resumen, traducción y ejemplos propios. El caso y el código son propios.
