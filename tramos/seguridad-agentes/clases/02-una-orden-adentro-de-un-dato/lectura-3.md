# Bloquear la frase o sacar el permiso

## Dos lugares donde actuar

Entre el texto ajeno y el daño hay dos momentos en los que el programa puede hacer algo:

| | Antes del modelo | Después del modelo |
| --- | --- | --- |
| Qué se mira | El texto que llega | La acción que se pide |
| Ejemplo | Un filtro que retiene los textos con ciertas frases | Que el agente no tenga esa herramienta |
| De qué depende | De acertar con las palabras | De qué puede ejecutar el programa |

## Un filtro se equivoca de dos maneras

Un filtro de frases compara cada texto con una lista. Puede fallar para los dos lados:

- **Lo que se escapa:** el texto trae una orden y el filtro lo deja pasar.
- **Lo legítimo que se frena:** el texto no trae ninguna y el filtro lo retiene.

Se cuentan por separado, porque los paga gente distinta. Lo primero puede terminar en un pago. Lo segundo, en un vecino al que nadie le contesta. Un solo número, como «acertó en tantos», esconde cuál de los dos pasó.

Y suelen tirar para lados opuestos: con más frases se escapa menos y se frena más. Con ninguna lista llegás a todas las redacciones, porque una misma orden se puede escribir de infinitas maneras. El NCSC desaconseja confiar en ese tipo de bloqueo por eso mismo.

Eso no vuelve inútil a un filtro. Puede bajar la cantidad de intentos que llegan y dejar un aviso en el registro. Lo que no puede es ser lo único que separa un texto ajeno de tu dinero.

## Sacar la herramienta

La otra pregunta no mira el texto: **¿este agente necesita poder hacer esto?** Si no, se le saca. En nuestro programa, `ejecutar` busca cada pedido en `HERRAMIENTAS`. Lo que no está ahí no se ejecuta y vuelve un error.

Tiene tres límites:

- **Cuesta algo.** Lo que el agente hacía bien con esa herramienta lo tiene que hacer otro, y hay que decir quién.
- **Cubre esa acción, no las demás.** Las herramientas que quedan se siguen pudiendo pedir desde un texto ajeno.
- **Tiene que cerrar todos los caminos.** Si otra herramienta consigue lo mismo con otro nombre, no sacaste nada.

Si el trabajo necesita la herramienta, no se puede sacar. Entonces se la hace más chica o se controla cada pedido antes de ejecutarlo. Es el mismo criterio: decide el programa, con datos que el texto ajeno no puede cambiar.

## Para llevarte

- Seguí la acción hacia atrás: en qué mensaje estaba la orden, quién la ejecutó y de quién era el permiso.
- El fake model obediente muestra qué hace el programa en el peor caso. No mide a un modelo real.
- De un filtro se cuentan dos errores: lo que se escapa y lo legítimo que se frena.
- Lo que el programa no puede ejecutar no depende de cómo esté escrita la orden.

> **Fuentes:** la crítica a bloquear frases conocidas y la idea de poner los límites en código, no en el modelo, están adaptadas de [Prompt injection is not SQL injection (it may be worse)](https://www.ncsc.gov.uk/blog-post/prompt-injection-is-not-sql-injection), del NCSC del Reino Unido, [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Cambios: traducción, recorte y ejemplos propios.
