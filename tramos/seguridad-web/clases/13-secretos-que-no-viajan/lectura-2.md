# Un detector encuentra formas, no secretos

## Buscar sin saber qué

La búsqueda por `tlr_` anda porque todas las claves de ese servicio empiezan igual. Un **detector** es un programa que lee renglones y marca los que podrían tener un secreto. No sabe qué es secreto: sabe reconocer una forma.

Se equivoca de dos maneras:

- **De más** (*false positive*): marca algo que no es un secreto. Alguien tiene que mirarlo y descartarlo.
- **Se le escapa** (*false negative*): hay un secreto y no lo marca. Nadie se entera.

## Dos reglas

**Por la forma exacta.** Se describe con una **expresión regular**, un modelo de texto. `re` es el módulo de Python que las usa:

```python
import re

DEL_SERVICIO = re.compile("tlr_[A-Za-z0-9]{32}")
```

`[A-Za-z0-9]` es una letra sin acento o un número, y `{32}`, treinta y dos seguidos. `DEL_SERVICIO.search(renglon)` da el lugar donde aparece, o `None` si no está. Marca `tlr_` seguido de 32 letras y números, y deja pasar `tlr_CAMBIAR_ESTA_CLAVE`, el texto de relleno del ejemplo. No conoce ninguna otra forma.

**Por la palabra de al lado.** Se busca `clave =` seguido de algo entre comillas. Encuentra secretos sin formato fijo, como la contraseña que inventó una persona. También marca renglones donde no hay ninguno.

La guía de OWASP lo plantea como un equilibrio: las claves con formato fijo se detectan mejor y con menos falsas alarmas, y a la vez no conviene perderse una contraseña inventada por alguien solo porque no encaja en la regla. Por eso sugiere también usar más de un detector.

## Los dos números van juntos

Caso ficticio. Un vivero prueba tres reglas con 40 renglones. En 8 hay un secreto.

| Regla | Marca | De más | Se le escapan |
| --- | --- | --- | --- |
| A: la forma exacta | 5 | 0 | 3 |
| B: forma exacta, o la palabra `clave` cerca | 14 | 7 | 1 |
| C: todos los renglones | 40 | 32 | ____ |

La A no molesta y pierde tres. La B encuentra siete de los ocho y da siete falsas alarmas. A la C no se le escapa nada, y no sirve. Completá su último número y escribí **por qué ese número, solo, no alcanza para elegirla**.

Tampoco alcanza el resultado de estas tres. Si ajustás una regla mirando 40 renglones, termina andando bien **en esos 40**. Para saber cómo anda hace falta probarla con otros que no hayas visto.

## Qué no mira

Un detector que da cero dice: «en lo que miré, ningún renglón tiene esta forma». Quedan afuera dos cosas:

- **Lo que no miró.** Si recorre los archivos de hoy, no vio la historia ni el registro.
- **Lo que tiene otra forma.** Una clave partida en dos textos que se unen, una escrita en base64, que es otra manera de escribir los mismos datos, o una foto de una pantalla.

## Ayudar al detector

Dos costumbres bajan las falsas alarmas sin perder nada:

- **Una sola clave de prueba, siempre la misma**, para los ejemplos y la documentación. Se reconoce y se descarta de un vistazo.
- **Buscar antes de guardar.** El mismo programa puede correr antes de cada commit. Es mucho más barato que encontrar la clave después.

> **Fuente:** el equilibrio entre formato y falsas alarmas, usar más de un detector, la clave de prueba única y buscar antes del commit, adaptados de §8.1, «General detection approaches», en [Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen, traducción y ejemplos propios. El caso del vivero y sus números son inventados.
