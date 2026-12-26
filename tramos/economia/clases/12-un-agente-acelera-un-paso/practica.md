**Ayuda permitida:** sin ayuda. Usá papel, una calculadora, una hoja de cálculo si querés y las lecturas de esta clase. En la parte 1 abrís tres páginas, dos en inglés, y podés usar un traductor. Escribí cada predicción antes de hacer la cuenta.

# Noventa pedidos por día (138 min)

**Caso ficticio.** En una cadena de cines, quien necesita entrar a una carpeta o a un programa hace un pedido. Una persona lo clasifica. Otra redacta la respuesta, con los permisos que corresponden. Otra la revisa. La última la envía, y con eso el permiso queda dado. Quieren que un agente redacte. Tenés que decir qué va a cambiar en el proceso completo.

Podés cortar al final de la parte 4 y seguir otro día. Guardá la ficha, tus tablas y tus predicciones.

## La ficha

| Paso | Puede por día |
| --- | --- |
| Clasificar | 120 |
| Redactar | 60 |
| Revisar | 75 |
| Enviar | 200 |

1. Entran 90 pedidos por día, todos los días.
2. Lo que termina un paso llega al siguiente ese mismo día.
3. En cada situación, el día 1 empieza con todas las colas vacías, salvo que se diga otra cosa.
4. Quien revisa tiene 375 minutos por día y tarda 5 por respuesta: de ahí salen las 75.
5. Solo se cuentan respuestas enteras. La que no se llega a terminar en el día se empieza al día siguiente.
6. Los números son inventados.

## 1. Lo que permite afirmar cada estudio (28 min)

**Primero,** abrí [Cuello de botella](https://es.wikipedia.org/wiki/Cuello_de_botella), en Wikipedia, y leé solo la primera acepción.

1. ¿Qué determina el cuello de botella, según el texto?

**Después,** leé el resumen (*abstract*) de [Generative AI at Work](https://arxiv.org/abs/2304.11771). Palabras que ayudan: *staggered introduction*, que no todos lo recibieron a la vez; *issues resolved per hour*, casos resueltos por hora; *heterogeneity*, que el efecto cambia mucho de una persona a otra.

2. ¿Qué pasó con quienes tenían más experiencia?

**Por último,** leé [el informe de METR de febrero de 2026](https://metr.org/blog/2026-02-24-uplift-update/), desde el comienzo hasta «Selected developer quotes». Palabras que ayudan: *speedup*, cuánto se acelera; *confidence interval*, el rango de valores compatibles con los datos; *selection effects*, que quienes participan no se parecen a quienes quedaron afuera; *lower bound*, que el valor real probablemente sea mayor. Un *speedup* de −18 % quiere decir que las tareas llevaron un 18 % menos de tiempo.

3. ¿Qué dos cosas dejaron de hacer algunas personas, y hacia dónde empuja eso el resultado?
4. ¿Qué cree el equipo sobre 2026, y qué tan fuerte dice que es su evidencia?

Completá la tabla:

| Estudio | A quiénes y cuándo | Qué midió | Una frase que permite | Una frase que no permite |
| --- | --- | --- | --- | --- |
| Generative AI at Work | | | | |
| METR, primer estudio (2025) | | | | |
| METR, informe de febrero de 2026 | | | | |

La fila del primer estudio de METR se completa con la lectura 3. Si un resumen no dice cuándo, escribí «no lo dice»: también es un dato.

**Comprobala:** cada frase permitida dice a quiénes y qué se midió. Si le sacás eso y sigue sonando bien, dice de más.

**Si alguna página no abre,** anotalo y usá la lectura 3, que tiene los datos de las dos últimas. La primera acepción de Wikipedia dice que es una fase más lenta que las otras, que frena el proceso completo, y que determina cuántas piezas se pueden hacer en un tiempo dado.

## 2. Antes del agente (18 min)

1. Sin calcular, predecí cuántos pedidos salen por día y dónde se junta la cola.
2. Recorré el primer día. En cada paso sale lo menor entre lo que tiene para hacer y lo que puede:

| Paso | Llegan | Puede | Salen | Cola que queda |
| --- | --- | --- | --- | --- |
| Clasificar | 90 | 120 | | |
| Redactar | | 60 | | |
| Revisar | | 75 | | |
| Enviar | | 200 | | |

3. Seguí la cola de redactar los días 1, 2, 3 y 10, con estas columnas: cola de ayer, llegan, salen, cola que queda.

**Comprobá:** en cada renglón, la cola de ayer más lo que llega es igual a lo que sale más la cola que queda. Y en los diez días, los 900 pedidos que entraron son los que salieron más los que quedaron en todas las colas. Si no da, fijate si el día 2 empezó con la cola del día 1.

## 3. El agente redacta (22 min)

El agente redacta 400 respuestas por día. Por ahora, revisar sigue llevando 5 minutos.

1. Predecí cuántos pedidos salen por día.
2. Rehacé la tabla de los cuatro pasos y la de la cola, ahora en el paso donde se junta. ¿Cuántos pedidos esperan después de diez días, y dónde?
3. ¿Por cuánto se multiplicó lo que puede redactar? ¿Y lo que sale?
4. En lugar del agente, alguien ofrece un programa que envía 2000 por día. ¿Cuántos saldrían?
5. El agente podría llegar cuando ya hay cola. Suponé que empieza al terminar el día 10 de la parte 2. ¿Cuántos pedidos esperan diez días después, y dónde? Cuidado: el primer día el agente puede redactar hasta 400.

Si querés, armá la hoja. Clasificar y enviar nunca frenan con estos números, así que alcanza con dos pasos. Poné en B1 los que llegan por día, en B2 lo que puede redactar y en B3 lo que puede revisar. En la fila 5 van los títulos. La fila 6 es el día 1:

```text
A6  1            Día
B6  0            Cola de ayer, redactar
C6  =$B$1        Llegan a redactar
D6  =B6+C6       Para redactar
E6  =$B$2        Puede redactar
F6  =MIN(D6:E6)  Sale de redactar
G6  =D6-F6       Cola que queda, redactar
H6  0            Cola de ayer, revisar
I6  =F6          Llegan a revisar
J6  =H6+I6       Para revisar
K6  =$B$3        Puede revisar
L6  =MIN(J6:K6)  Sale de revisar
M6  =J6-L6       Cola que queda, revisar
```

En la fila 7, el día es `=A6+1`, la cola de ayer es la que quedó: B7 es `=G6` y H7 es `=M6`. Las demás columnas se copian de la fila 6. Después copiá la fila 7 hasta la 15, que es el día 10.

**Comprobá la hoja** con otros números antes de confiar en ella: llegan 10, puede redactar 4 y puede revisar 3. El día 10 tienen que quedar 60 en la cola de redactar y 10 en la de revisar, y la columna L tiene que sumar 30. Los tres suman 100, los que entraron.

## 4. Revisar lleva más (14 min)

Tomaron el tiempo. Revisar una respuesta del agente lleva **7 minutos** en lugar de 5. Los 375 minutos por día son los mismos.

1. Predecí: ¿van a salir más o menos pedidos que antes del agente?
2. Calculá cuántos se revisan por día, cuántos salen y cuántos esperan después de diez días.
3. ¿Desde cuántos minutos por respuesta se termina menos que antes del agente? Comprobalo: con ese número justo tienen que salir los mismos que en la parte 2, y con una décima más, menos.
4. ¿Con cuántos minutos por respuesta se revisaría todo lo que entra?

**Para retomar:** guardá cuántos salen y cuántos esperan antes del agente, con 5 minutos y con 7.

## 5. Tres cambios (24 min)

Seguimos con el agente y con 7 minutos por respuesta. Esto es lo que se sabe:

- Quien redactaba tiene ahora **300 minutos por día** libres. Tardaría también 7 por respuesta. Nadie midió si encuentra los mismos errores.
- Probaron el agente con 200 pedidos viejos. En **20** había puesto un permiso de más. Quien revisa encontró esos 20 y los corrigió dentro de los 7 minutos. No se sabe si se le pasó alguno.
- De los 90 pedidos de cada día, **25** son para ver sueldos o datos de clientes. Se sabe cuáles son desde que se clasifican.

Los cambios son:

- **A. Ayudar a revisar.** Quien redactaba usa sus 300 minutos para revisar.
- **B. Revisar una muestra.** Se sortea la mitad y se revisa. El resto se envía sin revisar.
- **C. Recibir menos.** Se aceptan por día solo los que se pueden revisar. A los demás se les dice que vuelvan a pedirlo otro día.

1. Predecí cuál termina más pedidos y cuál arriesga más.
2. Completá la tabla, un cambio por vez:

| Cambio | Se revisan por día | Salen por día | Cola a los diez días | Qué se gana | Qué se arriesga |
| --- | --- | --- | --- | --- | --- |
| Ninguno | | | | | |
| A | | | | | |
| B | | | | | |
| C | | | | | |

3. En A, ¿cuántos minutos por día de ayuda alcanzan para que la cola no crezca?
4. En B, si el agente se equivoca igual que en la prueba, ¿cuántos permisos de más se darían en diez días?
5. En C, ¿cuántos pedidos quedaron afuera en diez días? ¿Terminó más trabajo que sin ningún cambio?
6. Proponé una muestra mejor que el sorteo, con los mismos 375 minutos y sin ayuda. Decí cuántas revisa de cada tipo y qué sigue pudiendo pasar.
7. Elegí uno de los tres cambios, o una combinación, y escribí qué dato te haría elegir otro.

**Comprobá:** en cada fila, los minutos de revisión no pasan de los que hay. Y lo que entra en diez días es lo que sale más la cola. En C cuentan como entrada solo los que se aceptan.

## 6. Qué pasa con el gasto (12 min)

Cada una de las cuatro personas cuesta 90 por día. El agente cuesta 40 por día. Nadie deja de cobrar ni cambia sus horas.

1. Completá, con dos decimales:

| Situación | Gasto por día | Salen | Gasto por pedido terminado |
| --- | --- | --- | --- |
| Antes del agente | | | |
| Con agente, 5 minutos | | | |
| Con agente, 7 minutos | | | |
| Con agente, 7 minutos y el cambio A | | | |

2. ¿En qué filas se gasta menos por día que antes? ¿En cuáles cuesta menos cada pedido?
3. Alguien propone dejar de pagar el puesto de quien redactaba, con revisar en 7 minutos. ¿Cuánto se gastaría por día y por pedido? ¿Qué pasa con la cola y con el cambio A?

## 7. Los avisos de fallas, sin guía (20 min)

**Caso ficticio.** Una empresa hace un programa para gimnasios. Cada día recibe 20 avisos de posibles fallas de seguridad. Cada aviso pasa por cuatro pasos, en orden, que pueden por día con: ordenar, 25; reproducir, 12; corregir, 8; publicar el arreglo, 30. Reproducir es comprobar que la falla existe. Todos los avisos son de fallas distintas y reales. Las colas empiezan vacías y cada persona hace solo su paso.

Hay dinero para una sola de estas dos cosas, y las dos cuestan 100 por día:

- **Un agente que reproduce 100 avisos por día.**
- **Media jornada más de alguien que corrige:** ese paso pasa de 8 a 12.

Alguien escribió:

> «El cuello de botella está en reproducir: es donde más crece la cola. Con el agente vamos a corregir más del doble. Y como hace el trabajo de varias personas, vamos a gastar menos».

Decidí qué conviene si lo que importa es cuántas fallas quedan corregidas. Contestá con tus cuentas qué parte de la nota es cierta y cuál no. Calculá las colas a los diez días con cada opción. Escribí qué ganaría igual la empresa con el agente y un dato que te haría elegirlo, con su número.

Antes de abrir la solución, anotá qué parte de tu cuenta te deja más dudas.
