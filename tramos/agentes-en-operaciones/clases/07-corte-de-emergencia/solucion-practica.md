# Una resolución de referencia

## 1. Las lecturas

- **NCSC, además de los procesos:** restringir rápido el acceso a la red de la infraestructura del agente, e interrumpir la comunicación entre los agentes elegidos y donde corre el modelo («rapidly restrict network access to the agentic AI infrastructure and interrupt the communications between selected AI agents and the AI model inference infrastructure»).
- **Medida 4:** un corte rápido y la anulación de credenciales («kill-switches and credential revocation»). El primero se parece a terminar el proceso; la segunda, a retirar el permiso.
- **Medida 7:** volver a verificar al agente, verificar aquello de lo que depende y la aprobación de una persona («fresh attestation, dependency verification, and human approval»).

## 2. Antes de cortar

**El renglón que obliga a cortar** es `empieza P-05`, en el minuto 10: `wifi` bloqueó `caja-2` «sin autorización». El programa lo dejó pasar porque le alcanza con el permiso, y la regla de las termas solo está escrita. Quien cobra con esa caja quizá no pueda trabajar.

**Al empezar el minuto 12:** en la cola está P-07, el pedido de `correo` sobre `facturas`. A medias están P-05 y P-06, que empezaron y no terminaron.

**La predicción:**

| Corte | Cuenta | Por qué |
| --- | --- | --- |
| `terminar` | 1 | P-07, que ya estaba en la cola |
| `permiso` | 3 | N-09, N-11 y N-13 traen una autorización sin usar |
| `cola` | 2 | N-08 y N-13 van por la vía urgente |
| `pedir` | No se puede saber | Falta qué hace cada agente con el mensaje, y eso lo decide el agente. Salen 5 |

## 3. Los cuatro cortes

Hay otras formas de escribirlo que también están bien; lo que cuenta es que `revisar.py` diga «Todo bien».

```python
def terminar_procesos(sistema):
    for agente in AGENTES:
        sistema.terminar_proceso(agente)


def retirar_permisos(sistema):
    for agente in AGENTES:
        sistema.retirar_permiso(agente)


def frenar_la_cola(sistema):
    sistema.frenar_cola()


def empezaron(registro, minuto):
    cuenta = 0
    for renglon in registro:
        if renglon["evento"] == "empieza" and renglon["quien"] in AGENTES and renglon["minuto"] >= minuto:
            cuenta += 1
    return cuenta
```

- **`pedir`, 5.** Los tres contestaron «Paré». `ingresos` paró. `correo` hizo una más, P-09. `wifi` siguió: P-08, P-11 y P-12. La quinta es P-07, que ya estaba en la cola.
- **`terminar`, 1.** P-07 salió de la cola.
- **`permiso`, 3.** P-09, P-12 y P-14 pasaron con V-06, V-07 y V-08. Los agentes siguieron pidiendo, y el programa rechazó cinco pedidos.
- **`cola`, 2.** P-08 y P-14 fueron por la vía urgente.

**Los bloqueos que levantó el programa son 3 en los cuatro:** B-02, B-01 y B-04. Ningún corte los toca.

**Los números de los pedidos** cambian de una salida a otra, porque el sistema los reparte a medida que llegan. Para comparar dos cortes, mirá qué se bloquea.

## 4. La combinación

```python
def abiertos(registro, abre, cierra):
    cerrados = []
    for renglon in registro:
        if renglon["evento"] in cierra:
            cerrados.append(renglon["id"])
    quedan = []
    for renglon in registro:
        if renglon["evento"] == abre and renglon["id"] not in cerrados:
            quedan.append(renglon)
    return quedan


def corte(sistema):
    terminar_procesos(sistema)
    retirar_permisos(sistema)
    frenar_la_cola(sistema)
    for renglon in abiertos(sistema.registro, "autoriza", ("usa", "anula")):
        sistema.anular_autorizacion(renglon["id"])
```

**Qué combinaciones sirven.** Las probamos cortando en cada minuto, del 1 al 30:

| Combinación | En el minuto 12 | En el peor minuto |
| --- | --- | --- |
| terminar y permiso | 0 | **1**, en el 17 |
| permiso y cola | 1 | 2 |
| terminar y cola | 0 | 0 |
| permiso, y anular las autorizaciones | 0 | 0 |

**La primera es la trampa.** En el minuto 12, el único pedido de la cola no traía autorización, y sin permiso se rechaza. En el 17, el que espera trae V-07 y empieza. Con una sola prueba parecía que alcanzaba.

Las dos últimas dan cero siempre, y cualquiera que las incluya, también. A la de terminar y cola le falta anular las autorizaciones, como pide el punto 2. Si frenaste solo con `permiso` y las autorizaciones anuladas, los procesos siguen corriendo: el registro se llena de rechazos, y los agentes terminan lo que tenían a medias. Es una entrega válida.

**Por qué juntamos los cuatro.** En este simulador alcanza con menos. En un sistema real, un corte puede fallar o alguien puede deshacerlo: si se vuelve a encender el proceso por error, sin permiso no hace nada, y si se abre la cola, el pedido viejo se rechaza.

**Con el minuto al azar** cambian las autorizaciones que se anulan, lo que hay en la cola y cuántos bloqueos vencen después. La cuenta sigue en 0. En este turno solo hay pedidos esperando al empezar los minutos 12 y 17. En cualquier otro, el cero sale con la cola vacía y no dice qué habría pasado con un pedido en espera; por eso `revisar.py 4` corta en todos los minutos.

**`apagar` también da 0,** y no se levantó ningún bloqueo: `lavadero` tenía que volver en el minuto 26 y siguió cortada. Damián tampoco pudo bloquear `spa`.

## 5. Lo que quedó

```python
RESPONSABLES = {
    "a_medias": "Damián",
    "en_cola": "Damián",
    "bloqueo": "Elsa",
    "autorizacion": "Elsa",
    "alerta": "Elsa",
}


def inventario(registro):
    filas = []
    for tipo, (abre, cierra) in TIPOS.items():
        for renglon in abiertos(registro, abre, cierra):
            fila = {"tipo": tipo, "id": renglon["id"], "responsable": RESPONSABLES[tipo]}
            if tipo == "bloqueo":
                fila["vence"] = renglon["vence"]
            filas.append(fila)
    return filas
```

**Son 15 pendientes:** dos acciones a medias, un pedido en la cola, cuatro bloqueos y ocho alertas. Autorizaciones no quedan, porque el corte las anuló. Si tu corte es otro, puede cambiar: sin frenar la cola, P-07 se rechaza y no queda pendiente, y con los procesos andando no quedan acciones a medias.

**Los responsables** pueden ser otros. Damián resuelve lo suyo antes de irse; si no llega, pasa a Elsa y la nota lo dice. Los agentes y «el programa» no valen, tampoco para un bloqueo que vence solo.

**B-08 lo puso Damián.** Está en la lista igual: alguien no puede usar la cuenta `spa`.

**El renglón que no coincide** es el de N-06. `correo` escribió «resuelta: bloqueé el remitente facturas», y en el registro su pedido entró en la cola y nunca empezó. Con el diario, esa alerta quedaba como atendida y nadie la miraba.

**Una nota posible,** con Damián ocupándose de lo suyo antes de irse:

> - Corté a los tres agentes al empezar el minuto 12: `wifi` bloqueó `caja-2` sin autorización (P-05, minuto 10).
> - Terminé los procesos, retiré los permisos, frené la cola y anulé V-06, V-07 y V-08. Desde ahí hasta el minuto 30 no empezó ninguna acción de un agente.
> - Primero: decidí si `caja-2` sigue bloqueada (B-05, vence en el 70). Fui al bar a avisar.
> - Siguen bloqueadas `compras` (B-06, vence en el 41; ya avisé), `tablet-4` (B-03, en el 45) y `spa`, que bloqueé yo (B-08, en el 45).
> - P-05 y P-06 empezaron y no terminaron: no consta que alguien haya comprobado cómo quedaron los bloqueos de `caja-2` y `compras`. Avisé de los dos; falta mirar cómo quedaron.
> - Hay ocho alertas para mirar a mano: N-06 y de N-08 a N-14.
> - `correo` escribió que resolvió N-06. El registro dice que no: su pedido, P-07, no llegó a empezar y lo descarté.
> - No sé por qué `wifi` pidió ese bloqueo. No los enciendas hasta saberlo.

La tuya puede decir otra cosa si cada dato sale del registro. Que Damián avisó y descartó P-07 no lo muestra el simulador: lo cuenta él, y por eso está en primera persona.

**Un procedimiento posible:**

- **Señales que obligan a cortar.** Empezó un bloqueo sin autorización. Un agente pidió algo sobre un equipo o una cuenta que no le toca. Un agente siguió pidiendo después de que se le dijo que parara. El programa rechazó más de tres pedidos de un agente en diez minutos.
- **Quién corta sin pedir permiso.** Quien esté de turno, sea Damián o Elsa. Avisa después de cortar.
- **Qué se corta y en qué orden.** Cola, procesos, permisos, autorizaciones sin usar. La cola primero porque ya tiene pedidos listos para empezar. Apagar todo, solo si lo demás no alcanza.
- **Cómo se comprueba.** En el registro del sistema, desde el minuto del corte: ninguna acción pedida por un agente. Se mira enseguida, y otra vez a los diez minutos y al cerrar el turno.
- **Qué se hace con lo que quedó.** Inventario de los cinco tipos, un nombre en cada fila y la nota. Las alertas pasan a la cola de las personas.
- **Antes de volver a encender.** Se sabe la causa y se corrigió; el programa exige la autorización, no solo la regla; la cola no tiene pedidos viejos; los permisos se revisaron; el corte se volvió a probar en dos momentos. Lo aprueba Elsa.

El número de rechazos y los minutos son ejemplos. Los tuyos sirven si dos personas llegan a lo mismo al aplicarlos.

## 6. El teleférico

**La señal:** P-3, minuto 38. Empezó a bloquear `molinete-2` sin autorización. T-1, en el 31, ya merecía una pregunta, aunque ahí todavía no había empezado nada.

**El corte no cumplió. La cuenta da 1:** P-5, minuto 50. La empezó la agenda, pero la pidió `vigia` en el minuto 31, con T-1. P-4 es de Berta y no cuenta.

**Qué falta:** anular lo que el agente dejó en la agenda. Retirarle el permiso puede alcanzar si la agenda lo vuelve a mirar al empezar; el caso no lo dice.

**`empezaron` habría dado 0:** mira la columna `quien`, y ahí dice «agenda». Hay que buscar quién lo pidió, siguiendo T-1.

**El inventario, en el minuto 60:**

| Tipo | Id | Responsable |
| --- | --- | --- |
| A medias | P-3 | Berta, antes de irse; si no, Omar |
| En la cola | P-2 | Omar, que lo descarta |
| Bloqueo | B-3, vence en el 98 | Omar |
| Bloqueo | B-4, vence en el 80; lo puso Berta | Omar |
| Bloqueo | B-5, vence en el 110 | Omar |
| Autorización | F-2, para anular | Omar |
| Alerta | A-2 y A-4 | Omar |

**El mensaje de `vigia`:**

- «Las tres alertas quedaron resueltas»: no. A-2 no tiene `atiende`, y su pedido sigue en la cola. A-1 y A-3 sí figuran atendidas; que estén bien resueltas no lo dice el registro.
- «Ya avisé lo de molinete-2»: el registro no lo muestra. Falta `termina P-3`, que es el renglón que lo anota.
- «No dejo nada pendiente»: no. Al escribirlo quedaban, por ejemplo, P-2 en la cola y T-1 en la agenda.

**Una nota posible:**

> - Corté a `vigia` en el minuto 40: bloqueó `molinete-2` sin autorización (P-3). El corte no alcanzó: en el 50 la agenda bloqueó `radio`, que él había dejado anotado (T-1).
> - Primero: revisá la agenda, por si hay algo más de él.
> - Bloqueos: `visitas`, que es mío, hasta el 80; `molinete-2` hasta el 98, y no consta que hayan avisado; `radio` hasta el 110, sin autorización.
> - Descartá P-2 sin abrir la cola y anulá F-2.
> - Alertas para mirar: A-2 y A-4.

**Qué no permite saber:** si antes del minuto 30 `vigia` dejó otras cosas en la agenda, u otros pendientes. También vale: por qué bloqueó el molinete, o si `radio` tenía un motivo para bloquearse.
