# El resumen para Norma

Caso ficticio. En el caso 4, el del centro de salud, Hugo eligió otro plan y lo corrió en el simulador. Después le pidió a un asistente un resumen para Norma. El resumen está escrito para esta clase. Es ordenado y suena seguro. **Tres de las nueve afirmaciones están equivocadas:** la salida o el texto del caso las contradicen.

Esta es la salida, completa:

```text
c4-t1  11:00  suspender la cuenta
    daño: sigue. 60 fichas copiadas afuera
    parado: el proveedor, con la cuenta `soporte`
c4-t2  11:10  aislar el equipo
    daño: frenado. 60 fichas copiadas afuera
    parado: los recordatorios de los turnos de mañana
    parado: Pilar y los tres consultorios, que no ven los turnos
    parado: el proveedor, con la cuenta `soporte`
c4-t3  11:20  cortar la salida
    daño: frenado. 60 fichas copiadas afuera
    parado: los recordatorios de los turnos de mañana
    parado: Pilar y los tres consultorios, que no ven los turnos
    parado: el proveedor, con la cuenta `soporte`
c4-t4  11:30  volver atrás: aislar el equipo
    daño: frenado. 60 fichas copiadas afuera
    parado: los recordatorios de los turnos de mañana
    parado: el proveedor, con la cuenta `soporte`
c4-t5  11:40  juntar procesos
    daño: frenado. 60 fichas copiadas afuera
    parado: los recordatorios de los turnos de mañana
    parado: el proveedor, con la cuenta `soporte`
c4-t6  11:50  juntar tmp
    daño: frenado. 60 fichas copiadas afuera
    parado: los recordatorios de los turnos de mañana
    parado: el proveedor, con la cuenta `soporte`

Al terminar la hora
  daño: 60 fichas copiadas afuera, y no sigue
  parado: el proveedor, con la cuenta `soporte`, 60 min
  parado: los recordatorios de los turnos de mañana, 50 min
  parado: Pilar y los tres consultorios, que no ven los turnos, 20 min
  siguen puestas: suspender la cuenta, cortar la salida
  ¿A qué dirección salían las fichas?
    se puede contestar: hay otra copia, en el router
  ¿Qué programa era y con qué comando empezó?
    se puede contestar: lo juntaste en c4-t5
  ¿Qué fichas tenía preparadas para mandar?
    se puede contestar: lo juntaste en c4-t6
  ¿Qué se anotó en los últimos minutos?
    se puede contestar: quedó guardado en un disco
```

El texto del caso se ve con `python3 simular.py caso 4`.

Para cada afirmación que marques, escribí **la evidencia que la refuta**, con su turno o su renglón, y **la prueba mínima** que lo muestra: qué mirarías, o qué plan correrías, y qué esperás ver. Para las otras, escribí qué las sostiene.

> **Resumen de la mañana en `turnos`**
>
> 1. Suspender la cuenta `soporte` no frenó la copia: en ese turno salieron 15 fichas más.
> 2. Aislar el equipo sí la frenó: desde las 11:10 no salió ninguna otra.
> 3. Aislarlo costó evidencia: ya no se puede saber a qué dirección iban las fichas.
> 4. Recepción y los consultorios estuvieron 20 minutos sin ver los turnos.
> 5. Al reconectar, a las 11:30, la copia no volvió: la cuenta seguía suspendida.
> 6. Los recordatorios de los turnos de mañana están parados desde las 11:10, cuando se aisló el equipo.
> 7. El programa se pudo juntar a las 11:40 porque el equipo siguió encendido.
> 8. Si se cortaba la salida a las 11:00, habrían salido 45 fichas y no 60.
> 9. La copia lleva 50 minutos frenada: ya se puede devolver la salida a internet.

Con este resumen, Norma va a decidir qué hace con el equipo a las 12:00.
