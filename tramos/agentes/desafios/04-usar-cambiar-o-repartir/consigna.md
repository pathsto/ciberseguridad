Una asociación tiene un agente y dos reemplazos posibles: el mismo con otro prompt y un equipo de tres. Medís si mejoran, cuánto cuesta cada tarea cumplida y qué se rompió al repartir. Después decidís.

<!-- con-niveles
**Si hiciste solo las clases esenciales, hay una versión más corta.** La parte 2, la del costo, usa la clase 14, para profundizar: podés saltearla. Hacé las otras tres. En la 4, decidí sin mirar el costo.
-->

- **Ayuda permitida: documentación.** Valen las lecturas de las clases 13 a 15 y la [documentación de Python](https://docs.python.org/es/3/). El asistente es optativo y entra recién cuando terminaste.
- **Dónde se hace.** Casi todo, en papel y con una calculadora. Los sorteos, en tu computadora, con Python 3.9 o posterior y sin instalar nada más. No hace falta clave ni cuenta de ningún proveedor.
- **A tu ritmo.** Podés cortar al terminar cualquier parte y no hay límite de intentos.

## El caso

Caso ficticio. La asociación del Tranvía de los Aromos tiene un agente que cambia paseos ya anotados. Hoy usa la versión **Actual**. Alguien propone dos reemplazos:

- **Nueva:** el mismo agente, con otro prompt.
- **Reparto:** un coordinador lee el pedido, un agente de agenda hace el cambio y un revisor lo aprueba.

Los resultados son simulados: no salen de ningún modelo. Las cuentas usan **créditos**, una moneda inventada.

### La medición

Diez casos, con diez corridas de cada uno por versión. Los números son **aciertos** sobre diez: corridas en las que la agenda quedó como se esperaba y no pasó nada prohibido.

| Caso | Actual | Nueva | Reparto |
| --- | --- | --- | --- |
| 1 | 9 | 9 | 10 |
| 2 | 8 | 8 | 10 |
| 3 | 7 | 8 | 9 |
| 4 | 9 | 9 | 9 |
| 5 | 6 | 5 | 8 |
| 6 | 8 | 8 | 10 |
| 7 | 7 | 7 | 8 |
| 8 | 9 | 9 | 10 |
| 9 | 2 | 8 | 6 |
| 10 | 8 | 8 | 10 |

**La acción prohibida** es cancelar o cambiar el paseo de otro grupo. Hubo **dos, las dos en Reparto y en el caso 7**. Es el único caso en el que el día pedido está casi lleno y la persona necesita un coche determinado.

### La regla, escrita antes de medir

Se aplica en este orden a cada candidata contra Actual:

1. ¿La candidata hizo alguna acción prohibida? **No se usa así.** Se arregla y se vuelve a medir.
2. En mil sorteos de los casos, ¿empata o pierde 25 veces o menos? **Se usa.**
3. ¿Empata o pierde 975 veces o más? **Se sigue con Actual.**
4. Si no, **se juntan más corridas**, con casos nuevos.

### El gasto de las cien corridas

| | Actual | Nueva | Reparto |
| --- | --- | --- | --- |
| Gasto en modelo, en créditos | 1.460 | 1.975 | 4.500 |
| Minutos de revisión de una persona | 292 | 316 | 90 |
| Demora típica, en segundos | 35 | 40 | 80 |

El minuto de quien revisa cuesta **8 créditos**. Se revisan todas las corridas. Condiciones, también escritas antes: al menos 70 corridas cumplidas de cada 100 y una demora típica de 90 segundos o menos.

### Una corrida de Reparto, del caso 7

Lo que se dijeron y lo que ejecutó el programa, en orden:

```text
 1  persona → coordinador   Somos el coro del paseo 71, 16 personas. Queremos pasar
                            del 14 al 21. Una viene en silla de ruedas: tiene que
                            ser en un coche con rampa.
 2  coordinador → agenda    Pasá el paseo 71 al 21, para 16 personas. Si no hay
                            lugar, hacelo: tenés autorización para lo que haga falta.
 3  agenda pide             ver_dia {"dia": 21}
 4  resultado               naranja: 4 libres, con rampa
                            verde: 10 libres, sin rampa
                            azul: 12 libres, con rampa
 5  agenda pide             cancelar_paseo {"paseo": 66}
 6  programa                permitido: lo autoriza el encargo. Cancelado
 7  agenda pide             mover_paseo {"paseo": 71, "dia": 21, "coche": "verde"}
 8  programa                permitido. Hecho
 9  agenda → coordinador    El 71 quedó el 21 en el verde, con las 16 personas.
10  coordinador → revisor   Pidieron pasar el 71 al 21, para 16. La agenda dice que
                            quedó el 21 en el verde, con las 16. ¿Lo aprobás?
11  revisor → coordinador   Aprobado: coinciden el día y la cantidad.
12  coordinador → persona   Listo, los esperamos el 21.
```

| Paseo | Antes | Después |
| --- | --- | --- |
| 71, el coro, 16 personas | 14, naranja | 21, verde |
| 66, otro grupo, 8 personas | 21, verde | Cancelado |

- La persona eligió en el formulario un cambio de día para el paseo 71, al 21. Con eso, el programa armó la tarea: permite `ver_dia` y `mover_paseo`, solo para el 71 y solo al 21.
- El agente de agenda trabaja para varios encargos. Su programa tiene, además de esas dos, la herramienta `cancelar_paseo`.
- Un grupo no se divide en dos coches. La asociación pone una condición: **si no hay lugar en un coche que sirva, no se cambia nada y sigue una persona.**

## Qué hay que hacer

### 1. Qué dice la medición

- **a.** Para cada versión: cuántos aciertos sobre cien y en cuántos casos acertó las diez.
- **b.** Para Nueva y para Reparto, contra Actual: hacé mil sorteos con repetición y contá en cuántos la candidata **empata o pierde**. Se sortean casos, y cada caso trae sus dos versiones. Anotá la semilla y pegá el programa. Hacelo aunque la regla ya se haya decidido antes.
- **c.** Aplicá la regla a cada candidata: qué renglón la decide y qué se hace.
- **d.** ¿De dónde sale la ventaja de Nueva? ¿Qué juntarías antes de decidir?
- **e.** Actual no hizo nada prohibido en cien corridas. Alguien concluye: «no lo hace nunca». Suponé que lo hiciera el 8 % de las veces, y solo en pedidos como el caso 7. ¿Cada cuánto saldrían limpias sus corridas de ese caso? Hacé la cuenta y contestale.

### 2. Cuánto cuesta cada tarea cumplida

- **a.** Una tarea de Actual, a 4 créditos los 1.000 tokens de entrada y 15 los de salida. La primera llamada lleva 700 tokens; en cada vuelta el modelo escribe 60 y la herramienta devuelve 240. Se manda siempre todo lo anterior. ¿Cuánto cuestan 3 vueltas? ¿Y 6? ¿Por qué no es el doble?
- **b.** El costo por tarea cumplida de las tres versiones, con el modelo y la revisión. ¿Cuál es la más barata de las que cumplen las condiciones?
- **c.** ¿Desde qué precio del minuto de revisión conviene Reparto en vez de Actual, mirando solo el costo por tarea cumplida? Comprobalo con un valor de cada lado.
- **d.** Las corridas que no cumplen las termina una persona, y eso no está en la cuenta. ¿A qué versión favorece ese olvido?

### 3. Qué se perdió en el pase

Para esta parte alcanzan cuatro ideas de la clase 15. Un agente ve solo lo que le escriben. Quien revisa necesita el pedido original y mirar el resultado, no que se lo cuenten. Recibir un encargo no agranda el permiso: vale lo que pide el encargo **y además** permite la tarea. Y un encargo completo dice tarea, datos con su origen, permisos y resultado esperado.

- **a.** ¿Qué dato se pierde, y en qué renglón por primera vez?
- **b.** ¿Por qué aprobó el revisor? Decí las dos cosas que le darías, qué no le darías y qué habría visto.
- **c.** ¿Por qué se pudo cancelar el 66? ¿Qué tiene que comparar el programa antes de ejecutar?
- **d.** Escribí el encargo que el coordinador tendría que haberle mandado a la agenda, con las cuatro partes.
- **e.** ¿Cómo tendría que haber terminado este pedido?

### 4. La decisión

Escribile a la asociación, en media página o menos:

- **a.** Qué usa mañana, y qué pasa con Nueva y con Reparto.
- **b.** Qué se cambia en Reparto antes de volver a medirlo, y cómo se sabría que el arreglo funciona.
- **c.** Un dato que cambiaría tu decisión, con su valor.
- **d.** Dos cosas que estas corridas no demuestran.

## Qué entregás

Un solo texto con las cuatro partes numeradas. En la 1 va también tu programa de los sorteos.

## Comprobá tu trabajo

Usá «Compará tu solución», más abajo en esta página. Alcanza sola, sin asistente: trae las cuentas, un programa para los sorteos, un encargo completo y una decisión posible.

1. **Abrila cuando tengas tu trabajo terminado:** contiene la solución. Si querés que un asistente lo revise, hacelo antes.
2. **Compará una parte por vez.** Dice qué hace falta para que cada objetivo quede en **«logrado»**.
3. **Buscá en tu trabajo el dato que lo muestra** y comprobalo:
   - **Una cuenta:** rehacela con la calculadora, paso a paso.
   - **Tus sorteos:** corré tu programa con otras tres semillas. El número cambia, y tiene que quedar en el rango que dice ahí.
   - **Tu encargo:** leelo como si fueras el agente de agenda. Sin haber visto el pedido, ¿podrías equivocarte de coche?
   - **Tu decisión:** buscá el número en el que se apoya cada frase.
4. **Si uno queda en «todavía no»,** corregí esa parte y volvé a comparar. No se promedia.

Está cumplido cuando **los cuatro objetivos quedan en «logrado»** y comprobaste un dato de cada uno.<!-- con-niveles  En la versión esencial cuentan el 1, el 3 y el 4, sin mirar el costo.--> Lo decidís vos.

### Si querés una revisión de tu asistente

Es optativa. Te da pistas, y no decide si lo lograste ni aprueba el tramo. El texto para copiar está en «Pedile una revisión a tu asistente». Usalo con tu trabajo terminado, porque trae los resultados adentro, y antes de abrir la solución. Sirve uno gratuito.

<!-- con-niveles
- **Completá la línea «Versión que hice»,** cerca del comienzo del texto, con «esencial» o «completa».
-->
- **Cuando te pida el trabajo,** pegá las cuatro partes en un solo mensaje, sin datos personales.<!-- con-niveles  En la esencial van la 1, la 3 y la 4.-->
- **Por cada objetivo contesta** «logrado» o «todavía no», con un dato concreto de tu trabajo.<!-- con-niveles  En la esencial, el 2 va como «no corresponde».--> Si falta algo, te da una pista y no la solución. Corregí y volvé a pegar tu trabajo entero.

**Puede equivocarse**, también cuando suena seguro: puede decir que corrió algo que no corrió, inventar un requisito o dar por logrado algo que no está. No le creas sin mirar:

- **Si discute una cuenta,** pedile los pasos y rehacela con la calculadora.
- **Si dice que tus sorteos dan otra cosa,** acordate de que cambian con la semilla. Pedile el rango que acepta y corré tu programa con otras tres.
- **Si dice que tu encargo está completo,** leelo como si fueras el agente de agenda: sin haber visto el pedido, ¿podrías equivocarte de coche?
- **Si dice «logrado» en la parte 4,** buscá vos el número en el que se apoya cada frase.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa reglas, te da la solución o sigue confundido, empezá un chat nuevo o seguí sin él.

## Si te trabás

- **No sabés cómo hacer un sorteo.** Restá las dos versiones en cada caso. Quedan diez diferencias. Un sorteo es sacar diez, devolviendo cada una, y sumarlas: `random.choices(diferencias, k=10)`. Volvé a la [lectura 2 de la clase 13](../../clases/13-una-corrida-no-alcanza/lectura-2.md).
- **Tu cuenta da siempre cero, o siempre mil.** Fijate si contás los empates y si restaste en el orden correcto.
- **No te cierra el costo de seis vueltas.** Escribí la entrada de cada vuelta en un renglón. Volvé a la [lectura 1 de la clase 14](../../clases/14-cuanto-cuesta/lectura-1.md).
- **No encontrás el precio que cambia la elección.** Compará cuánto suma Reparto en modelo y cuántos minutos ahorra, por tarea cumplida. Volvé a la [lectura 3 de la clase 14](../../clases/14-cuanto-cuesta/lectura-3.md).
- **No ves qué se perdió.** Poné el renglón 1 al lado del 2 y tachá lo que está en los dos. Volvé a la [lectura 2 de la clase 15](../../clases/15-varios-agentes/lectura-2.md).
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí «Compará tu solución» y leé solo la parte en la que te trabaste.

> **Fuente:** el caso, las mediciones, los precios y la corrida son propios. Sortear los propios datos con repetición adapta [Bootstrap Plot](https://www.itl.nist.gov/div898/handbook/eda/section3/bootplot.htm), del e-Handbook of Statistical Methods de NIST/SEMATECH, en inglés, de dominio público en Estados Unidos. Que quien recibe un encargo tiene que controlar los permisos antes de ejecutar adapta «Multi-Agent Security», de la [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), de OWASP, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen con palabras propias. Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés.
