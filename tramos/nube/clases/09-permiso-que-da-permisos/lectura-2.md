# Seguir las flechas hasta el final (7 min)

Una flecha sola no es un problema. Que un programa pueda tomar un rol suele ser justo lo que se decidió. Lo que importa es **adónde termina el camino**, y un camino puede tener varias flechas que alguien aprobó por separado.

## Cómo se recorre

Hace falta un orden, para no dar vueltas ni olvidarse de nadie. Se llevan dos listas:

- **Alcanzadas:** las identidades a las que ya llegaste, con los pasos.
- **Pendientes:** las alcanzadas cuyas flechas todavía no miraste.

Se empieza con una sola identidad en las dos. Después se repite: sacar una de pendientes, mirar sus flechas y, por cada identidad que **no** esté entre las alcanzadas, sumarla a las dos. Se termina cuando no quedan pendientes. Entonces, por cada alcanzada, se mira qué datos lee.

## Un caso resuelto

**Caso ficticio.** Un circo tiene estas flechas. Solo `role/liquidaciones` lee los sueldos.

- `role/afiches` --maquina--> `role/funciones`
- `role/funciones` --tomar--> `role/liquidaciones`
- `role/liquidaciones` --tomar--> `role/funciones`
- `user/mila` --clave--> `user/pantalla`

Desde `role/afiches`, el programa que arma los carteles:

| Saco | Sus flechas | Alcanzadas | Pendientes |
| --- | --- | --- | --- |
| `afiches` | `funciones` | `afiches`, `funciones` | `funciones` |
| `funciones` | `liquidaciones` | y `liquidaciones` | `liquidaciones` |
| `liquidaciones` | `funciones`, que ya está | las mismas | ninguna |

Llega a los sueldos en dos pasos. Nadie se lo dio: alguien le dejó crear la máquina de las funciones, y otra persona le dio a esa máquina el rol de liquidaciones. En la tercera fila hay una vuelta. Si volvieras a sumar `funciones`, no terminarías nunca.

## El paso que no lleva a una identidad

**Escribir** es distinto. No te hace actuar como otra: cambia lo que una identidad puede. Sirve para subir solo si esa identidad **ya la usás**, porque sos vos o porque llegaste a ella. Entonces el camino termina en **cualquier permiso**.

Si escribís los permisos de una identidad que no podés usar, le das poder a ella y no a vos. Este recorrido no lo cuenta. Tampoco es inofensivo: dos personas de acuerdo podrían aprovecharlo, o quien usa esa identidad podría encontrarse con permisos que nadie decidió. Se anota aparte.

## Un caso para completar

En el mismo circo aparecen dos líneas:

- `user/ivo` puede tomar `role/taquilla`.
- `role/taquilla` permite `iam:PutRolePolicy` sobre `role/taquilla` y `role/funciones`.

| Pregunta | Respuesta |
| --- | --- |
| ¿A quién llega Ivo? | A `role/taquilla`, con **tomar** |
| ¿Puede escribir los permisos de alguien que ya usa? | … porque … |
| ¿Y si la línea nombrara solo a `role/funciones`? | … porque … |

Completá las dos en tu hoja antes de seguir.

Para comparar: en la segunda, sí, porque usando `role/taquilla` escribe los permisos de `role/taquilla`; llega a cualquier permiso. En la tercera, no con este recorrido, porque Ivo no llega a `role/funciones`. Le daría permisos a un rol que usa otro.

> **Fuente:** que alguien sin acceso a una cuenta con más permisos puede cambiar una política para dárselo, adaptado de «Protect against privilege-escalation threats», en [Best practices for using service accounts securely](https://docs.cloud.google.com/iam/docs/best-practices-service-accounts), de Google Cloud, en inglés, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: paráfrasis. El recorrido, las tablas y el circo son propios.
