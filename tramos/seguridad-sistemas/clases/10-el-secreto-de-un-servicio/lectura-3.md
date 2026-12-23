# Cambiarla y retirar la anterior

## Borrar no la recupera

Caso ficticio. Rocío, que lleva los sistemas del vivero, encontró la clave en el repositorio de las unidades. La sacó y guardó otra versión, con el mensaje «Saco la clave de la unidad». La versión de hoy está limpia, y la anterior sigue en el historial.

Podría reescribir el historial para sacarla también de ahí. Le quedarían las copias que ya bajaron otras personas, el registro, y lo que alguien haya anotado. No tiene cómo saber quién la vio. Lo que sí puede hacer es que **ver la clave no sirva de nada**: que `humedad` deje de aceptarla.

Eso es **rotar**: poner una clave nueva en lugar de la anterior y **retirar** la que estaba. En la documentación, retirar es **revocar** (*revoke*). Retirarla es decirle a quien la acepta que no la acepte más. Sin ese paso hay dos claves que sirven, y una es la que se escapó.

## Los cuatro pasos

Quien la acepta es quien la emite. En el laboratorio es `emisor.py`, que hace las veces de la página de un proveedor.

1. **Emitir** la nueva. La anterior sigue sirviendo: por un rato valen las dos.
2. **Entregarla**: cambiar el archivo y **reiniciar** el servicio. Se comprueba en el registro de `humedad`, que anota con qué clave le pidieron.
3. **Retirar** la anterior, cuando nadie la use.
4. **Probar los dos lados**: el servicio anda con la nueva, y la vieja se rechaza.

El orden importa. Si se retira antes de reiniciar, `turnos` sigue pidiendo con una clave que ya no vale y deja de mostrar la humedad. Y si falta la prueba de la vieja, todo se ve bien aunque el retiro no se haya hecho: el servicio contesta igual en los dos casos.

Para saber cuál es cuál sin escribirlas, cada clave tiene un **nombre**: `k1`, `k2`. El nombre se puede anotar en cualquier lado. La clave, no.

## Cuánto dura el rato

| Por qué se cambia | Qué conviene |
| --- | --- |
| Es de rutina, o se fue alguien que la tenía y no hay señales de un mal uso | Superponer: valen las dos hasta comprobar que nadie usa la vieja |
| Se expuso, o se sospecha | Achicar el rato todo lo posible. Si lo que abre es grave, retirarla ya, aunque el servicio se corte |

La guía de OWASP pide retirar enseguida un secreto ante cualquier sospecha. La guía no hace excepciones. Esta clase agrega un criterio propio: cortar un servicio también cuesta, así que se decide mirando dos cosas: qué puede hacer quien la tenga y qué pasa si el servicio para. La humedad de unas plantas y la caja de un comercio no dan la misma respuesta.

Que en el registro no aparezca un uso raro no demuestra que nadie la copió. Demuestra que `humedad` no anotó otra cosa.

## Y después, limpiar

Con la clave retirada, la que quedó en el historial ya no abre nada. GitHub lo dice así en su ayuda: con el secreto revocado o rotado, en general no hace falta reescribir el historial. Sí conviene cortar la causa, porque **la nueva se va a escapar por el mismo camino**: sacar la opción que la anota, no volver a escribirla en la unidad.

Tampoco va en la terminal. Un comando con la clave adentro queda en el historial de comandos de tu cuenta y, mientras corre, en la lista de procesos. Por eso los comandos de la práctica nombran **archivos**, y el que emite una clave nueva la guarda sin mostrarla.

## Para decidir sin ayuda

Caso ficticio. Una clave permite cobrar en la boletería de un teatro. La usan dos servicios: la página de venta y un programa que manda el resumen a la noche. Un viernes a la tarde la encuentran en un repositorio público. Alguien dice: «Hoy hay función. Emitimos otra, cambiamos la página y el lunes retiramos la vieja, así no se corta nada». Antes del chequeo, escribí qué le contestás, en qué orden lo harías y con qué pruebas darías por terminado el cambio. La lectura no lo resuelve.

## Para llevarte

- Una clave pasa por más lugares que el archivo donde la guardás. Se busca con la cuenta que te preocupa.
- `LoadCredential=` se la entrega solo al servicio: la unidad dice la ruta, no la clave.
- Borrar una clave expuesta no alcanza. Se emite otra, se entrega, se reinicia y se retira la vieja.
- Que ande con la nueva no prueba que la vieja se rechace. Son dos pruebas.

> **Fuente:** crear, entregar, rotar, retirar y vencer, de §2.7; la superposición de dos claves, de §2.4.1, y qué se hace con una clave expuesta, de §9.2 de [Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es); cambios: traducción, resumen y ejemplos propios. Que con el secreto rotado en general no hace falta reescribir el historial, de [Removing sensitive data from a repository](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository), de GitHub, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es); cambios: traducción y resumen. Los casos son propios.
