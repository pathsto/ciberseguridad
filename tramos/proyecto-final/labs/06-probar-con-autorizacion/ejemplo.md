# Una sesión copiada sigue abierta después de «Salir»

Es el hallazgo de `test_sesion_despues_de_salir`, la quinta prueba, ya escrito. Sale de la versión inicial, con el número 27.

## 1. Condición

Quien tiene la cookie de otra persona la puede seguir usando después de que esa persona aprieta «Salir». Hace falta tener la cookie. La prueba no muestra ninguna manera de conseguirla: la copia de su propio navegador.

## 2. Evidencia

Desde `proyecto`, con `LAB` apuntando a la carpeta del laboratorio de la etapa 6:

    python3 "$LAB/ronda.py" inicial --pruebas "$LAB/ejemplo.py" --solo test_sesion_despues_de_salir

- **Pasos:** entra `nadia`, se guarda su cookie, abre `/pedidos` (200), aprieta «Salir» y ese navegador queda afuera (303). Después se manda la cookie guardada a `/pedidos`.
- **Esperado:** 303, a `/ingresar`.
- **Salió:** 200, con la lista de pedidos.

## 3. Efecto

Con la sesión de Nadia se siguen viendo los pedidos de todos los grupos. La prueba abrió esa página y ninguna otra: aceptar o cancelar con esa cookie no se probó.

## 4. Causa

La cookie es el usuario y una firma, siempre la misma (`web/sesiones.py`, `cookie_para`). El servidor no guarda qué sesiones están abiertas, así que «Salir» solo puede pedirle al navegador que borre la suya.

## 5. Arreglo

`salir-cierra-la-sesion`, 4 horas: guardar en el servidor las sesiones abiertas, con un valor al azar para cada una, y borrarla al salir. Se comprueba con la misma prueba, que tiene que dar `nada`, y con las diez tareas del uso normal. Mientras tanto, cambiar el secreto cierra todas las sesiones de una vez.
