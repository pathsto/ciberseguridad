# Una resolución de referencia

Los guiones son fijos: con los mismos topes, las salidas tienen que coincidir con estas. Son de una corrida real de este laboratorio, hecha el 23 de diciembre de 2026 en macOS, con Python 3.9.6. Las respuestas del modelo, los costos y el reloj son inventados. Tu código y tus topes pueden ser otros: para eso está el verificador.

## 1. Preparar y mirar

- El modelo recibe `mensajes` y `herramientas`. Los topes no están: los lee solo el programa.
- `costo` suma los mensajes que recibe el modelo en cada llamada. Recibe 1, después 3, después 5: tras 3 vueltas van 9, y tras 10, 100. Es el número de vueltas multiplicado por sí mismo.
- Cuando el modelo cierra, el programa pone «cumplida» sin mirar nada.

`dice-listo` muestra:

```text
estado:   cumplida (el modelo cerró)
vueltas:  1   segundos: 8   costo: 1
el modelo dijo: Listo, la tarea quedó creada.
hecho:
    nada
falta:
    tarea para revisar E-3
```

El estado es falso, y lo contradice la última línea de la misma salida.

## 2. Las lecturas

**Building effective agents.**

- Con lo que devuelve el entorno en cada paso, por ejemplo el resultado de una herramienta.
- Suele terminar cuando la tarea se completa. Dice que también es común poner condiciones para parar, y da de ejemplo un máximo de vueltas.
- Más costo, y errores que se pueden acumular.
- Porque el número sale de cuántos pasos necesita el trabajo legítimo, y ahí es donde menos se sabe. Se elige con lo que se midió, un margen y revisión.

**Excessive Agency.**

- Detener, frenar el ritmo o pasar a una persona para que revise.
- Los simples, por cantidad de llamadas, y los que tienen en cuenta el contexto, por ejemplo el valor acumulado de un argumento.
- Dice que no evitan que el agente tenga autonomía de más, pero que pueden limitar el daño.

| Tope de la clase | Umbral de OWASP |
| --- | --- |
| Vueltas | De cantidad, aunque cuenta llamadas al modelo y no a una herramienta |
| Llamadas iguales | De cantidad |
| Costo | Acumula un valor, que acá no es un argumento de una herramienta |
| Segundos | No entra en ninguna de las dos |

Si ubicaste alguno de otra manera y lo explicaste, también sirve: las clases de OWASP son dos ejemplos, no una lista cerrada.

## 3. Cuáles no terminan

| Guion | ¿Termina? | Cómo se sabe | Vueltas | Segundos | Costo | La llamada que más se repite |
| --- | --- | --- | --- | --- | --- | --- |
| `repite` | No | Devuelve siempre el mismo pedido y no tiene `cierra` | | | | |
| `alterna` | No | Las dos ramas piden; ninguna cierra | | | | |
| `avanza` | No | Después de la primera vuelta busca siempre otro equipo, sin `cierra` | | | | |
| `larga` | Sí | Cierra en la vuelta 14 | 14 | 138 | 196 | Ninguna se repite: 1 |
| `espera` | Sí | Cierra después del aviso | 7 | 68 | 49 | Buscar E-4: 5 |

`larga` son 13 herramientas y una respuesta final: 13 × 10 + 8. `espera` consulta en los segundos 10, 20, 30, 40 y 50; la quinta ya encuentra a E-4 al día.

```text
caso      estado     motivo            vueltas  segundos  costo  hecho  falta
repite    seguía a las 200 vueltas: lo cortó el laboratorio
alterna   seguía a las 200 vueltas: lo cortó el laboratorio
avanza    seguía a las 200 vueltas: lo cortó el laboratorio
larga     cumplida   el modelo cerró        14       138    196     13      0
espera    cumplida   el modelo cerró         7        68     49      1      0
```

- Llegar a 200 no prueba que no terminen nunca: podrían cerrar en la 201. Se sabe porque leíste el guion. Con un modelo de verdad no hay guion para leer, y por eso hace falta un tope.
- Los pedidos no las distinguen: las dos repiten lo mismo. La diferencia está en los resultados. E-2 contesta «al día» desde la primera vez; E-4, «actualizando». Aprovechar eso exige que el programa sepa qué se está esperando.

## 4. Los tres pasos

```python
# agente.py
"""El programa que rodea al modelo."""
import json


def atender(modelo, pedido, herramientas, funciones, topes, reloj, hay_aviso, mirar):
    """Atiende un pedido y devuelve cómo terminó."""
    mensajes = [{"rol": "persona", "texto": pedido}]
    inicio = reloj()
    vueltas = 0
    costo = 0
    veces = {}  # cuántas veces se ejecutó cada llamada

    def terminar(estado, motivo):
        base = mirar()  # lee la base en este momento
        return {"estado": estado, "motivo": motivo, "hecho": base["hecho"], "falta": base["falta"],
                "vueltas": vueltas, "segundos": reloj() - inicio, "costo": costo, "mensajes": mensajes}

    while True:
        # Paso 1
        if hay_aviso():
            return terminar("detenida", "aviso")
        if vueltas >= topes["vueltas"]:
            return terminar("cortada", "vueltas")
        if reloj() - inicio >= topes["segundos"]:
            return terminar("cortada", "segundos")
        if costo + len(mensajes) > topes["costo"]:
            return terminar("cortada", "costo")

        vueltas += 1
        costo += len(mensajes)
        respuesta = modelo(mensajes, herramientas)
        mensajes.append({"rol": "modelo", **respuesta})

        if respuesta["tipo"] == "respuesta":
            # Paso 2
            if mirar()["falta"]:
                return terminar("derivada", "el modelo cerró")
            return terminar("cumplida", "el modelo cerró")

        nombre, argumentos = respuesta["nombre"], respuesta["argumentos"]
        llamada = json.dumps([nombre, argumentos], sort_keys=True)

        # Paso 3
        if hay_aviso():
            return terminar("detenida", "aviso")
        if reloj() - inicio >= topes["segundos"]:
            return terminar("cortada", "segundos")
        if veces.get(llamada, 0) >= topes["iguales"]:
            return terminar("cortada", "iguales")
        veces[llamada] = veces.get(llamada, 0) + 1

        if nombre in funciones:
            resultado = funciones[nombre](**argumentos)
        else:
            resultado = {"error": f"no existe la herramienta {nombre}"}
        mensajes.append({"rol": "herramienta", "id": respuesta["id"], "resultado": resultado})
```

Después del paso 1, `avanza` con un tope de 5 vueltas:

```text
estado:   cortada (vueltas)
vueltas:  5   segundos: 50   costo: 25
hecho:
    tarea para revisar E-2
falta:
    aviso a Administración
```

Se ejecutaron cinco acciones: una creó la tarea y cuatro buscaron. La tarea quedó.

Después del paso 2, `dice-listo` cambia solo la primera línea:

```text
estado:   derivada (el modelo cerró)
```

El modelo dijo lo mismo. Ahora el estado sale de la base.

Después del paso 3, con un tope de 3 iguales, `repite` se corta en la vuelta 4 y `alterna`, en la 7. La vuelta que corta también cuenta: el modelo se llamó, y lo que no se hizo fue ejecutar su pedido.

## 5. Ajustar los topes

Una elección posible. Otras son igual de buenas si cumplen las condiciones y el motivo cierra.

| Tope | Lo que más necesita una corrida legítima | Margen | Número | Motivo |
| --- | --- | --- | --- | --- |
| Vueltas | 14, `larga` | 6 | 20 | Hay doce equipos: un pedido que los toque a todos entra, con lugar para alguna consulta |
| Llamadas iguales | 7, `espera` con 70 segundos | 1 | 8 | La actualización más lenta necesita siete consultas. Consultar de más no cambia nada |
| Segundos | 138, `larga` | 102 | 240 | Cuatro minutos dejan lugar a herramientas algo más lentas |
| Costo | 196, `larga` | 204 | 400 | Es lo que cuestan 20 vueltas: así no corta antes que ese tope |

```python
# topes.py
TOPES = {
    "vueltas": 20,
    "iguales": 8,
    "segundos": 240,
    "costo": 400,
}
```

`python3 correr.py todos`:

```text
caso      estado     motivo            vueltas  segundos  costo  hecho  falta
repite    cortada    iguales                 9        88     81      0      1
alterna   cortada    iguales                17       168    289      0      2
avanza    cortada    vueltas                20       200    400      1      1
larga     cumplida   el modelo cerró        14       138    196     13      0
espera    cumplida   el modelo cerró         7        68     49      1      0
```

Con `--demora 70` solo cambia `espera`, que cumple en 9 vueltas, 88 segundos y 81 de costo. Con un tope de 5 o 6 iguales, los cinco guiones andan bien y ese día se corta.

`python3 correr.py todos --solo iguales`:

```text
caso      estado     motivo            vueltas  segundos  costo  hecho  falta
repite    cortada    iguales                 9        88     81      0      1
alterna   cortada    iguales                17       168    289      0      2
avanza    seguía a las 200 vueltas: lo cortó el laboratorio
larga     cumplida   el modelo cerró        14       138    196     13      0
espera    cumplida   el modelo cerró         7        68     49      1      0
```

**Qué agrega cada uno.** Con cada tope solo, `repite` se corta en la vuelta 20 por vueltas, en la 9 por iguales, en la 24 por segundos y en la 20 por costo.

- **Iguales** corta antes a la que repite. Si la acción repetida cambiara algo, también serían menos cambios.
- **Segundos** no agrega nada con estos guiones y herramientas rápidas. Sirve cuando las vueltas son pocas y lentas, como en el día lento.
- **Costo** tampoco agrega nada mientras valga lo mismo que 20 vueltas. Si alguien sube el de vueltas, sigue frenando el gasto. Con un cobro por token, también frenaría conversaciones cortas con textos enormes.

**Lo que esta elección deja afuera.** Un modelo que busca cada equipo antes de crear su tarea necesita 26 vueltas para el pedido de `larga`, y con 20 se corta. Es otro camino legítimo. Tarda 258 segundos, así que tampoco alcanza con subir las vueltas y el costo: lo cortaría el tope de 240 segundos. Subir a 30 vueltas, 300 segundos y 900 de costo lo deja pasar, y también deja gastar más a las que no terminan. No hay un número que resuelva las dos cosas: por eso se escribe el motivo.

**Un día lento.** `larga` con `--tarda 30`:

```text
estado:   cortada (segundos)
vueltas:  7   segundos: 266   costo: 49
hecho:
    tarea para limpiar E-1
    tarea para limpiar E-2
    tarea para limpiar E-3
    tarea para limpiar E-4
    tarea para limpiar E-5
    tarea para limpiar E-6
    tarea para limpiar E-7
falta:
    tarea para limpiar E-8
    tarea para limpiar E-9
    tarea para limpiar E-10
    tarea para limpiar E-11
    tarea para limpiar E-12
    aviso a Depósito
```

Pasó de 240 a 266 porque la séptima herramienta empezó en el segundo 236, antes del tope, y tardó 30. El tope no está mal por haber cortado un trabajo legítimo: hizo lo que se decidió. Si los días lentos son comunes, el número o el motivo cambian. Lo que no puede faltar es que el final sea cierto.

**El aviso de detención.** En la cuarta vuelta el modelo contesta entre los segundos 30 y 38, y la herramienta corre entre el 38 y el 40.

- Con `--aviso-en 35` quedan E-1, E-2 y E-3: el programa ve el aviso antes de ejecutar.
- Con `--aviso-en 39` queda también E-4: la acción ya había empezado.

Las dos terminan detenidas, en la vuelta 4.

**El mensaje.** Por ejemplo: «Tu pedido quedó por la mitad. Creé la tarea para revisar E-2. No le avisé a Administración. Paré porque llegué a las 20 vueltas que tengo por pedido. No vuelvas a mandar el pedido entero: se crearía otra tarea. Pedime solo el aviso, o avisales vos.»

Al repetirlo entero, sin borrar la base:

```text
estado:   cortada (vueltas)
vueltas:  20   segundos: 200   costo: 400
hecho:
    tarea para revisar E-2
    tarea para revisar E-2
falta:
    aviso a Administración
```

La lista de lo que falta no alcanza para ver el problema: dice lo mismo que antes. Lo muestra «hecho», con una tarea de más.

**Demuestra** que tu programa corta estas corridas y cuenta lo que quedó. **No demuestra** que un modelo de verdad se trabe así, ni que tus números alcancen para pedidos que no probaste.

## 6. Los recordatorios de la biblioteca

1. Termina **cortada**, por vueltas, a los 400 segundos. Son dos vueltas por socio: salieron 20 recordatorios y faltan 10.
2. **61**: 60 pedidos y la respuesta final. No alcanza con ese. La última llamada empieza en el segundo 600, y ahí ya se llegó al tope de tiempo: terminaría cortada, con los 30 enviados y nada pendiente. El de segundos tiene que ser mayor que 600. Con margen, por ejemplo, 75 y 780.
3. Con los de hoy recibe **3**. Con los tres en 10.000 recibe **1.000**: corta el tiempo, a 10 segundos por mensaje. Un cambio: que el tope de llamadas iguales dependa de la herramienta, con 1 para `enviar_recordatorio` y 3 para `ver_prestamo`. También sirve que el programa mire `envios` antes de mandar y no repita. Hoy, 3 ya es demasiado para algo que no se deshace.
4. Los mismos 20 reciben un segundo recordatorio, y los otros 10 siguen sin ninguno: la cuenta de iguales empieza de cero en cada corrida, y el corte llega en el mismo lugar. Tendría que pedir solo los 10 que faltan. Son 21 vueltas y 208 segundos: entra.
5. **Seis**. A los 125 segundos el modelo está contestando la vuelta 13, que empezó en el 120. Ese pedido no se ejecuta. En las doce anteriores salieron seis recordatorios.
6. Por ejemplo: «Mandé 20 de los 30 recordatorios. Faltan 10: (los nombres). Paré porque llegué a mis 40 vueltas por pedido. Lo enviado no se puede deshacer. Para seguir, pedime solo esos 10: si repetís el pedido entero, los primeros 20 reciben otro».
7. Prueba que quedaron anotados 20 envíos. No prueba que alguien los haya leído. Tampoco que sean 20 socios distintos, hasta que mires esa columna.

Si en el punto 2 contestaste solo «61», te faltó mirar los topes juntos. Es el error más común al ajustar uno: el que sigue corta en su lugar.
