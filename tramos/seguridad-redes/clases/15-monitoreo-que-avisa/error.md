# La nota de cierre del taller de hojalata

Caso ficticio. Alguien aplicó los arreglos de la parte 4: sacó la regla de más, sumó un sensor en `agente0` y corrigió la lista de avisos. Al otro día corrió la ronda 8, con cinco pedidos: la prueba de cada zona, `asistente` a `cobros` y `cuentas` a `cobros`. También se cambió un precio y se borró un plano. Esto quedó:

```text
clientes
  asistente -> cobros:8080  GET /saldos  sin respuesta en 2 segundos
  cuentas   -> cobros:8080  GET /saldos  contestó 200

avisos.txt
  == ronda 8, revisada 2026-12-10T13:10:02Z
  ALERTA  2026-12-10T13:01:10Z  10.16.2.21 -> 10.16.4.10:80  1001603  Cambian un precio
  ALERTA  2026-12-10T13:02:25Z  10.16.1.12 -> 10.16.4.20:80  1001612  Borran un plano
  PRUEBA  taller: bien
  PRUEBA  oficina: bien
  PRUEBA  agente: bien

contadores de las tres capturas
  0 packets dropped by kernel
```

La nota está ordenada y suena segura. **Tres de las nueve afirmaciones están equivocadas:** los archivos las contradicen o no alcanzan para sostenerlas.

Para cada una que marques, escribí **la evidencia que la refuta**, o la que falta, y **la prueba mínima** que lo resolvería. Para las otras, escribí qué las sostiene. Podés volver a mirar los archivos de la ronda 7.

> **Cierre de la ronda 8**
>
> 1. El filtro ya corta lo de `asistente` a `cobros`, y `cobros` sigue contestando a quien tiene que contestar.
> 2. El sensor nuevo vio la prueba de `agente` en esta ronda.
> 3. Como la prueba de `agente` llegó, un pedido a `/clientes` también llegaría a los avisos.
> 4. Borrar un plano ahora llega a los avisos.
> 5. En la ronda 7, Suricata había guardado la alerta del plano borrado, y el script no la pasó.
> 6. El kernel no descartó nada, así que en las capturas están todos los pedidos de esa mañana.
> 7. En la ronda 7 hubo un pedido a `/clientes`, aunque ningún aviso lo muestre.
> 8. Si mañana se apaga el sensor de `oficina` y el script sigue corriendo, va a salir una `FALLA` de esa zona.
> 9. Si mañana deja de correr el script, va a salir una `FALLA` de las tres zonas.

Con esta nota, el taller va a dejar de mirar la lista todos los días.
