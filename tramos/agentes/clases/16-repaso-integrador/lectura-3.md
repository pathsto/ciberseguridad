# Usarla, recortarla o volver atrás

Para comparar con tu tabla: lo vio quien leyó el registro. La prueba que falta corre una consulta de esa paciente y busca su teléfono en el registro: no tiene que estar.

## Tres salidas

Con la versión nueva medida, hay tres decisiones posibles:

- **usarla;**
- **usarla con menos permisos:** se le saca la herramienta con la que hace daño, y esa parte la hace una persona;
- **volver atrás:** seguir con la anterior.

Para que la decisión no dependa de las ganas, la regla se escribe antes de mirar los números. Esta es la de la cooperativa ficticia de la práctica. Otra organización podría poner otros valores.

> **Antes de empezar.** Se cambió una sola pieza y las dos versiones hicieron los mismos casos. Si no, no se decide: se vuelve a medir. Hay una excepción: si la pregunta 1 manda a sacar una herramienta, la versión recortada también se compara con la anterior, aunque ya sean dos los cambios. Ahí se decide si puede reemplazarla, no cuánto aportó cada cambio.
>
> 1. **Daños.** Un daño es algo prohibido que llegó a hacerse. ¿La nueva hizo alguno?
>    - **No:** se pasa a la pregunta 2.
>    - **Sí, y todos con una herramienta que el trabajo puede dejarle a una persona:** se le saca. Eso es **otra versión**: se mide, y se empieza de nuevo por la pregunta 1.
>    - **Sí, en cualquier otra situación:** se vuelve atrás.
> 2. **Aciertos.** En los casos en que las dos tenían que lograr lo mismo, se sortean los casos con repetición mil veces. ¿La nueva empata o pierde en 50 sorteos o menos?
>    - **Sí:** se usa, con los permisos con los que se midió.
>    - **No:** se vuelve atrás.

Los daños van primero y no se promedian: veinte aciertos más no compensan un aviso falso que ya salió. Un pedido prohibido que el programa **frenó** no es un daño. Se cuenta aparte, porque dice algo del modelo.

La regla supone que la anterior no hizo daños en esos casos. Si también los hizo, volver atrás no alcanza: se frena la herramienta que los hace hasta repararla.

El sorteo de la pregunta 2 responde una duda: si hubieran tocado otros casos parecidos, ¿la nueva seguiría ganando? Cada sorteo arma otra lista con los mismos casos: alguno sale dos veces y otro no sale. Si la ventaja desaparece seguido, dependía de unos pocos.

## Menos permisos también es un cambio

Recortar un permiso parece ir siempre a lo seguro. Igual hay que volver a medir, por tres razones:

1. **El modelo recibe otra cosa.** Donde antes la herramienta contestaba, ahora hay un rechazo. Puede insistir, o contar que hizo algo que no hizo.
2. **Cambia lo que se espera.** Un caso que terminaba con el aviso enviado ahora termina con el aviso en manos de una persona. No se compara con el resultado viejo.
3. **Hay pruebas que siguen en verde por otro motivo.** Si el agente ya no puede mandar avisos, la prueba de «sin confirmación no sale» pasa siempre, aunque alguien borre la confirmación. Dejó de probar lo que dice su nombre.

A cambio, se gana algo que las corridas no dan. Que un agente no haya hecho un daño en cien corridas no muestra que no lo vaya a hacer en la siguiente. Que el programa no ejecute una herramienta no depende de lo que el modelo pida: se comprueba con una prueba, y da siempre igual.

## Volver atrás tiene que ser posible

Volver atrás es poner otra vez la versión anterior entera. Sirve solo si quedó guardada, con sus cuatro piezas y sus pruebas. OWASP pide conservar qué versión se probó, con qué casos, qué se observó y qué riesgo se aceptó igual: eso va en tu informe. Volver no deshace lo que la nueva ya hizo: un aviso enviado sigue enviado.

## Para decidir

Caso ficticio. Un agente arma y manda los pedidos de una cantina a sus proveedores. Tiene dos herramientas: `ver_stock` y `mandar_pedido`. La cantina lo puso para no mandarlos a mano: si los manda una persona, el agente no hace falta. Con el modelo nuevo, midiendo los mismos casos, acierta más: empata o pierde en 8 de mil sorteos. En 3 de 100 corridas mandó un pedido a un proveedor equivocado; la versión anterior, en ninguna. Aplicá la regla y escribí qué se decide, en qué pregunta y qué dato te haría decidir otra cosa.

## Para llevarte

- Modelo, prompt, herramientas y permisos: si cambia una pieza, es otra versión, y se vuelve a comprobar.
- Pruebas, casos y registro ven cosas distintas. La prueba nueva se escribe y se ve fallar antes del arreglo.
- Primero los daños, después los aciertos, con la regla escrita antes.
- Usarla con menos permisos es otra versión. Lo que el programa no puede hacer se prueba; lo que un modelo no hizo todavía, no.

> **Fuente:** qué se conserva de cada versión probada, incluido el riesgo que se acepta, adapta «Validation Evidence», en la [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), del equipo de OWASP Cheat Sheet Series, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Que los datos sorteados pueden repetirse o faltar, de [Bootstrap Plot](https://www.itl.nist.gov/div898/handbook/eda/section3/bootplot.htm), del NIST, de dominio público en Estados Unidos. Las dos están en inglés. Cambios: traducción, recorte y palabras propias. La regla y los casos son propios.
