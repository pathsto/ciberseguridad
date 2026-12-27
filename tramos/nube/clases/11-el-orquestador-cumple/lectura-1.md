# Lo que está escrito y lo que hay (8 min)

Un **contenedor** es un proceso de una máquina con una vista aparte: sus archivos, su red, sus procesos. Con uno, alcanza un comando. Con cuarenta, repartidos en varias máquinas, alguien tiene que decidir dónde va cada uno y volver a lanzar el que se cae.

Eso hace un **orquestador**. **Kubernetes** es uno muy usado. El conjunto de máquinas que maneja se llama **clúster** (*cluster*). No se le dan órdenes como «lanzá esto ahora». Se le escribe **qué tiene que haber**, y él se ocupa.

## Las palabras que hacen falta

- **Pod:** lo más chico que Kubernetes lanza. Es uno o más contenedores que van juntos. En esta clase, casi siempre uno.
- **API:** la puerta por la que entra todo pedido al clúster, de una persona o de un programa.
- **ReplicaSet:** un pedido de tantas copias iguales de un Pod.
- **Controlador** (*controller*): un programa que mira lo pedido, mira lo que hay y pide lo que falta. Después vuelve a mirar. Nunca termina.

La documentación lo compara con un termostato. Vos elegís la temperatura: es el **estado deseado**. La del cuarto es el **estado actual**. El termostato prende o apaga para acercar una a la otra.

## Un caso resuelto

**Caso ficticio.** Un alquiler de kayaks tiene «turnos», la página donde se reserva uno. Pidió dos copias:

```json
{
  "apiVersion": "apps/v1",
  "kind": "ReplicaSet",
  "metadata": { "name": "turnos", "namespace": "kayaks" },
  "spec": {
    "replicas": 2,
    "selector": { "matchLabels": { "app": "turnos" } },
    "template": {
      "metadata": { "labels": { "app": "turnos" } },
      "spec": { "containers": [ { "name": "web", "image": "kayaks/turnos:4" } ] }
    }
  }
}
```

Estos archivos suelen escribirse en YAML, otro formato. Kubernetes también acepta JSON.

| Parte | Qué dice |
| --- | --- |
| `replicas` | Cuántas copias tiene que haber |
| `selector` | Cómo reconoce las suyas: por una etiqueta |
| `template` | La **plantilla**: cómo es cada copia nueva. Acá, qué imagen usa |

En esta clase, **«se cae una copia» quiere decir que su Pod deja de existir**: lo borran, o se pierde su máquina. Si solo se corta el programa de adentro, Kubernetes lo vuelve a arrancar en el mismo Pod, con la imagen que ese Pod tenga. Ahí el controlador no crea nada, y una imagen cambiada a mano sigue.

Corren `turnos-1` y `turnos-2`. En un clúster real, los nombres terminan en letras al azar. Mirá qué pasa en tres momentos:

1. **Se cae `turnos-2`.** El controlador cuenta: hay una y se pidieron dos. Crea otra, a partir de la plantilla. Nadie tuvo que avisarle.
2. **Alguien cambia a mano la imagen de `turnos-1`**, que está corriendo, por `turnos:4-prueba`. El controlador cuenta: hay dos y se pidieron dos. **No hace nada.** Un ReplicaSet cuenta copias. No revisa si cada una sigue siendo igual a la plantilla.
3. **Se cae `turnos-1`.** Hay una, y crea otra. ¿Con qué imagen? Con la de la plantilla: `turnos:4`. El cambio a mano se perdió, y nadie lo borró a propósito.

El segundo es donde más se falla. «Lleva lo que hay hacia lo pedido» suena a que corrige todo. Corrige lo que mira, y este mira la cantidad.

## Qué cambia para quien cuida el sistema

- **Un arreglo a mano dura lo que dura esa copia.** El que dura es el del archivo.
- **Cambiar el archivo tampoco toca las copias que ya corren.** Con un ReplicaSet, la imagen nueva aparece cuando una copia se reemplaza. Por eso en la práctica se usa casi siempre un **Deployment**, que maneja ReplicaSets y va reemplazando las copias cuando cambia la plantilla. Acá usamos el ReplicaSet solo para ver el bucle.
- **Borrar una copia no la saca.** Si el pedido sigue escrito, vuelve. También vale si lo que corre es algo que no querías.
- **Quien puede escribir el pedido decide qué corre**, aunque nunca lance nada con sus manos. Lo lanza el controlador, por él.

Antes del chequeo, tapá los tres momentos y contalos de memoria, con lo que hace el controlador en cada uno.

> **Fuentes:** el estado deseado, el actual y el termostato, adaptado de [Controladores](https://kubernetes.io/es/docs/concepts/architecture/controller/); que un ReplicaSet no iguala los Pods que ya corren a una plantilla nueva, de [ReplicaSet](https://kubernetes.io/docs/concepts/workloads/controllers/replicaset/); que la imagen de un Pod que corre se puede cambiar, de [Pods](https://kubernetes.io/docs/concepts/workloads/pods/); que un contenedor que se corta se vuelve a arrancar en su mismo Pod, de [Pod Lifecycle](https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/); qué hace un Deployment, de [Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/); el formato JSON, de [Objects in Kubernetes](https://kubernetes.io/docs/concepts/overview/working-with-objects/). Son de The Kubernetes Authors, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es), y salvo la primera están en inglés. Cambios: traducción, resumen y ejemplo propio. El alquiler es inventado.
