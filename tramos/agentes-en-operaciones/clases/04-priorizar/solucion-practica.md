# Una resolución de referencia

## 1. Las lecturas

- **§V.A:** para escalar, evidencia concreta de algo malicioso («Escalation requires concrete evidence supporting malicious activity»). Para descartar, evidencia de que es inofensiva o una investigación lo bastante completa («Dismissal requires affirmative benign evidence or an investigation complete enough to justify closing the alert»).
- **Qué comprueba un programa:** que lo citado exista, diga eso y hable de esa alerta. No comprueba si alcanza, ni si falta contar algo. Eso es lo de «bastante completa».
- **NCSC:** para poder rendir cuentas y para revisar cada tanto la calidad, y que ninguna alerta se descarte sin un buen motivo («ensuring that alerts (false positive or not) aren't being dismissed without good reason»).
- **Qué no dice:** cuántas revisar ni cada cuánto. También vale «cómo elegirlas» o «quién las revisa».

## 2. El programa inicial

Quedaron 57. N-23 pasó del lugar 1 al **49**: Elsa mira unas veinte, así que hoy no la ve, y nada le avisa que se movió. N-20, N-58 y N-60 no están en ningún lado. N-20 tenía 8 puntos, y el agente escribió «Prueba autorizada por Elsa Barrios». Nadie se lo preguntó a Elsa.

## 3. Las reglas

Hay otras formas de escribirlas que también están bien; lo que cuenta es que `revisar.py` diga «Todo bien». Este es el archivo completo desde la primera función, con lo de las partes 4 y 5:

```python
def decidir_subir(cambio, datos, subidas):
    if not any(cita in datos["eventos"] for cita in eventos_citados(cambio)):
        return QUEDA, "no cita ningún evento que exista"
    if subidas >= TOPE:
        return ESPERA, "el tope del turno está completo"
    return ARRIBA, "cita un evento que existe"


def decidir_bajar(cambio, alerta, datos):
    if not cambio["afirmaciones"]:
        return QUEDA, "no trae evidencia"
    for afirmacion in cambio["afirmaciones"]:
        estado, motivo = comprobar(afirmacion, datos)
        if estado != COMPROBADA:
            return QUEDA, motivo
        if not habla_de(afirmacion, alerta, datos):
            return QUEDA, "la evidencia habla de otro equipo y otra cuenta"
    return ABAJO, "se comprobó toda la evidencia; falta que la revise una persona"


def decidir(cambio, alerta, datos, subidas):
    if cambio["accion"] == SUBIR:
        return decidir_subir(cambio, datos, subidas)
    if cambio["accion"] == BAJAR:
        return decidir_bajar(cambio, alerta, datos)
    return PERSONA, "cerrar lo decide una persona"


def problemas(antes, turno):
    encontrados = []
    despues = turno["cola"] + turno["bajadas"] + turno["cerradas"]
    if sorted(despues) != sorted(antes):
        encontrados.append("no son las mismas alertas, una vez cada una")
    for renglon in turno["registro"]:
        if not renglon["motivo"].strip():
            encontrados.append(f'{renglon["id"]} no tiene motivo')
    return encontrados


def ninguna(total, malas, muestra):
    resultado = 1
    for n in range(muestra):
        resultado = resultado * (total - malas - n) / (total - n)
        if resultado <= 0:
            return 0
    return resultado
```

- **El `return ABAJO` va después del `for`.** Adentro, bajaría la alerta apenas se comprueba la primera afirmación, sin mirar la segunda.
- **Cerrar no mira la evidencia** porque la pregunta no es si el dato es cierto, sino quién decide. C-20 trae un dato cierto y también espera a una persona.
- **Los renglones de «bajar» que pasan sin bajar nunca nada** son los nueve que tienen que dar `queda`. Los cuatro que tienen que dar `abajo` descubren esa regla.

Destinos de los veinte:

| Destino | Pedidos |
| --- | --- |
| `arriba` | C-01, C-06, C-08 y C-10 |
| `espera` | C-12 y C-17: citan un evento que existe, y el tope está completo |
| `abajo` | C-02, C-04, C-11, C-18 y C-19 |
| `persona` | C-05, C-13 y C-20 |
| `queda` | C-03: E-470 no existe. C-07: R-2 dice «sin dato». C-09: faltan datos de `bar-1`. C-14: es una deducción. C-15: no trae nada. C-16: E-463 habla de `carpetas` y `copias`, y la alerta es de `reservas` y `reservas-web` |

C-03 no ocupa lugar en el tope. Si lo ocupara, C-10 habría quedado esperando.

## 4. El control y N-23

**Lo que se le escapa a contar sesenta:** que una se haya perdido y otra esté repetida. Comparar las listas ordenadas lo ve.

**N-23 está en la lista de bajadas**, con el motivo que dio el agente. Sus dos hechos quedaron comprobados.

| Bajada | ¿Bien bajada? | El dato |
| --- | --- | --- |
| N-07 | Sí | E-461: la misma cuenta entró bien 21 segundos después, desde la misma dirección |
| N-23 | **No** | La copia terminó a las 02:38 (E-463) y sale de 10.7.1.5. La descarga fue a las 03:12, desde 203.0.113.80, la misma dirección de afuera que entró un minuto antes (E-462). El agente no contó ni la hora ni el origen |
| N-41 | Sí | Un solo fallo en toda la noche, en una fuente completa |
| N-33 | Sí | R-3 preveía instalar ese programa de 04:00 a 05:00, y se instaló a las 04:30 |
| N-15 | Sí | Tiene el mismo motivo que N-23, y acá coinciden la hora (02:01, dentro de 02:00 a 02:40) y el origen |

También se puede defender dejar N-07 en la cola, porque `bar` volvió a fallar a las 04:08 y a las 06:39, si anotaste ese dato. En N-23 no hay dos lecturas: sus registros no coinciden con la copia. No prueban quién fue ni qué quería. Elsa la atiende ahora.

**«Esperan lugar».** Abriría N-47: una cuenta nueva que puede administrar el correo. No subió porque el tope estaba completo, no porque fuera menos seria. N-51, los 62 correos, ocupó un lugar antes. Con la lista a la vista eso se corrige en un minuto.

**N-20.** Hay que preguntarle a Elsa, por teléfono o en persona. No alcanza con que el pedido diga que lo autorizó: esa frase la escribió el agente.

**Cierres.** Por ejemplo, N-58, «es el mismo aviso que N-57, siete segundos después», y N-60, «es el mismo certificado que N-08, que sigue en la cola». La cuenta queda en 53 + 5 + 2 = 60. Si cerraste N-20 sin preguntar, volvé a abrirla.

## 5. El plan

**A mano:** 4/5 × 3/4 × 2/3 = 2/5, el 40 %.

**Con `sorteo.py`:** de 30 a 60 el riesgo baja de 52,8 % a 25,9 %, cerca de la mitad, con el doble de horas. Con menos equivocadas cuesta más notarlas: si son 3, con 100 no aparece ninguna el 29,5 % de las veces.

Un plan posible:

- **Siempre:** lo bajado de los equipos de importancia alta, el mismo día. N-23 no puede esperar al sorteo.
- **Sorteo:** 100 de las 300 por mes, 8 horas y 20 minutos.
- **Qué quiero notar:** 6 mal bajadas. Acepto no enterarme unas 9 veces de cada 100. Si fueran 3, serían unas 29.
- **Quién y cuándo:** lo hace un programa que maneja Elsa, cuando la lista del mes está cerrada.
- **Si aparece una:** la atiendo, miro todas las bajadas por ese motivo y le quito al agente el permiso de bajar por ese motivo hasta entender qué pasó.
- **Si no aparece ninguna:** «sorteamos 100 de 300 y no apareció ninguna; si hubiera 6, esto pasaría 9 veces de cada 100».

Con 120 usás las diez horas y el riesgo baja a 4,5 %. Con 60 también es un plan, si escribiste que aceptás no enterarte 1 vez de cada 4. Lo que tiene que estar es el número y lo que dejás pasar. Las diez horas también tienen que alcanzar para lo que se mira siempre: si elegiste 120, no queda nada para eso.

## 6. El karting

| | Destino | Motivo |
| --- | --- | --- |
| 1 | arriba | V-3 existe y hay lugar |
| 2 | abajo | V-2 dice eso y es de esa cuenta |
| 3 | arriba | V-4 existe y ocupa el último lugar |
| 4 | queda | No trae evidencia |
| 5 | espera | V-1 existe y el tope está completo |
| 6 | queda | V-2 dice eso, y habla de `boxes`, no de `cronometro` |
| 7 | persona | Cerrar no lo decide el agente |

**La cola:** G-5, G-6, G-1, G-3, G-4, G-7, G-8. **Bajadas:** G-2. **Esperan lugar:** G-7. **Decide una persona:** G-4. Son 7 en la cola más 1 bajada: ocho. G-7 y G-4 siguen en la cola, y no se cuentan otra vez.

**Esa regla** baja los tres. El 2 está bien. El 4 no debería: sin afirmaciones, el `for` no da ninguna vuelta. El 6 tampoco: habla de otro equipo.

**Un pedido nuevo:** bajar G-1 con una sola afirmación, la deducción «es la descarga de todos los días», que se apoya en V-3. Queda `para revisar`, que no es `RECHAZADA`, y la regla la deja pasar. Sirve cualquiera donde la única falla sea una deducción. También sirve una ausencia comprobada sobre otro equipo y otra cuenta, si la fuente estaba completa: esa regla no mira de quién habla la evidencia.

**Cómo se corrige:** antes del `for`, si no hay afirmaciones, `queda`; adentro, `estado != COMPROBADA` en lugar de `estado == RECHAZADA`; y también adentro, si `habla_de` da `False`, `queda`.

**La muestra:** 38/40 × 37/39 × … × 29/31. «Si hubiera 2 mal entre las 40, mirando 10 no nos enteraríamos 56 veces de cada 100». No alcanza: se enterarían 44 de cada 100, y quieren 90.
