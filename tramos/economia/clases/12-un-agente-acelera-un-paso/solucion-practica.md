# Una resolución de referencia

Tus frases pueden ser otras. Los números de las partes 2 a 7 tienen que coincidir.

## 1. Los estudios

1. Cuántas piezas se pueden hacer en un tiempo dado.
2. Ganaron un poco de velocidad y perdieron un poco de calidad.
3. Algunas no quisieron participar y otras no anotaron ciertas tareas, porque no querían hacerlas sin IA. Faltan justo los casos donde la IA más ayudaría, así que el estudio probablemente muestra menos aceleración de la que hay.
4. Cree probable que a comienzos de 2026 la IA acelere más que a comienzos de 2025. Dice que sus datos son evidencia muy débil sobre cuánto.

| Estudio | A quiénes y cuándo | Qué midió | Permite | No permite |
| --- | --- | --- | --- | --- |
| Generative AI at Work | 5172 personas que atienden clientes, a medida que recibían el asistente; el resumen no dice cuándo | Casos resueltos por hora | «En ese trabajo, con el asistente se resolvieron en promedio 15 % más casos por hora» | «Cualquier equipo va a gastar 15 % menos» |
| METR, primer estudio | 16 personas con experiencia, en proyectos propios, a comienzos de 2025 | Tiempo por tarea, con sorteo | «En esas tareas y con esas herramientas, tardaron 19 % más y creyeron que tardaban menos» | «La IA hace más lentos a quienes programan» |
| METR, febrero de 2026 | 57 personas, desde agosto de 2025 | Tiempo por tarea, con sorteo, pero con personas y tareas que se fueron | «Es probable que hoy acelere más que a comienzos de 2025, y estos datos no alcanzan para decir cuánto» | «Ahora está probado que acelera un 18 %» |

El informe de 2026 no dice que el primer estudio se haya hecho mal. Dice que pasó otra cosa después: cambiaron las herramientas y el mismo método dejó de servir, porque la gente ya no quería trabajar sin ellas.

## 2. Antes del agente

| Paso | Llegan | Puede | Salen | Cola que queda |
| --- | --- | --- | --- | --- |
| Clasificar | 90 | 120 | 90 | 0 |
| Redactar | 90 | 60 | 60 | 30 |
| Revisar | 60 | 75 | 60 | 0 |
| Enviar | 60 | 200 | 60 | 0 |

**Salen 60 por día** y la cola se junta en redactar:

| Día | Cola de ayer | Llegan | Salen | Queda |
| --- | --- | --- | --- | --- |
| 1 | 0 | 90 | 60 | 30 |
| 2 | 30 | 90 | 60 | 60 |
| 3 | 60 | 90 | 60 | 90 |
| 10 | 270 | 90 | 60 | 300 |

En diez días salieron 600 y esperan 300: son los 900 que entraron.

## 3. El agente redacta

**2.** Salen 90 de clasificar, 90 de redactar, **75** de revisar y 75 de enviar. La cola se mudó a revisar y crece 15 por día:

| Día | Cola de ayer | Llegan | Salen | Queda |
| --- | --- | --- | --- | --- |
| 1 | 0 | 90 | 75 | 15 |
| 2 | 15 | 90 | 75 | 30 |
| 3 | 30 | 90 | 75 | 45 |
| 10 | 135 | 90 | 75 | **150** |

**3.** Lo que puede redactar se multiplicó por 6,7 (400 dividido 60). Lo que sale, por 1,25 (75 dividido 60): un 25 % más.

**4.** Seguirían saliendo 60. A enviar le llegan 60 y ya podía con 200.

**5.** Esperan **450, todos en revisar**. El primer día hay 300 en cola más 90 nuevos: el agente redacta los 390, se revisan 75 y quedan 315. Después crece 15 por día: 315 más 9 por 15 son 450. También sale con la cuenta total: 300 que esperaban más 900 que entraron menos 750 que salieron. El agente vació una cola en un día y la dejó entera adelante de la persona siguiente.

## 4. Revisar lleva más

**2.** 375 dividido 7 son 53,57: **53 enteras por día**. Salen 53, menos que los 60 de antes. La cola crece 37 por día y a los diez días esperan **370**. Si trabajaste con decimales, 53,6 y unos 364: el resultado es el mismo.

**3.** **Más de 6,25 minutos:** 375 dividido 60. Con 6,25 justos se revisan 60, igual que antes. Con 6,35 se revisan 59.

**4.** Con 375 dividido 90, unos 4,16 minutos o menos. Ni siquiera los 5 de antes alcanzaban.

## 5. Tres cambios

| Cambio | Se revisan | Salen | Cola a los diez días | Qué se gana | Qué se arriesga |
| --- | --- | --- | --- | --- | --- |
| Ninguno | 53 | 53 | 370 | Todo lo que sale fue revisado | Los pedidos esperan cada día más |
| A | 90 | 90 | 0 | Sale todo y todo revisado | No se sabe si quien ayuda encuentra los mismos errores, y no hace otra cosa en ese tiempo |
| B | 45 | 90 | 0 | Sale todo sin sumar a nadie | Se dan permisos de más que nadie miró |
| C | 53 | 53 | 0 | Nadie espera adentro del proceso | Los otros pedidos esperan afuera, donde no se los cuenta |

En A se pueden revisar 53 más 42, 95, y entran 90. En B, 45 por 7 son 315 minutos: entran en 375.

**3.** Faltan 90 menos 53, 37 respuestas: **259 minutos**. Tiene 300.

**4.** 20 de 200 es un 10 %. De los 45 sin revisar de cada día, unos 4 o 5 tendrían un permiso de más: **unos 45 en diez días**. Es un promedio, no una cantidad segura, y depende de que los pedidos nuevos se parezcan a los de la prueba.

**5.** 37 por día, **370**. No terminó más: 53 por día, igual que sin cambios. La cola no desapareció, se dejó de contar. Puede servir por un tiempo, si se avisa y se dice cuándo volver.

**6.** Por ejemplo, revisar siempre los 25 de sueldos y datos de clientes, y sortear 28 de los otros 65. Son 53 y 371 minutos. Quedan 37 sin revisar, ninguno de los más delicados. Si el agente se equivoca igual en todos los tipos de pedido, serían unos 37 permisos de más en diez días, contra 45 con el sorteo. Nadie midió si se equivoca más en los delicados. Todavía puede salir un permiso de más en esos 37, y si alguien clasifica mal un pedido delicado, entra en el sorteo. Otra regla vale si entra en los 375 minutos y dice qué deja sin mirar.

**7.** Una respuesta defendible: A, porque es la única en la que sale todo y todo revisado. Cambiaría si una prueba con errores puestos a propósito mostrara que quien ayuda encuentra muchos menos, o si sus 300 minutos hicieran falta en otra tarea. También se puede defender la muestra de la pregunta 6, si se acepta por escrito el riesgo que deja. Lo que no se sostiene es elegir C porque «baja la cola», ni B sin decir que salen errores.

## 6. El gasto

| Situación | Gasto por día | Salen | Gasto por pedido |
| --- | --- | --- | --- |
| Antes del agente | 360 | 60 | 6,00 |
| Con agente, 5 minutos | 400 | 75 | 5,33 |
| Con agente, 7 minutos | 400 | 53 | 7,55 |
| Con agente, 7 minutos y A | 400 | 90 | 4,44 |

**2.** Por día no se gasta menos en ninguna: siempre son 40 más. Cada pedido cuesta menos con 5 minutos y con el cambio A. Con 7 minutos y sin cambios se gasta más y se termina menos.

**3.** 310 por día y 5,85 por pedido. El gasto baja, porque se dejó de pagar algo. Pero salen 53, menos que antes; la cola sigue creciendo 37 por día; y A ya no se puede hacer, porque era esa persona la que ayudaba. La cuenta tampoco muestra qué le pasa a ella ni quién redacta si el agente falla.

## 7. Los avisos de fallas

**Conviene la media jornada para corregir:** se corrigen 12 por día en vez de 8.

| | Salen por día | Cola en reproducir a los diez días | Cola en corregir a los diez días |
| --- | --- | --- | --- |
| Hoy | 8 | 80 | 40 |
| Con el agente | 8 | 0 | 120 |
| Con la media jornada | 12 | 80 | 0 |

**Qué es cierto en la nota.** La cola que más crece hoy es la de reproducir: 8 por día contra 4 en corregir. También es cierto que el agente reproduce lo que harían varias personas: 100 contra 12. De ahí no sale que se gaste menos.

**Qué no.** El paso que decide cuántas salen es corregir, que puede con 8. La cola más larga no siempre está en el paso más lento: acá reproducir recibe 20 y ya frena una parte antes de que llegue. Con el agente se siguen corrigiendo 8 y los mismos 120 avisos esperan, todos en corregir. El gasto sube 100 por día: la nota no dice que se deje de pagar nada.

**Qué se gana igual con el agente.** Se sabe el mismo día qué fallas se comprobaron, y se puede corregir primero la más grave. Si eso importa más que la cantidad, es una razón para elegirlo, y hay que decirlo así.

**Qué lo daría vuelta.** Que corregir ya pudiera con más de 12 por día. Por ejemplo, con 18: hoy saldrían 12, porque frenaría reproducir, y con el agente, 18. Otra respuesta válida: que más de un tercio de los avisos resultara falso al reproducirlos. A corregir le llegarían menos de 8 y le sobraría tiempo. Cualquier otro dato vale si trae un número y la cuenta que lo muestra.

## Comprobarlo con un programa

Es optativo. Este programa de Python recorre los cuatro pasos día por día y se detiene si un renglón no cierra:

```python
def proceso(entran, puede, dias=10, colas=(0, 0, 0, 0)):
    colas = list(colas)
    empezaron = sum(colas)
    terminados = 0
    for dia in range(dias):
        llegan = entran
        for paso in range(len(puede)):
            ayer = colas[paso]
            salen = min(ayer + llegan, puede[paso])
            colas[paso] = ayer + llegan - salen
            assert ayer + llegan == salen + colas[paso]
            llegan = salen
        terminados += llegan
    assert empezaron + entran * dias == terminados + sum(colas)
    return terminados, colas

print("antes", proceso(90, (120, 60, 75, 200)))
print("agente, 5 min", proceso(90, (120, 400, 75, 200)))
print("agente con cola", proceso(90, (120, 400, 75, 200), colas=(0, 300, 0, 0)))
print("agente, 7 min", proceso(90, (120, 400, 375 // 7, 200)))
print("cambio A", proceso(90, (120, 400, 375 // 7 + 300 // 7, 200)))
print("fallas, hoy", proceso(20, (25, 12, 8, 30)))
print("fallas, agente", proceso(20, (25, 100, 8, 30)))
print("fallas, corregir", proceso(20, (25, 12, 12, 30)))
```

Guardalo como `proceso.py` y corré `python3 proceso.py`. En Python, `//` divide y se queda con la parte entera. Esta es la salida que dio en macOS, con Python 3.14.3. Primero va lo terminado en diez días y después las cuatro colas:

```text
antes (600, [0, 300, 0, 0])
agente, 5 min (750, [0, 0, 150, 0])
agente con cola (750, [0, 0, 450, 0])
agente, 7 min (530, [0, 0, 370, 0])
cambio A (900, [0, 0, 0, 0])
fallas, hoy (80, [0, 80, 40, 0])
fallas, agente (80, [0, 0, 120, 0])
fallas, corregir (120, [0, 80, 0, 0])
```
