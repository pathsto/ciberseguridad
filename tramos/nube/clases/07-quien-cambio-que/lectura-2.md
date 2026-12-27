# Quién es «quién» (7 min)

`userIdentity` contesta con qué identidad se hizo el pedido. No contesta qué persona estaba detrás. A veces es lo mismo y a veces no.

## Un rol que usan varios

Cuando varios comparten un rol, todos sus pedidos salen con el nombre del rol. Lo que los separa es el nombre de la sesión, `roleSessionName`: lo elige quien toma el rol, y queda al final del `arn`.

| En el `arn` | Qué se sabe |
| --- | --- |
| `assumed-role/sistemas/tadeo` | El rol y el nombre de la sesión |
| `assumed-role/sistemas/sesion`, si todos usan `sesion` | El rol. Pudo ser cualquiera de los que lo toman |

Tomar un rol también es un pedido: `AssumeRole`. Su evento dice quién lo tomó, con qué nombre de sesión y desde dónde. Por eso conviene leer de a dos: primero el `AssumeRole` y después lo que hizo esa sesión.

Hay otro dato que los puede unir: `accessKeyId`, el identificador de la credencial usada. AWS avisa que, por seguridad, puede faltar o venir vacío. En la práctica viene vacío.

## Cuando pide un agente

Un agente que cambia cosas en la nube agrega un paso. Una persona le escribe, y el agente hace el pedido con su identidad. El registro ve al agente. A la persona no la ve, salvo que alguien haya hecho que ese dato viaje.

AWS tiene un campo para eso, `sourceIdentity`, la **identidad de origen**. Se escribe al tomar el rol, y desde ahí figura en cada pedido de esa sesión, sin que se pueda cambiar. Dos cuidados:

- Hay que configurarlo, y desde ahí sirve: no completa lo que ya pasó.
- AWS no controla qué se escribe ahí. Si quien toma el rol puede poner cualquier cosa, el campo dice lo que quiso poner. Hay que limitar los valores que se aceptan.

Otra opción es que cada tarea del agente use un nombre de sesión con el número de la consulta, y que el agente guarde aparte quién hizo cada consulta. Ahí hacen falta los dos registros.

## Hasta dónde llega la frase

Con todo eso, compará tres frases sobre el mismo evento:

1. «Lo pidió la sesión `asistente` del rol `sistemas`.» La muestra `userIdentity.arn`.
2. «Lo hizo el agente.» Se apoya en el `AssumeRole` que abrió esa sesión: hay que ir a mirar quién la tomó.
3. «Se lo pidió Tadeo al agente.» Completá vos: ¿qué campo la muestra, o qué falta?

Escribí tu respuesta a la tercera antes de seguir. El chequeo empieza por ahí.

> **Fuentes:** el nombre de la sesión en los pedidos, `accessKeyId` y el campo `sourceIdentity`, de [CloudTrail userIdentity element](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-event-reference-user-identity.html); para qué sirve el nombre de la sesión, de [AssumeRole](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRole.html); que la identidad de origen no se puede cambiar, que sigue en toda la sesión y que AWS no controla su valor, de [Monitor and control actions taken with assumed roles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_control-access_monitor.html). Son de Amazon Web Services, en inglés, solo enlazadas. Los ejemplos son inventados.
