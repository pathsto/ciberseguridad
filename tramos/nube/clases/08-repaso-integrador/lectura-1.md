# Lo decidido contra lo que hay (8 min)

Una nube bien configurada hoy puede no estarlo en un mes. Alguien prueba algo, resuelve un apuro o suma un permiso, y nadie lo vuelve a mirar. A la diferencia entre lo que se decidió y lo que hay se le dice **desvío** (*drift*).

Para encontrarlo no alcanza con recordar cómo estaba. Hacen falta dos cosas por escrito: lo decidido y lo que hay hoy. Y un comando que las compare siempre igual.

## Una fila, tres datos

Cada cosa que se comprueba es una **fila**, con tres datos:

| Qué se mira | Esperado | Observado |
| --- | --- | --- |
| El agente lee la planilla de socios | rechazado | rechazado |
| Minutos que dura la credencial del sitio | 60 | 720 |

Lo **esperado** sale de la decisión. Lo **observado**, de la nube. Si lo esperado se copia de la nube, las dos columnas van a coincidir siempre y la comprobación no dice nada.

En esta clase las filas salen de cinco lugares:

| Área | Qué se pregunta |
| --- | --- |
| Accesos | ¿Quién puede hacer qué? De los dos lados: lo que tiene que andar y lo que se tiene que rechazar |
| Credenciales | ¿Quién recibe cada una, y cuánto dura? ¿Hay alguna que nadie decidió? |
| Almacenamiento | ¿A quién de afuera le llega cada archivo, con todas las reglas juntas? |
| Contenedor | ¿Con qué cuenta corre, qué tiene montado, qué límites perdió? |
| Registro | ¿Está encendido? ¿Qué lecturas anota? |

El comando **mira y no arregla**. Así se puede correr todos los días sin miedo, y quien decide qué hacer es una persona.

## Tres salidas

Comparar dos valores da dos resultados: **igual** o **distinto**. Hace falta un tercero: **no lo pude comprobar**.

Aparece cuando falta un archivo, cuando la configuración usa algo que el comando no sabe leer, o cuando nadie le dio acceso. No es «está bien» y tampoco es «está mal». Es una pregunta abierta, y se escribe con su motivo.

El error peligroso es programarlo para que siga de largo. Un comando que no encuentra el archivo de permisos y muestra «0 diferencias» dice la verdad, porque no encontró ninguna, y quien lo lee entiende otra cosa.

Por eso una comprobación termina bien solo si se cumplen las dos: cero distintas **y** cero sin comprobar.

## Un caso resuelto

**Caso ficticio.** Una cooperativa de tejido comprueba su nube. El comando muestra esto:

| Fila | Esperado | Observado |
| --- | --- | --- |
| `role/sitio` lee `moldes/012.pdf` | permitido | permitido |
| `role/sitio` lee `socias/2027.csv` | rechazado | rechazado |
| `role/avisos` lee `socias/2027.csv` | rechazado | falta `identidad-avisos.json` |
| Minutos de `role/sitio` | 60 | 720 |

1. **Primera y segunda:** iguales. Juntas dicen más que cada una: el sitio puede lo suyo y no puede lo ajeno.
2. **Tercera:** no se pudo comprobar. Falta el archivo con los permisos de `role/avisos`. No sabemos si lee la planilla. Escribir «rechazado» porque no apareció ningún permiso sería inventar.
3. **Cuarta:** distinta. Todavía no sabemos si es una falla: puede haber un pedido aprobado. Lo que sí sabemos es que hay que averiguarlo.

El resumen honesto: «Dos iguales, una distinta, una sin comprobar. Falta conseguir los permisos de `role/avisos` y volver a correr».

Antes del chequeo, tapá la pantalla y decí las tres salidas. Para cada una, qué harías después.

> **Fuente:** la palabra *drift* para una nube que se aparta de lo que se cuida, de «Deploy» en [Infrastructure as Code Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Infrastructure_as_Code_Security_Cheat_Sheet.html), de OWASP, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: paráfrasis, y la definición, las tablas y el caso son propios. La cooperativa es inventada.
