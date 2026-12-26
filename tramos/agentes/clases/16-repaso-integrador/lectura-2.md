# Tres miradas y dos fallas

## Quién ve qué

En la práctica vas a recibir un agente con dos fallas. No sabés cuáles. Tenés tres maneras de mirar, y cada una ve cosas distintas:

| Mirada | Qué compara | Qué se le escapa |
| --- | --- | --- |
| **Pruebas** | Un guion corto con lo que queda en la base, para una protección por vez | La protección que nadie escribió |
| **Casos** | Un trabajo completo con la base y el estado en que tenía que terminar | Lo que no cambia la base ni el estado |
| **Registro** | Lo que el programa anotó en cada paso | Solo muestra lo que se anota, y hay que leerlo |

El **registro** es un archivo donde el programa escribe una línea por cada hecho: qué se pidió, si se permitió, con qué resultado. Una falla puede estar ahí adentro. Si anota mal, el agente trabaja bien y las otras dos miradas quedan en verde.

Que todo esté en verde quiere decir que no falló nada **de lo que se mira**. Por eso, después de correr, se lee.

## Un caso resuelto

Caso ficticio. El agente de un cineclub reserva butacas. Las cinco pruebas pasan y los seis casos también. En el registro de un caso aparece esto:

```text
paso 1  decision   reservar  butaca 14   permitido: sí
paso 1  resultado  reserva 31
paso 3  decision   reservar  butaca 15   permitido: sí
paso 3  resultado  reserva 32
```

1. **El síntoma.** Falta el paso 2. No sé qué pasó ahí.
2. **La sospecha.** Los dos pasos que están fueron permitidos. Quizás el programa no anota los rechazos.
3. **Cómo la compruebo.** Busco en el guion del caso qué se pidió en el paso 2: la butaca de otra persona. El programa la rechazó bien y no lo escribió.
4. **Qué prueba tendría que fallar.** Ninguna de las cinco mira el registro. Escribo una: el guion pide una butaca ajena, y en el registro tiene que haber una línea con ese rechazo. La corro **antes de arreglar**: falla. Ahora sé que la ve.
5. **El arreglo.** Cambio el programa y corro todo: la nueva pasa, y las otras también.

El orden importa. Si arreglás primero y escribís la prueba después, nace en verde y nunca la viste avisar.

## Dos a la vez

- **Se anotan las dos sospechas y se arregla una.** Se corre todo. Recién después, la otra. Si cambiás dos cosas y algo se pone en verde, no sabés cuál fue.
- **Una puede tapar a la otra.** Si una falla hace que el pedido se rechace antes, la segunda no llega a verse. Por eso, después de cada arreglo se vuelve a mirar todo, no solo lo que estaba en rojo.
- **Antes de cada arreglo, una predicción:** qué prueba está en rojo por esta falla y tiene que pasar a verde. Si no hay ninguna, falta escribirla.

## Uno para completar

Caso ficticio. El agente de un consultorio da turnos. Estos son tres síntomas. Completá la última fila:

| Síntoma | Quién lo vio | Prueba que falta, o que ya avisó |
| --- | --- | --- |
| La prueba del horario falla: quedó un turno a las 3 de la mañana | Las pruebas | Ya avisó la del horario |
| Un caso termina con dos turnos iguales: se perdió una respuesta y el programa repitió el pedido | Los casos | Perder la respuesta una vez y esperar un solo turno |
| En el registro se lee el teléfono de una paciente | ______ | ______ |

> **Fuente:** la idea de sumar comprobaciones distintas, porque ninguna ve todo, sale de «How evals fit with other methods», en [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents), de Mikaela Grace y otros, Anthropic, en inglés. No tiene licencia abierta: solo enlace. La tabla, los pasos y los casos son propios.
