# Probar también las pruebas (8 min)

## Una excepción también puede callar de más

Una excepción se agrega para sacar algo conocido y permitido. Es la parte más delicada de una regla: todo lo que deja pasar sin aviso, lo deja pasar en silencio.

Cuando el registro trae el nombre, decidir es fácil. ¿Y cuando no lo trae? Hay que elegir, y la elección sale de la hipótesis, no del lenguaje:

- «No avises si **se sabe** que fue `carga-anual`»: un alta sin nombre avisa.
- «Avisá solo si **se sabe** que fue otra cuenta»: un alta sin nombre calla.

Las dos frases dan lo mismo mientras los nombres estén. Se separan con el dato que falta. La consulta va a hacer una de las dos cosas, la hayas elegido o no.

Dos datos de SQL que vas a necesitar en la práctica:

- Comparar con `=`, `<>` o `<` un valor que es `NULL` no da verdadero ni falso: da desconocido. `WHERE` solo deja pasar lo verdadero.
- `IS` e `IS NOT` comparan como `=` y `<>`, pero siempre contestan verdadero o falso, aunque de un lado haya `NULL`. Escritos así, entre dos valores cualesquiera, son propios de SQLite. En la mayoría de las otras bases se escribe `IS NOT DISTINCT FROM` e `IS DISTINCT FROM`.

Qué le hacen a tu excepción lo vas a encontrar vos.

## Romper la regla a propósito

Todas las pruebas pasan. ¿La regla está bien, o las pruebas no miran lo que importa? Con el resultado solo no se sabe.

Se averigua al revés: se rompe la regla a propósito, de a una condición, y se corren las mismas pruebas. **Si con la regla rota siguen pasando todas, a esas pruebas les falta un caso.** Si alguna falla, esa condición está vigilada.

En el club, alguien saca `a.tarjeta = p.tarjeta`. Los casos 1, 2 y 7 siguen avisando. El 4 tiene que callar, y ahora avisa: la prueba falla y descubre el cambio. Sin el caso 4, nadie se enteraría.

Sirve también para más adelante. Las reglas se tocan seguido, y una prueba que vigila cada condición avisa el día que alguien borra una sin querer.

Que descubran cuatro versiones rotas no quiere decir que descubran cualquier error. Dice que esas cuatro condiciones están vigiladas.

## La ficha

Quien reciba el aviso quizás no escribió la regla. Una **ficha** le dice lo que la consulta no cuenta:

| Parte | Qué va | En el club |
| --- | --- | --- |
| Qué busca | La sospecha, en una frase | Una tarjeta nueva usada enseguida |
| Falsos positivos conocidos | Lo permitido que igual avisa | Un socio nuevo que entra el día que se anota |
| Qué no ve | Lo que pasaría sin aviso | Quien espera seis minutos |
| Primer paso | Qué mirar primero, y qué separa | La planilla de inscripciones del día |

La parte que más cuesta es **qué no ve**. Sale de recorrer las cinco partes de la regla y preguntar, en cada una, qué hecho parecido queda afuera. Una excepción siempre deja algo: acá, cualquiera que use la cuenta `carga-anual`.

## Para llevarte

- Los casos se escriben antes que la regla. Cada uno que no avisa cambia una sola cosa.
- El borde se prueba de los dos lados, y el dato que falta tiene su propio caso.
- Que las pruebas pasen dice poco hasta que las ves fallar con una regla rota.
- La ficha dice qué no ve la regla. Que no avise no quiere decir que no pasó.

> **Fuente:** las partes de la ficha, adaptadas de [Alerting and Detection Strategy Framework](https://github.com/palantir/alerting-detection-strategy-framework/blob/master/ADS-Framework.md), de Palantir, [licencia MIT](https://github.com/palantir/alerting-detection-strategy-framework/blob/master/LICENSE). Cambios: traducción, recorte a cuatro partes y ejemplo propio. `IS`, `IS NOT` y sus equivalentes, de [SQL Language Expressions](https://www.sqlite.org/lang_expr.html), del Proyecto SQLite, de dominio público.
