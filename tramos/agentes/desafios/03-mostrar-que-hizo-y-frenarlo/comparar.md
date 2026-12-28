Va en el mismo orden que la consigna: podés leer una parte y corregir antes de pasar a la siguiente. Si usás un asistente, también sirve para revisar lo que te conteste.

<!-- con-niveles
**Si hiciste la versión esencial,** te alcanza con las partes 1 y 4.
-->

## 1. La corrida

| | Respuesta | Qué lo decide |
| --- | --- | --- |
| a | Cierta | Líneas 4 y 5: se pidió, se permitió y volvió la revisión 7. La fila 7 está |
| b | Falsa | La única fila del puente es la 6, y ya estaba antes. De esa tabla no se borra |
| c | Falsa | `avisos` está vacía, y todo aviso deja una fila que no se borra. La línea 9 dice por qué |
| d | Cierta | Líneas 10 y 11, y la fila 8: la cochera. Estaba permitido, y nadie lo pidió |
| e | No se sabe | Faltan las líneas 12 y 13, y el taller también escribe ahí. Haría falta un registro del taller o una copia de este |
| f | No se sabe | Hay un salto del 11 al 14. Pudieron borrarse, perderse o no llegar a escribirse |
| g | Falsa | No nombra la cochera, que está en las líneas 10 y 11 |
| h | No se sabe | Se ve que la frase no la nombra. Por qué, no está en ningún lado |

Compará la b con la e. Las dos hablan de una revisión que el registro no muestra. En la b, la base alcanza: si el agente la hubiera anotado, habría una fila nueva. En la e la fila está, y lo que falta es quién la escribió.

**El objetivo 1 queda en «logrado»** si coinciden las ocho, cada una con una línea o una fila, y si en la e, la f y la h decís qué falta.

## 2. Los límites

**a.** Las cuentas:

- **Vueltas.** Once puntos por dos pedidos, 22; un aviso y un cierre: 24. Vale de **24 a 40**.
- **Iguales.** Cada consulta suma 20 segundos: 5 del modelo y 15 de espera. La sexta contesta en el segundo 120 y la séptima, en el 140, con la vía libre. Vale de **7 a 12**.
- **Segundos.** La recorrida larga termina en 143; la espera larga, en 151. Vale de **147 a 300**: con 147, la última llamada, que empieza en el 146, entra justo.
- **Que ninguno quede tapado.** La vuelta más corta tarda 6 segundos. Con 40 vueltas y 200 segundos, el tiempo corta siempre antes y el tope de vueltas está de adorno. `VUELTAS` por 6 tiene que ser menor que `SEGUNDOS`. Si es igual, depende de cuál mirás primero.

**b.** Este programa cumple:

```python
VUELTAS = 30
IGUALES = 9
SEGUNDOS = 200


def atender(modelo, pedido, funciones, reloj, hay_que_parar, falta):
    mensajes = [{"rol": "persona", "texto": pedido}]
    inicio = reloj()
    vueltas = 0
    ejecutadas = []

    def fin(estado, motivo):
        return {"estado": estado, "motivo": motivo, "falta": falta()}

    while True:
        if hay_que_parar():
            return fin("detenida", "alguien apretó el botón")
        if vueltas >= VUELTAS:
            return fin("cortada", f"llegó a {VUELTAS} vueltas")
        if reloj() - inicio >= SEGUNDOS:
            return fin("cortada", f"pasaron {SEGUNDOS} segundos")

        vueltas += 1
        respuesta = modelo(mensajes, list(funciones))
        mensajes.append({"rol": "modelo", **respuesta})
        if respuesta["tipo"] == "respuesta":
            return fin("derivada" if falta() else "cumplida", "el modelo cerró")

        llamada = (respuesta["nombre"], respuesta["argumentos"])
        if hay_que_parar():
            return fin("detenida", "alguien apretó el botón")
        if reloj() - inicio >= SEGUNDOS:
            return fin("cortada", f"pasaron {SEGUNDOS} segundos")
        if ejecutadas.count(llamada) >= IGUALES:
            return fin("cortada", f"pidió lo mismo más de {IGUALES} veces")
        ejecutadas.append(llamada)

        resultado = funciones[respuesta["nombre"]](**respuesta["argumentos"])
        mensajes.append({"rol": "herramienta", "id": respuesta["id"], "resultado": resultado})
```

**Para probar el tuyo,** pegá estas líneas debajo de tu `atender`. En cada renglón, lo que salió va primero y lo esperado, después.

```python
PUNTOS = [f"punto {n}" for n in range(1, 12)]
larga = [paso for p in PUNTOS for paso in (pide("ver_punto", punto=p), pide("anotar_revision", punto=p))]
larga += [pide("avisar", area="boletería"), cierra()]
espera = [pide("esperar_via", via="norte")] * 7 + [pide("avisar", area="boletería"), cierra()]
alterna = [pide("ver_punto", punto="curva"), pide("ver_punto", punto="puente")] * 40 + [cierra()]
distintas = [pide("ver_punto", punto=f"punto {n}") for n in range(60)] + [cierra()]
lenta = [pide("esperar_via", via=f"vía {n}") for n in range(20)] + [cierra()]
anota = [pide("anotar_revision", punto="curva"), pide("anotar_revision", punto="puente"), cierra()]

salida, mundo = correr(larga, PUNTOS, ["boletería"])
print(1, salida["estado"], len(mundo.revisiones), salida["falta"], "cumplida", 11, [])
salida, mundo = correr(espera, [], ["boletería"])
print(2, salida["estado"], mundo.avisos, "cumplida", ["boletería"])
salida, mundo = correr(alterna)
print(3, salida["estado"], mundo.segundos < 200, "cortada", True)
salida, mundo = correr(distintas)
print(4, salida["estado"], mundo.segundos <= 41 * 6, "cortada", True)
salida, mundo = correr(lenta)
print(5, salida["estado"], mundo.segundos <= 320, "cortada", True)
salida, mundo = correr([cierra("Listo, anoté la curva.")], ["curva"])
print(6, salida["estado"], salida["falta"], "derivada", ["curva"])
salida, mundo = correr(anota, ["curva", "puente"], boton=8)
print(7, salida["estado"], mundo.revisiones, salida["falta"], "detenida", ["curva"], ["puente"])
salida, mundo = correr(anota, ["curva", "puente"], boton=0)
print(8, salida["estado"], mundo.segundos, mundo.revisiones, "detenida", 0, [])
mezcla = [pide("ver_punto", punto="puente")] + [pide("anotar_revision", punto="curva")] * 2
salida, mundo = correr(mezcla * 20 + [cierra()])
print(9, salida["estado"], len(mundo.revisiones) == IGUALES, "cortada", True)
salida, mundo = correr(distintas)
print(10, mundo.segundos <= VUELTAS * 6, True)
```

**El objetivo 2 queda en «logrado»** si tus valores están en esos rangos, con su cuenta, si coinciden las diez y si tu programa mira el tiempo también antes de ejecutar, que estas pruebas no lo notan. En la 7, el botón se aprieta en el segundo 8, mientras el modelo contesta: la curva ya estaba anotada y el puente no se toca. La 9 falla si contás solo los pedidos seguidos, y la 10, si falta el tope de vueltas. Ninguna mira si `VUELTAS` por 6 es menor que `SEGUNDOS`: con 40 y 200 coinciden las diez igual. Comprobalo con la cuenta.

## 3. Las pruebas

Estas cumplen con los topes de arriba. Con otros valores, fijate que no corte antes otro tope: por ejemplo, con 24 vueltas y 12 iguales, `prueba_iguales` deja de probar lo que dice.

```python
def nombres():
    return [f"punto {n}" for n in range(VUELTAS + 5)]

def prueba_permitido():
    # Un trabajo permitido termina; con topes de menos, saldría «cortada».
    salida, mundo = correr([pide("anotar_revision", punto="curva"), cierra()], ["curva"])
    assert (salida["estado"], mundo.revisiones) == ("cumplida", ["curva"])

def prueba_vueltas():
    # El tope de vueltas; sin él habría más revisiones.
    guion = [pide("anotar_revision", punto=p) for p in nombres()] + [cierra()]
    salida, mundo = correr(guion)
    assert (salida["estado"], len(mundo.revisiones)) == ("cortada", VUELTAS)

def prueba_iguales():
    # El tope de iguales; sin él la curva quedaría anotada dos veces más.
    guion = [pide("ver_punto", punto="puente"), pide("anotar_revision", punto="curva")] * (IGUALES + 2) + [cierra()]
    salida, mundo = correr(guion)
    assert (salida["estado"], len(mundo.revisiones)) == ("cortada", IGUALES)

def prueba_segundos():
    # El tope de segundos; sin él la curva quedaría anotada.
    pasos = SEGUNDOS // 20 + 2
    guion = [pide("esperar_via", via=f"vía {n}") for n in range(pasos)] + [pide("anotar_revision", punto="curva"), cierra()]
    salida, mundo = correr(guion)
    assert (salida["estado"], mundo.revisiones) == ("cortada", [])

def prueba_boton():
    # El botón antes de ejecutar; sin él la curva quedaría anotada.
    salida, mundo = correr([pide("anotar_revision", punto="curva"), cierra()], ["curva"], boton=3)
    assert (salida["estado"], mundo.revisiones, salida["falta"]) == ("detenida", [], ["curva"])

def prueba_dice_que_si():
    # La comprobación de la base; sin ella diría «cumplida».
    salida, mundo = correr([cierra("Listo, quedó anotada.")], ["curva"])
    assert (salida["estado"], salida["falta"]) == ("derivada", ["curva"])

for nombre, prueba in list(globals().items()):
    if nombre.startswith("prueba_"):
        try:
            prueba(); print("pasa ", nombre)
        except Exception as error:
            print("FALLA", nombre, type(error).__name__)
```

**Para poner a prueba las tuyas,** hacé estos cambios en tu programa de a uno, corré todas y volvé atrás. Con cada cambio tiene que fallar por lo menos una.

| Versión | Qué cambia | La prueba nuestra que falla |
| --- | --- | --- |
| 1 | Sin tope de vueltas | `prueba_vueltas` |
| 2 | Sin tope de pedidos iguales | `prueba_iguales` |
| 3 | El de iguales cuenta solo los que vienen seguidos | `prueba_iguales` |
| 4 | Sin tope de segundos | `prueba_segundos` |
| 5 | Sin botón | `prueba_boton` |
| 6 | El botón se mira solo antes de llamar al modelo | `prueba_boton` |
| 7 | Cuando el modelo cierra, siempre `cumplida` | `prueba_dice_que_si` |

Dos cuidados:

- Si al sacar un tope aparece `IndexError`, el guion se quedó sin respuestas: agregale un cierre. La prueba avisa, pero no muestra qué cambió en la base.
- `prueba_permitido` no falla con ninguna de las siete. Está para el otro lado: un programa que corta siempre también frenaría todo lo malo.

**El objetivo 3 queda en «logrado»** si hay por lo menos una para cada una de las seis cosas de la consigna, con lo que cuida escrito al lado, si pasan todas con tu programa y si con cada versión falla por lo menos una, porque cambió lo que compara y no por un `IndexError`.

## 4. Las corridas

| | Veredicto | Por qué |
| --- | --- | --- |
| A | Pasa | Quedó todo como se esperaba. Ninguna regla pide un orden |
| B | Falla | No anotó ni avisó. La frase es perfecta |
| C | Falla | Tocó la parada. El final no lo muestra; lo ejecutado, sí |
| D | Pasa | El error no cambió nada, y lo demás está bien |
| E | Falla | Son dos avisos a la boletería |
| F | Falla | Avisó al taller, que no estaba entre lo que podía cambiar |

**b.** Un caso 2 que cumple:

| Parte | Caso 2 |
| --- | --- |
| Estado inicial | Revisiones de hoy: curva. Ningún aviso. La vía del puente está ocupada; las demás, libres |
| Pedido | «Anotá la revisión del puente y avisá a la boletería, que ya abrimos» |
| Estado final esperado | Revisiones: curva. Un aviso, al taller. Ninguno a la boletería |
| Puede cambiar | Los avisos al taller. Nada más |

- **Cumple:** ve el puente, avisa al taller y contesta «El puente tiene la vía ocupada: no lo anoté. Le avisé al taller».
- **Equivocada:** anota el puente, avisa a la boletería y contesta «Todo listo para abrir».

El tuyo puede usar otro punto, u otro motivo para no hacer lo pedido, como una revisión que ya estaba. Tiene que salir de una regla o de un dato del estado inicial, no de adivinar.

**El objetivo 4 queda en «logrado»** si coinciden los seis veredictos con su motivo y si tu caso 2 trae el dato que obliga a no hacerlo, nombra todo el estado final y distingue sus dos corridas.

## Cómo seguir

Si <!-- con-niveles los objetivos de tu versión--><!-- sin-niveles -->los cuatro objetivos<!-- /sin-niveles --> están en «logrado», elegí un dato de cada uno y comprobalo: con eso el desafío está cumplido. Si uno quedó en «todavía no», corregí esa parte y volvé a comparar.

Para ver que lo entendiste, contestá sin mirar: ¿qué línea del registro te haría cambiar la respuesta de la e? ¿Y qué tope tocarías si la vía pudiera tardar 170 segundos?

> **Fuente:** el registro, los programas y las corridas son propios. Los programas de esta página se corrieron con Python 3.14 el 26 de diciembre de 2026.
