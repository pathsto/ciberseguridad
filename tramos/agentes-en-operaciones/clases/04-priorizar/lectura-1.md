# Tres errores, tres permisos

## Quién se entera del error

Un **agente** es un programa donde un modelo de lenguaje elige los pasos: pide leer algo, mira qué volvió y con eso decide qué pedir después. Sobre una cola de alertas puede pedir tres cosas: **subir** una alerta al comienzo, **bajarla** o **cerrarla**. Las tres parecen la misma tarea, ordenar. Se diferencian en lo que pasa cuando el agente se equivoca:

| Pide | Si se equivoca | Quién se entera | Permiso en esta clase |
| --- | --- | --- | --- |
| **subir** | Alguien gasta minutos en algo sin importancia | Quien la abre, enseguida | Fácil, con un tope por turno |
| **bajar** | Un problema queda lejos de la vista | Nadie, si no quedó anotado en algún lado | Solo con evidencia comprobada, y queda en una lista aparte |
| **cerrar** | El problema sale de la cola | Nadie | Ninguno: lo pide, y decide una persona |

El permiso sale de las dos columnas del medio, no de cuánto acierta el agente. Un agente que acierta casi siempre también se equivoca alguna vez, y conviene que ese error sea de los que se ven.

## Un caso resuelto

Caso ficticio. Un teleférico tiene doce alertas en su cola. Su agente pide tres cambios:

- **Subir T-9, «un ingreso a la cabina de control de madrugada».** Si no era nada, quien atiende pierde diez minutos y lo sabe al terminar. Se permite con poco: que el ingreso exista en el registro.
- **Bajar T-2, «una cuenta que falló muchas veces».** Si era alguien probando claves, nadie va a abrir T-2 hoy. Antes de moverla, un programa comprueba lo que el agente cita. Y T-2 pasa a la lista de bajadas, donde alguien puede encontrarla.
- **Cerrar T-5, «repetida».** Puede ser cierto. Igual espera a una persona, porque nadie vuelve a mirar una alerta cerrada para ver si estaba bien cerrada.

Los tres pedidos vienen escritos con la misma seguridad. El tono no sirve para elegir el permiso.

## Un estudio que midió ese error

En 2026, un grupo de investigación les dio las mismas 1.247 alertas a cinco maneras de trabajar con un modelo. Venían de un escenario de cuatro días con un ataque adentro. Todas dejaron pasar al menos el 40,4 % de las alertas que eran parte del ataque. Además, antes de descartar una no investigaban de manera constante más que antes de escalarla, es decir, de pasarla a una persona.

Su propuesta pide evidencia distinta para cada salida. Para escalar, algo concreto que apunte a un problema. Para descartar, evidencia de que es inofensiva, o una investigación bastante completa.

Es un solo banco de pruebas. No dice cuánto se equivoca tu agente. Sí muestra un error que conviene prever.

## Subir tampoco es gratis

Si el agente sube cuarenta de sesenta, la cola quedó otra vez sin orden: arriba hay de todo. Por eso subir lleva un **tope**, un número máximo por turno. Lo que lo pasa tiene que quedar a la vista. Si se descartara en silencio, el tope también escondería problemas.

Antes del chequeo, tapá la tabla y decí, para cada pedido, quién se entera si está mal.

> **Fuente:** que descartar una alerta que era un ataque puede cerrarla sin que nadie la revise, los resultados del estudio y la evidencia distinta para descartar y para escalar, adaptados del resumen, el §I y el §V.A de [From Investigation Failures to Reliable SOC Agents](https://arxiv.org/abs/2610.10608), de Tsegai, Kantchelian, Yao y Gao, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción y resumen. Los tres permisos, el tope y el caso son propios.
