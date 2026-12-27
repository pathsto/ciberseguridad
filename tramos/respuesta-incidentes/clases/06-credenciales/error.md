# El resumen para Marta

Caso ficticio. Iván probó otro plan en el simulador y le pidió a un asistente un resumen para Marta. El resumen está escrito para esta clase. Es ordenado y suena seguro. **Tres de las nueve afirmaciones están equivocadas:** la salida, el inventario o las reglas de la práctica las contradicen, o no alcanzan para decirlas.

Este es el plan:

```text
desde: notebook-ivan
espero: Las seis cerradas, con un corte corto del agente
cambiar contrasena-lucia
cerrar sesion-lucia
crear token-servicio
entregar token-servicio
anular token-servicio
anular token-agente
anular ssh-ivan
crear token-agente
entregar token-agente
crear ssh-ivan
entregar ssh-ivan
crear clave-copias
entregar clave-copias
anular clave-copias
```

Y esta es la salida, completa:

```text
p01  14:00  cambiar contrasena-lucia
    a quien entró ya no le sirve: contrasena-lucia
p02  14:05  cerrar sesion-lucia
    a quien entró ya no le sirve: sesion-lucia
p03  14:10  crear token-servicio
p04  14:15  entregar token-servicio
    quien entró lee la nueva: token-servicio
p05  14:20  anular token-servicio
p06  14:25  anular token-agente
    a quien entró ya no le sirve: token-agente
    quien la usa se queda sin acceso: token-agente
p07  14:30  anular ssh-ivan
    a quien entró ya no le sirve: ssh-ivan
    quien la usa se queda sin acceso: ssh-ivan
p08  14:35  crear token-agente
p09  14:40  entregar token-agente
    quien la usa vuelve a tener acceso: token-agente
p10  14:45  crear ssh-ivan
p11  14:50  entregar ssh-ivan
    quien la usa vuelve a tener acceso: ssh-ivan
p12  14:55  crear clave-copias
p13  15:00  entregar clave-copias
p14  15:05  anular clave-copias
    a quien entró ya no le sirve: clave-copias

Prueba de acceso, 15:10: lo que abre quien entró
  ssh-ivan          no abre nada
  contrasena-lucia  no abre nada
  sesion-lucia      no abre nada
  clave-copias      no abre nada
  token-servicio    ABRE pagina
  token-agente      no abre nada
Quiénes las usan
  el servicio publicar-grilla: trabaja con la nueva. Cortado: 0 min
  el agente asistente-programacion: trabaja con la nueva. Cortado: 15 min
  la copia nocturna: trabaja con la nueva. Cortado: 0 min
  Iván, en servidor: trabaja con la nueva. Cortado: 20 min
  Lucía, en el panel: trabaja con la nueva. Cortado: 0 min
Las otras seis: siguen iguales
```

Las doce credenciales son las de la práctica. `clave-socios` se lee en `servidor`, solo con la cuenta `root`.

Para cada afirmación que marques, escribí **la evidencia que la refuta**, con su paso o su renglón, y **la prueba mínima** que lo muestra: qué mirarías, o qué plan correrías, y qué esperás ver. Para las otras, escribí qué las sostiene.

> **Resumen del cambio de credenciales**
>
> 1. Quien entró no pudo abrir otra sesión de Lucía después de las 14:05, porque la contraseña ya se había cambiado.
> 2. `token-servicio` quedó resuelto a las 14:20: se anuló el viejo y el servicio no paró.
> 3. El agente estuvo 15 minutos sin un token que sirviera, de 14:25 a 14:40.
> 4. El token nuevo del agente no lo leyó quien entró: cuando se entregó, `ssh-ivan` ya estaba anulada.
> 5. Ese corte del agente hacía falta para que quien entró no leyera el token nuevo.
> 6. Lucía no se quedó en ningún momento sin una contraseña que sirviera para el panel.
> 7. Nadie llegó a usar `clave-copias`: en la prueba de acceso no abre nada.
> 8. Iván estuvo 20 minutos sin su clave, y en ese rato igual se entregó el token nuevo del agente.
> 9. `clave-socios` también está en `servidor`, y no hacía falta cambiarla: con la cuenta `ivan` no se lee.

Con este resumen, Marta va a decidir si da el cambio por terminado.
