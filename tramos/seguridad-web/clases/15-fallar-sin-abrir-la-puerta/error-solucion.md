# Solución: las notas para quien siga

Las equivocadas son la **3**, la **6** y la **7**.

## Las tres equivocadas

**3. La página dice que algo falló, no cómo quedó la base.** Son dos cosas distintas, y cada una necesita su prueba. **Evidencia:** en la parte 2, Tomás ya recibía un 500 y la 3 quedaba terminada, con su comentario. **Prueba mínima:** volver a poner los tres `commit` y dejar la página arreglada. La prueba de la página pasa, y la que compara antes y después falla. **Qué hacía falta para darse cuenta:** preguntarse qué mira cada prueba. La de la página no lee la base.

**6. `objeto` dice con qué cuenta se probó, no quién probó.** Que `actor` quede en `null` está bien, y el motivo es otro: no se sabe quién fue. **Evidencia:** en la parte 2, alguien que no era Ana escribió `ana` y un salto de línea, y ese texto quedó en el registro igual. **Prueba mínima:** desde una visita sin sesión, entrar con el nombre `bruno` y cualquier clave. El evento nombra a Bruno en `objeto`, y Bruno no hizo nada. **Qué hacía falta:** separar lo que alguien escribió de lo que el programa comprobó.

**7. El mensaje de una excepción puede repetir el dato que la causó.** Que lo escriba Python no quiere decir que todo lo que trae sea de Python. **Evidencia:** la lectura 3 lo cuenta con `int`. **Prueba mínima:** en una terminal, `python3 -c 'int("tornillo-verde-83")'`. El último renglón termina con `'tornillo-verde-83'`. **Qué hacía falta:** pensar qué mensaje sale cuando lo que falla es una clave o un dato personal.

## Las correctas que se les parecen

- **1** es correcta. Atrapar todo es un problema cuando esconde el error o lo convierte en un sí. Acá niega y deja un evento.
- **2** habla de la misma operación que la 3. Una mira el orden entre guardar y anotar; la otra confunde la página con la base.
- **4** es correcta: la referencia es al azar y no da acceso.
- **5** es correcta. El nombre queda entero y en su campo. Rechazarlo o cambiar el salto por un espacio también sirve; no era necesario.
- **8** es correcta por el orden de las preguntas. Con todo adentro del `try`, Bruno y Tomás tampoco la verían: sería igual de cerrado, y peor para ellos.
- **9** es correcta. En el registro quedan dos eventos de ese pedido: la comprobación que falló y el «ver» negado. Ponerle referencia al 404 no estaría mal, y no hace falta.
