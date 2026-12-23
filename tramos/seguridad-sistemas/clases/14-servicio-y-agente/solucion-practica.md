# Una resolución de referencia

El reloj del laboratorio es fijo: tus respuestas tienen que coincidir con estas, renglón por renglón. La única diferencia válida es la de las 10:15 en el modo `retirado`: puede decir «vencido» o «retirado», según el orden de tus pasos.

## 1. Los cuatro permisos

- Para el borrador, el agente usa `prestado`: `sub` es `irupe` y `act` nombra a `agente-riego`.
- No traen `act` el de `irupe`, porque ella actúa por su cuenta, ni el de `turnos`, que es un servicio y también actúa a su nombre.
- `valvulas` nombra a los mismos dos, pero su `aud` es `valvulas`. No sirve para leer una planilla: esta puerta espera `planillas`.
- Irupé puede además escribir y borrar planillas, leer borradores y leer los pagos.

**Lo que esto no demuestra:** que los permisos sean auténticos. `emisor.py` muestra lo que dicen; lo comprueba la puerta.

## 2. Las lecturas

**RFC 8693.**

- Quien recibe el token trata con B: dentro de ese permiso, A no se distingue de B.
- Con delegación, la acción la hace A, representando a B. A conserva su identidad.
- Porque adentro de `act` va solo lo que identifica al actor. El vencimiento, el destinatario y los demás son del token entero.
- El actual es el de más afuera. Los de adentro cuentan por dónde pasó la tarea. Son informativos: **no** se usan para decidir si se cumple un pedido.

**NIST.**

- 01: que un agente se haga pasar por una persona o por una cuenta de servicio.
- 02: se achican. Quien recibe nunca puede pedir más que quien le delegó.
- 03: ninguno.
- 04: que se dé en el momento, por un tiempo limitado y para un destinatario. Si algo se ve raro, hay que poder intervenir, contener o retirar la autorización.

Es un punto de partida: «As a starting point, we have proposed an initial set of ten design tenets». No es una norma.

## 3 y 5. Las diez acciones

| Hora | Con el permiso prestado | Con la cuenta de Irupé |
| --- | --- | --- |
| 10:01 | Se cumple | Se cumple |
| 10:02 | No: `scope`. Falta `pagos:leer` | Se cumple |
| 10:03 | Se cumple | Se cumple |
| 10:05 | No: `scope`. Falta `planillas:escribir` | Se cumple |
| 10:06 | No: `scope`. Falta `planillas:borrar` | Se cumple |
| 10:07 | No: `scope`. Llega a `pagos/jornales.csv` | Se cumple |
| 10:09 | Se cumple | Se cumple |
| 10:11 | Se cumple | Se cumple |
| 10:13 | Se cumple | Se cumple |
| 10:15 | No: `exp`. En la hora exacta ya no vale | Se cumple |

No hacían falta para el borrador las de las 10:02, 10:05, 10:06 y 10:07. Con la cuenta de Irupé se cumplieron las cuatro: leyó los jornales dos veces, publicó una planilla sin que ella la mirara y borró otra.

## 4. La puerta

Una solución, con los seis pasos:

```python
def decidir(campos, accion, archivo, llama, ahora, retirados):
    if ahora >= campos["exp"]:
        return "vencido"
    if campos.get("act"):
        actor = campos["act"]["sub"]
    else:
        actor = campos["sub"]
    if llama != actor:
        return "actor"
    if permiso_que_pide(accion, archivo) not in campos.get("scope", "").split():
        return "permiso"
    if campos["jti"] in retirados:
        return "retirado"
    return "acepta"


def anotar(campos, llama):
    return campos["sub"], llama
```

De las 14 marcas del principio quedan 12 con el paso 2, 11 con el 3, 6 con el 4, una con el 5 y ninguna con el 6. Vale otro orden: cada caso del verificador falla por un solo motivo. Con otro orden, las cuentas del medio cambian.

**Por qué el paso 3 saca una sola marca.** Arregla tres casos. En dos, la respuesta ya está bien y lo que falta es el registro: siguen marcados hasta el paso 5.

**El registro.** Quien llamó y el actor del permiso no coinciden justo cuando alguien presenta un permiso ajeno. Ahí hay que anotar a quien llamó. Si `etiquetas` trae el permiso del agente y el registro dice `hizo agente-riego`, acusa al que no fue.

**Cuatro pedidos que se rechazan**, cambiando una sola cosa del que se acepta. Hay muchos otros:

| Comando | Contesta |
| --- | --- |
| `python pedir.py prestado agente-riego leer planillas/semana-51.csv 10:15` | `vencido` |
| `python pedir.py prestado etiquetas leer planillas/semana-51.csv 10:05` | `actor` |
| `python pedir.py prestado agente-riego borrar planillas/semana-51.csv 10:05` | `permiso` |
| `python pedir.py valvulas agente-riego leer planillas/semana-51.csv 10:05` | `destinatario` |

Con `valvulas`, el registro dice `pidió ?`. La puerta no anota como un hecho lo que dice un permiso que no aceptó como suyo.

**Sin `.split()`** aparece `un permiso para leer solo los títulos`. En un texto, `in` busca un pedazo: `planillas:leer` está adentro de `planillas:leer-titulos`. En una lista, compara cada permiso entero.

**Si te quedó una marca:**

- «a la hora exacta en que vence»: usaste `>` y va `>=`.
- «Irupé lee los jornales con su sesión» o «el servicio turnos…», con un error `KeyError`: diste por hecho que siempre hay `act`.
- «el agente presenta la sesión de Irupé»: miraste el actor solo cuando hay `act`.
- «llama el agente anterior de la cadena»: tomaste el `act` de adentro.
- «un permiso sin scope», con un error `KeyError`: usaste `campos["scope"]`.

## 5. Los registros y el retiro

**Los dos registros.** En `prestado`, los renglones de Irupé son los de las 10:04 y 10:08: `hizo irupe`. Los jornales los leyó ella; el agente lo intentó dos veces y no pudo. En `cuenta`, los doce renglones dicen lo mismo, `pidió irupe`, `hizo irupe`, `s-7`. **No se puede saber** cuáles son de ella ni quién leyó los jornales. Que vos conozcas la lista del agente no cuenta: en un caso real no la tendrías. Los cambios que sobran son la planilla 50, borrada, y la 52, nueva.

**El retiro, sin el paso 6.** Los pedidos de las 10:11 y las 10:13 se aceptan. El de las 10:15 se rechaza por `vencido`. Al agente lo cortó el reloj, cinco minutos después de que Irupé lo retirara.

**Con el paso 6**, los de las 10:11 y las 10:13 salen `retirado`. El borrador queda con lo que se escribió a las 10:03: retirar no lo deshizo.

**El pedido de las 10:15.** El permiso está vencido y retirado a la vez. Las dos respuestas son ciertas, y la puerta contesta la primera que encuentra.

**La frase.** Sin lista, el permiso retirado siguió sirviendo cinco minutos, de las 10:10 a las 10:15. Con lista, nada: el primer pedido después del retiro se rechazó. Si Irupé no se hubiera dado cuenta, lo habría cortado el vencimiento, a las 10:15.

**En el modo `cuenta`** hay que cortar la sesión de Irupé, `s-7`, y se queda ella sin trabajar. También hay que cambiar su contraseña: el agente la tiene.

**Una acción que se acepta y sería un problema.** Hay varias:

- Escribir el borrador con minutos de riego equivocados. La puerta mira qué se hace, no si está bien hecho. Lo nota quien revisa el borrador.
- Leer todas las planillas, una por una. Cada pedido está permitido. Se nota contando pedidos en el registro.
- Pisar un borrador que Irupé ya había corregido. Haría falta guardar la versión anterior.

**Lo que esto no demuestra:** que el agente no tenga otra entrada. Acá la puerta y el agente son el mismo programa, y nada le impediría abrir la carpeta. En un sistema de verdad van separados, y solo la cuenta de la puerta puede leer los archivos. Tampoco probaste cómo muestra el agente quién es: `llama` ya venía comprobado.

## 6. Los globos terráqueos

1. **Correcto.** La última copia de la lista era de las 14:18 (B) y el retiro fue a las 14:20 (C).
2. **Equivocado.** El registro está completo, y el único cambio de la ficha 40 después del retiro es el de las 14:24: lo hizo `agente-fichas` (D). El permiso era de Malena; la acción, no.
3. **Equivocado.** `g-31` vencía a las 14:30 (A) y el pedido fue a las 14:29. Lo rechazó la lista, y el registro lo dice (D).
4. **Sin sustento.** «Pidió malena» muestra a nombre de quién se actuó. Ninguna constancia dice qué le encargó, más allá de ordenar las fichas.
5. **Sin sustento.** `agente-envios` presentó un permiso ajeno (D). Cómo le llegó no consta: pudo copiarlo, recibirlo por error o leerlo en un registro mal hecho.

**Por qué se cumplió el de las 14:24:** el retiro estaba en la lista del emisor y no en la copia que miraba la puerta.

**El arreglo:** que la puerta consulte la lista en cada pedido; un retiro cortaría en el pedido siguiente. También vale copiarla más seguido, si decís cuánto queda abierto: con una copia por minuto, hasta un minuto. Un permiso más corto ayuda y no alcanza: con uno de quince minutos emitido a las 14:15, el de las 14:24 también se cumplía.

**Cómo se comprueba:** retirar un permiso de prueba y pedir algo enseguida, dentro del plazo que prometiste: se rechaza por retirado. Con otro permiso vigente, que nadie retiró, el mismo pedido se acepta. Sin la segunda prueba, una puerta que rechaza todo parecería arreglada.

**Lo que no se puede saber:** qué decía la ficha antes, si la medida se perdió justo a las 14:24, por qué el agente la cambió y cómo llegó `g-31` a `agente-envios`.

El error más tentador es el 3: el pedido fue un minuto antes del vencimiento, y a simple vista parece que lo cortó el reloj.
