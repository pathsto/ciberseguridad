# Solución: cuántas entran en un turno

Tus palabras, tus predicciones, tu regla y tu tope pueden ser otros. Las cuentas tienen que dar lo mismo.

## 1. Las dos lecturas

- **CoVe** gastó más tokens en todas las comparaciones y quedó última o anteúltima: «ranks last or second to last».
- **Sí, hay.** Self-Consistency gastó entre 4 y 11 veces lo que Direct-Prompt y tuvo un F1 más alto en cuatro de seis: «it has the higher F1 score in four of the six pairs». Mirando las cinco formas juntas, gastar más no vino con mejores decisiones.
- **No lo dicen** porque las formas de trabajar cambian en más de una cosa: «The configurations differ in control flow and revision procedure».
- **OWASP** pide limitar tokens, costo, reintentos y cadenas de herramientas: «Enforce token, cost, retry, and tool-chain limits».

## 2 y 3. Un día común

- Cada alerta: 2 + 6 ÷ 5 = **3,2 minutos**.
- A mano entran 480 ÷ 6 = **80**, y quedan 40 por día. Con el agente entran 480 ÷ 3,2 = **150**.
- Las 120 llevan 120 × 3,2 = **384 minutos**. Sobran 96.
- **Límite de revisión:** 480 ÷ 120 − 1,2 = **2,8 minutos**.
- **Límite de alertas:** **150**.

El agente también ahorra 6 − 3,2 = 2,8 minutos por alerta. Que dé igual que el límite es casualidad: son dos cuentas distintas.

En la última tabla, con 2,8 minutos entran justo 120 y con 3 entran 114. Con 4,8 el agente lleva lo mismo que a mano, 6 minutos, y desde ahí conviene no usarlo si lo único que se busca es tiempo.

Una forma de escribir las tres cuentas y una regla:

```python
def por_alerta(revisar, a_mano, cada):
    return revisar + a_mano / cada


def tope_revisar(turno, llegan, a_mano, cada):
    return turno / llegan - a_mano / cada


def no_cierran(dias):
    fallan = []
    anterior = None
    for d in dias:
        entro = d["esperaban"] + d["entraron"]
        salio = d["atendidas"] + d["cerradas"] + d["quedan"]
        if entro != salio:
            fallan.append(d["dia"])
        elif anterior is not None and d["esperaban"] != anterior["quedan"]:
            fallan.append(d["dia"])
        anterior = d
    return fallan


def regla(alerta):
    return (-alerta["importancia"], alerta["dia"], alerta["hora"])
```

La tuya puede ser distinta: vale si `revisar.py` dice «Todo bien». El error más común en `no_cierran` es olvidarse de las cerradas.

**Sin correr nada:** no cierran el día 2, porque 10 + 90 = 100 y del otro lado hay 40, y el día 3, porque empieza con 5 y el anterior había dejado 0.

## 4. El pico

```text
1. Revisar más rápido
300 alertas en 480 minutos: 1,6 para cada una. Rehacer una de cada 5 lleva 1,2. Para revisar quedan 0,4.
Prueba guardada, con 40 propuestas del agente ya investigadas. Ocho estaban mal.
  a 2 minutos cada una: encontró 8 de las 8 malas
  a 0,4 minutos cada una: encontró 3 de las 8 malas

2. Cerrar lo que sobra
        día  esperaban   entraron  atendidas   cerradas     quedan
          1          0        120        120          0          0
          2          0        300        150        150          0
          3          0        120        120          0          0
          4          0        120        120          0          0
          5          0        120        120          0          0
          6          0        120        120          0          0
          7          0        120        120          0          0
La cuenta cierra los siete días.

3. Dejarlo en espera
        día  esperaban   entraron  atendidas   cerradas     quedan
          1          0        120        120          0          0
          2          0        300        150          0        150
          3        150        120        150          0        120
          4        120        120        150          0         90
          5         90        120        150          0         60
          6         60        120        150          0         30
          7         30        120        150          0          0
La cuenta cierra los siete días.
```

- **Más rápido.** 480 ÷ 300 = 1,6 minutos para cada una, y rehacer se lleva 1,2. Quedan 0,4: unos 24 segundos. En la prueba, a 2 minutos no se escapó ninguna de las 8 malas; a 0,4 se escaparon 5. Con 60 malas serían unas 37 aceptadas: 60 × 5 ÷ 8 = 37,5. Sale de ocho casos, así que es una idea del tamaño y no una medida.
- **Con mejores números.** 0,4 + 6 × 3 ÷ 40 = 0,85 minutos. Es menos de 1,6 porque se rehicieron 3 y no 8. No es una buena noticia: las otras cinco siguen mal, y ahora están aceptadas.
- **Cerrar lo que sobra.** Hay que mirar «cerradas»: 150 que nadie vio. La cuenta cierra porque están anotadas aparte.
- **En espera.** Quedan 150, 120 y 90 los días 2, 3 y 4. La cola llega a cero al terminar el día 7: se recuperan 30 por día. Con 30 falsas más por día no quedaría ningún lugar libre, y la cola se quedaría en 150.
- **A mano no se vacía.** Entran 80 y llegan 120: crece 40 por día.

## 5. La regla

**Las diez, a mano.** Por importancia y después por hora entran N-08, N-06, N-10, N-01 y N-02. N-07 espera. Por orden de llegada entran de N-01 a N-05, y esperan las dos reales. Ninguna de las dos reglas mira el texto.

**Qué pasa con las cuatro reales del día 2,** según la regla y a quién apunta el ruido:

| Regla | Ruido en `consultas` | Ruido en `caja` | Espera más larga |
| --- | --- | --- | --- |
| Por llegada: `(alerta["dia"], alerta["hora"])` | 1 de 4 | 1 de 4 | 1 día |
| Por importancia, la de arriba | 3 de 4 | **0 de 4** | 2 días |
| Primero las 20 primeras de cada equipo, y después por importancia: `(alerta["repetida"] > 20, -alerta["importancia"], alerta["dia"], alerta["hora"])` | 3 de 4 | 3 de 4 | 5 días |

Las columnas del medio dicen cuántas se atienden el mismo día 2. En los seis casos, las que faltan se atienden después, porque quedaron en la cola. Si se cerrara lo que sobra, no las vería nadie.

- **Por importancia** anda bien hasta que quien ataca apunta a la caja: las 180 falsas pasan a ser las más importantes.
- **Las 20 primeras de cada equipo** frena eso. La real que viene del equipo inundado va al fondo, y hay alertas que esperan cinco días. `alerta["repetida"] > 20` da `False` o `True`, y `False` va primero.
- **Por llegada** es la que menos hace esperar y la que más depende de a qué hora mandan el ruido.

No hay una ganadora: cada una elige qué deja para el final. Cambiarla después de ver la salida está bien, y se anota: estas cuatro ya las viste, así que «3 de 4» no dice cómo le va a ir con otro pico.

**Una regla para el día de pico:**

> Se aplica si esperan más de 150 entre las de ayer y las nuevas.
> Orden: primero las 20 primeras de cada equipo; adentro, por importancia y por llegada.
> No se revisa en menos de 2 minutos y no se cierra nada sin mirar.
> Al terminar, Elsa deja escrito cuántas quedan, de qué equipos y desde cuándo espera la más vieja.
> Si una espera más de dos días o la cola no baja en dos turnos, pide otra persona o más horas.

## 6. El tope

```text
Día 2: 300 alertas, 3 créditos por propuesta

      tope   gastado  propuestas  con agente    a mano  atendidas    quedan  sin propuesta
       360       360         120         120        16        136       164            164
       450       450         150         150         0        150       150            150
       900       900         300         150         0        150       150              0
«sin propuesta»: de las que quedan, las que el agente no llegó a mirar.
```

- Un día de 120 cuesta 360 créditos. El pico, sin tope, 900.
- Con 360 hay 120 propuestas: 384 minutos. Quedan 96, y a mano entran 96 ÷ 6 = 16. Se atienden **136** y quedan 164 sin propuesta.
- Con 450 y con 900 se atienden **150**. Los 450 créditos de diferencia compran propuestas para 150 alertas que ese día nadie va a revisar. Pueden servir mañana, si se guardan y nada cambió.
- Poner el tope en lo que cuesta un día común parece prudente. El día del pico deja 14 alertas menos atendidas, y también frena la recuperación.

**Con un tope de 450,** nuestro aviso:

> Tope alcanzado: 450 de 450 créditos. El agente dejó de proponer.
> 150 alertas de hoy están sin propuesta. No fueron miradas.
> Siguen en la cola, con la marca «sin propuesta», en el orden de la regla.
> Se resuelven a mano si queda tiempo. El tope lo sube Elsa.

Con 360 el número es 180: 300 − 120 propuestas. Después de las 16 que se resuelven a mano quedan 164. Valen los dos, si se dice cuál es. Con 600 son 100.

## 7. La fábrica de estufas

- **Por alerta:** 3 + 5 ÷ 4 = 4,25 minutos. A mano entran 360 ÷ 5 = 72; con el agente, 360 ÷ 4,25 = 84,7: **84**.
- **Límites:** con 90 alertas, revisar puede llevar hasta 360 ÷ 90 − 1,25 = **2,75 minutos**. Con 3 minutos, entran hasta **84**.
- **No cierra el día 3:** 12 + 90 = 102 de un lado y 84 + 9 = 93 del otro. Faltan **9**. La planilla no dice si se cerraron sin mirar, si se perdieron o si alguien contó mal: hay que buscarlas. El día 4 cierra, y arrastra el faltante.
- **La frase corregida:** «El agente ahorra 0,75 minutos por alerta, y entran 84 en lugar de 72. Llegan 90, así que el atraso crece 6 por día». Ahorrar en cada una no alcanza si no entran todas.
- **El tope de 160** paga 80 propuestas: 80 × 4,25 = 340 minutos. Quedan 20, y a mano entran 4. Se atienden **84**, igual que sin tope. Cambia que las 6 que quedan están sin propuesta, y que se gastan 160 créditos en lugar de 180.
- **Una decisión posible:** conseguir 22,5 minutos más por turno, porque 90 × 4,25 = 382,5. Se sabe si sirvió cuando «quedan» deja de crecer. También vale bajar la revisión a 2,75 minutos, si una prueba con casos conocidos muestra que se siguen encontrando las malas; que se rehagan menos, y volver a contar; o que lleguen 84 o menos, arreglando algo que las dispara. Cualquiera de estas frena el crecimiento. Para bajar lo que ya espera hace falta un poco más. No vale volver a hacer todo a mano: entran 72.

**Qué no prueba esta práctica.** Los minutos son promedios inventados. En un día real, las alertas difíciles pueden venir juntas, y 96 minutos de sobra se van rápido.
