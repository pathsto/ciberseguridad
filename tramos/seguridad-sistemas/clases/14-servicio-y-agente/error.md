# La guía para sumar otro agente

Caso ficticio. El vivero va a sumar `agente-pedidos`, que arma pedidos de semillas a nombre de Teo, el que riega. Va a usar una puerta como la que completaste, con los seis pasos hechos. Alguien le pidió a un asistente una guía. La guía está escrita para esta clase. Es ordenada y suena segura. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: un comando del laboratorio y qué esperás que dé. Para las correctas, escribí qué las sostiene. No hace falta correr nada: alcanza con escribir la prueba.

> **Guía para `agente-pedidos`**
>
> 1. En el permiso, `sub` nombra a Teo y `act` nombra a `agente-pedidos`; la puerta compara al de `act` con quien llama.
> 2. Un permiso retirado deja de servir en ese momento: al retirarlo, su firma ya no pasa.
> 3. Un pedido que la puerta rechaza por falta de permiso también va al registro.
> 4. Como el agente actúa a nombre de Teo, puede leer todo lo que Teo puede leer.
> 5. Un permiso con destinatario `valvulas` no sirve para `planillas`, aunque lo haya firmado el mismo emisor.
> 6. El servicio `turnos` trabaja por su cuenta, y por eso su permiso no trae `act`.
> 7. Que el registro diga «pidió teo» no prueba que Teo haya pedido esa acción en particular.
> 8. Si hay un `act` adentro de otro, decide el de más adentro, que es donde empezó la tarea.
> 9. Para rechazar un pedido, a la puerta le alcanza con mirar el pedido, el permiso, la hora, la lista de retirados y quién llama; no necesita saber por qué lo hizo el agente.

Quien sume a `agente-pedidos` va a seguir la guía al pie de la letra: lo que no corrijas, lo va a hacer.
