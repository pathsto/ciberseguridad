# La guía para la próxima guardia

Caso ficticio. Alguien dejó esta guía para quien cuide el sistema de la radio. El programa del estudio y el de la fonoteca corren en dos equipos con Linux, unidos por un router. No hay filtros. El estudio pone un plazo de cinco segundos para todo. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué correrías y qué esperás ver. Para las correctas, escribí qué la sostiene.

> **Guía de conexiones de la radio**
>
> 1. Si `connect` termina bien y después no llega ninguna respuesta, el programa de la fonoteca puede estar trabado sin haber llamado a `accept`.
> 2. Si `connect` da timeout, el SYN no llegó a la fonoteca: hay que revisar la ida.
> 3. Si `connect` da «rechazada», la ruta de ida y la de vuelta andan, aunque el programa de la fonoteca esté cerrado.
> 4. El estudio mandó su SYN con `seq 2000` y un pedido de 40 bytes: el `ack` que confirma el pedido completo es 2041.
> 5. Cuando `recv` devuelve cero bytes, el otro lado terminó de mandar. La conexión sigue ocupando un lugar hasta que este programa también cierre.
> 6. Si en la fonoteca se juntan conexiones en `CLOSE-WAIT`, el estudio se está yendo sin cerrarlas.
> 7. Las `CLOSE-WAIT` se borran solas al minuto, igual que las `TIME-WAIT`.
> 8. Si la fonoteca cerró primero y se la reinicia enseguida, `bind` puede fallar. Si su programa pide siempre `SO_REUSEADDR` antes de `bind`, ese `TIME-WAIT` no lo impide.
> 9. Si en la fonoteca `ss` muestra solo `LISTEN` mientras el estudio espera, el SYN todavía puede estar llegando: lo dice una captura.

Quien lea la guía va a decidir con ella qué equipo revisar: lo que no corrijas, lo va a creer.
