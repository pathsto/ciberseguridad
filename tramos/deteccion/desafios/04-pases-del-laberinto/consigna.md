Un parque emitió 48 pases gratis con la boletería cerrada. Tenés los registros, media hora de turno y una sospecha fácil que las horas desmienten. Investigás, armás la línea de tiempo, decidís si se escala y dejás el caso escrito para quien entra después.

- **Qué bajás.** Un solo archivo de texto, `registros.txt`: los relojes, lo que anotó cada equipo esa noche, las autorizaciones, lo que se sabe del lugar y los criterios para escalar. No trae la solución: podés abrirlo desde el principio.
- **Ayuda permitida: documentación.** Valen las lecturas de las clases. El asistente es optativo y entra recién cuando terminaste.
- **Dónde se hace.** En papel o en un archivo de texto. No se instala nada.
- **A tu ritmo.** La media hora es del caso, no tuya: podés cortar al terminar cualquier parte y no hay límite de intentos.

## El caso

Caso ficticio. Un parque tiene un laberinto de arbustos. Hermelinda lo dirige y Abelardo es el encargado. Abelardo, Brígida y Rufino venden entradas con una cuenta compartida, `boleteria`, desde una computadora que se llama `caja`. Un agente de IA, `guia`, contesta los correos con su propia cuenta.

Sonó esta alerta:

> La cuenta `boleteria` emitió 48 pases sin cargo el jueves 14 de octubre de 2027, con la boletería cerrada.

**Hoy es viernes 15 de octubre, son las 17:30** y atendés las alertas hasta las 18:00. Después sigue Nuria, que no sabe nada del caso. Todas las horas están en UTC, y el parque usa esa misma hora.

**El archivo.** Bajá [`registros.txt`](registros.txt). Trae todo lo que hay: los relojes (R), lo que anotó cada fuente (V, C, P y G), las autorizaciones (A), las señales (S), lo que se sabe del lugar (N) y los criterios para escalar (K). Cada renglón tiene un identificador, como `C3`. Es lo que vas a citar.

## Qué hay que hacer

**1. Las explicaciones.** Compiten cinco:

- **E1.** Los 48 pases estaban autorizados.
- **E2.** Los emitió `guia`.
- **E3.** Alguien manejó `caja` a distancia con la clave de `boleteria`.
- **E4.** La regla se equivocó: esa noche no se emitieron 48 pases sin cargo con la boletería cerrada.
- **E5.** Los emitió alguien que estaba en la boletería, con la cuenta `boleteria`.

Hacé esto:

- Para cada una, decí si queda **descartada** o **en pie**. Para descartar citá un renglón que la contradiga, o una fuente completa donde tendría que figurar y no figura.
- Elegí **una salida**: problema real, actividad permitida, regla equivocada o no se puede determinar. Con su prueba.
- Escribí **qué dato te haría cambiar de salida**.
- La explicación que queda en pie todavía deja lugar a historias muy distintas. Contá **dos** que los registros no separen, y qué dato las separaría.

**2. La línea de tiempo.** Con estos nueve renglones: **G3, P5, C3, C4, V2, V4, V5, P6 y C5**.

- Una tabla con la hora marcada, la corregida y el margen de cada uno, en orden.
- **Los pares que no se pueden ordenar.** Son los de relojes distintos cuya diferencia es menor o igual que la suma de sus márgenes. Decí también qué orden se puede asegurar aunque las horas estén muy juntas, y por qué.
- Quien miró los registros a la mañana dejó estas dos frases. Para cada una, escribí **qué muestran las horas corregidas** y **qué no demuestran**:
  - «Brígida todavía estaba adentro cuando alguien entró a `caja` a la noche.»
  - «Rufino cerró la sesión de `caja` y después se fue.»

**3. Escalar.**

- ¿Se escala? ¿Qué criterios se cumplen y a quién hay que llamar?
- Escribí lo que dirías por teléfono, en cuatro partes: qué se ve, qué hiciste, qué no sabés y qué necesitás, con su plazo.
- Decí si frenás algo antes de llamar o no, y por qué. Si frenás algo, qué cuesta y cómo se deshace.

**4. La nota para Nuria.** Suponé que a las 17:45 llamaste, que te atendieron y que todavía no se decidió nada. También guardaste copia de los registros. Escribí la nota, con siete partes:

1. qué se sabe, con sus renglones;
2. qué no se sabe;
3. qué se hizo;
4. qué no hay que tocar o hacer;
5. el próximo paso;
6. quién responde por ese paso;
7. cuándo se revisa.

Nuria va a leer tu nota y `registros.txt`, nada más. Hay algo que se pierde si nadie lo hace a tiempo: buscalo, porque decide las tres últimas partes. **La nota no acusa a nadie.**

**Una prueba, antes de comparar.** Cerrá todo menos la nota y contestá con ella: ¿qué pasó?, ¿qué se descartó?, ¿qué hago primero?, ¿hasta qué hora sirve?, ¿qué no puedo decidir? Lo que no encuentres, falta.

## Qué entregás

Un solo texto con las cuatro partes.

## Comprobá tu trabajo

Usá «Compará tu solución», más abajo en esta página. Alcanza sola, sin asistente: trae las cinco explicaciones, la línea de tiempo, la llamada y una nota posible.

1. **Abrila cuando tengas tu trabajo terminado:** contiene la solución. Si querés que un asistente lo revise, hacelo antes.
2. **Compará una parte por vez.** Va en el mismo orden que la consigna, y cada parte dice qué hace falta para que su objetivo quede en **«logrado»**.
3. **Buscá en tu trabajo el dato que lo muestra** y comprobalo:
   - **Una explicación descartada:** buscá el renglón que citaste y fijate que diga eso.
   - **Una hora:** hacé la cuenta de nuevo, hora marcada menos lo que el reloj marca de más.
   - **Un par:** restá las dos horas corregidas y compará con la suma de los márgenes.
   - **La llamada:** buscá en K el criterio que usaste.
   - **Tu nota:** contestá con ella sola las cinco preguntas de la prueba.
4. **Si uno queda en «todavía no»,** corregí esa parte y volvé a comparar. No se promedia.

Está cumplido cuando **los cuatro objetivos quedan en «logrado»** y comprobaste un dato concreto de cada uno. Lo decidís vos.

### Si querés una revisión de tu asistente

Es optativa. Te da pistas, y no decide si lo lograste ni aprueba el tramo. El texto para copiar está en «Pedile una revisión a tu asistente». Usalo con tu trabajo terminado, porque trae los resultados adentro, y antes de abrir la solución. Sirve uno gratuito.

- **Cuando te pida el trabajo,** pegá tus cuatro partes en un solo mensaje, sin datos personales.
- **Por cada objetivo contesta** «logrado» o «todavía no», con un dato concreto. Si falta algo, te da una pista y no la solución. Corregí y volvé a pegar tu trabajo entero.

**Puede equivocarse**, también cuando suena seguro: puede restar mal una hora, pedirte un culpable o dar por logrado algo que no lo está. No le creas sin mirar:

- **Si discute una hora,** hacé la cuenta de nuevo: hora marcada menos lo que el reloj marca de más.
- **Si discute un par,** restá las dos horas corregidas y compará con la suma de los márgenes.
- **Si dice que descartaste mal,** pedile el renglón.
- **Si dice que a tu nota le falta algo,** pedile la pregunta que Nuria no podría contestar.
- **Si dice «logrado»,** comprobá vos un dato, como en el paso 3 de arriba.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa requisitos, te da la solución o sigue confundido, empezá un chat nuevo o seguí sin él.

## Si te trabás

- **Todas las explicaciones te parecen posibles.** No busques lo que las apoya, buscá lo que las contradice. Volvé a la [lectura 1 de la clase 12](../../clases/12-investigar-una-alerta/lectura-1.md).
- **Un renglón dice que ya estaba autorizado.** Fijate quién lo escribió y dónde se anotan las autorizaciones. Volvé a la [lectura 3 de la clase 12](../../clases/12-investigar-una-alerta/lectura-3.md).
- **Una hora corregida te queda rara.** Mirá el signo: si el reloj adelanta, la cosa pasó antes de lo que marca. Volvé a la [lectura 1 de la clase 13](../../clases/13-linea-de-tiempo/lectura-1.md).
- **No sabés si un par está en duda.** Volvé a la [lectura 2 de la clase 13](../../clases/13-linea-de-tiempo/lectura-2.md).
- **Dos criterios mandan a llamar a personas distintas.** Leé todos los criterios, hasta el K6. Volvé a la [lectura 2 de la clase 14](../../clases/14-traspasar-y-escalar/lectura-2.md).
- **No sabés qué hora de revisión poner.** Buscá qué se borra y cuándo. Volvé a la [lectura 3 de la clase 14](../../clases/14-traspasar-y-escalar/lectura-3.md).
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí «Compará tu solución» y leé solo la parte en la que estás.

> **Fuente:** el caso, los registros y los criterios son propios. Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés.
