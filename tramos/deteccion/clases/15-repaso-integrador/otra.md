# Otra semana, otro día

Hacé esta parte **otro día**. Es el mismo trabajo con otra semana, y el ensayo de la evaluación del tramo.

**Sin ayuda** hasta pedir la respuesta: ni la solución, ni tus consultas de la semana 15, ni un asistente. Podés mirar las secciones del README que explican las tablas, las reglas de la biblioteca, las fichas, cómo se completa cada archivo y qué hacer si algo falla. Si no te acordás de cómo se escribe algo en SQL, consultá el manual y anotalo.

Son 60 minutos. **Caso ficticio**, la misma biblioteca.

## 1. Resolverla (45 min)

1. Elegí un número que no hayas usado, del 1 al 999999, y anotalo antes de armar nada. Si la carpeta `trabajo/` sigue ahí, cambiale el nombre primero:

   ```sh
   bash preparar.sh 2731
   ```

   Poné tu número en lugar de 2731. Cambian la cuenta o el agente, el día, la regla que falla y cómo falla, el hueco y las preguntas.
2. Completá todo, en el orden que te parezca. Antes de cada consulta, qué esperás ver.
3. Escribí el diagnóstico de la regla y su prueba **antes** de pedir la respuesta. Corregila.

Si a los 45 minutos no terminaste, anotá en qué paso vas: ese es el que conviene repasar. Seguí hasta terminar, ese día u otro, antes de pedir la respuesta.

## 2. Compararla (15 min)

1. Escribí en qué confiás menos. Después:

   ```sh
   bash check.sh
   bash check.sh regla
   python3 semana.py respuesta
   ```

2. Entregá:
   - el número de la semana y cuánto tardaste;
   - qué encontraste, qué se te escapó y si el hueco quedó dicho en la nota;
   - qué regla fallaba, con la prueba que lo mostró;
   - qué hiciste mejor que con la semana 15 y qué error repetiste.

Si repetiste un error, volvé a la clase del tramo que trata ese paso y probá otro día con un número más. Si algo de los programas falla, anotá el número y el mensaje, y mirá el README.
