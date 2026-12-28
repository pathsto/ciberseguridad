# Lo que se sabía a esa hora (8 min)

En un incidente se decide con la mitad de los datos. Después llega la otra mitad, y es fácil decir «era obvio». No lo era. Por eso cada decisión tiene que quedar escrita con **lo que se sabía a esa hora**.

## Tres renglones que sostienen una decisión

- **Qué se sabía**, y de dónde salía.
- **Qué no se sabía** todavía.
- **Por qué esto y no otra cosa:** qué frena, qué cuesta y si se puede deshacer.

**Caso ficticio.** En una barbería, a las 8:15 UTC, Celeste ve en el registro que la cuenta de Julio cambió turnos a las 3:00 desde una dirección de afuera. A las 8:20 decide y anota:

```text
2,2027-03-09T08:20:00Z,2027-03-09T08:21:00Z,celeste,decision,Suspender la cuenta julio,"Se usó de madrugada desde afuera. No se sabe si fue Julio. Se puede deshacer en un minuto",registro del panel,
```

A las 10:00, Julio cuenta que le robaron el teléfono el domingo. La cuenta la usó otra persona. ¿Estuvo mal suspenderla? No: con lo que había a las 8:20, era una medida barata y reversible contra algo que seguía pasando. Y Celeste no escribió que había sido Julio.

## Resultado y decisión son dos cosas

| La decisión… | …terminó bien | …terminó mal |
| --- | --- | --- |
| **se apoyaba en algo** | Lo que se busca | Pasa. Se corrige, y se anota qué dato lo cambió |
| **no se apoyaba en nada** | Suerte. No se repite sola | Lo que hay que evitar |

El casillero que engaña es el de la suerte. Alguien dice «fue por la clave vieja» sin mirar nada, y acierta. La próxima vez va a decirlo con la misma seguridad, y puede estar equivocado.

## Corregir es parte del trabajo

Con el primer mensaje se declara igual: esperar a saber todo es dejar que siga. Lo que cambia con cada dato nuevo es el nivel, la hipótesis o el próximo paso. Eso va en **una entrada nueva**, con el número de la que corrige. La vieja no se toca: explica lo que se hizo mientras valía.

Una hipótesis también se retira. Si a la mañana escribiste «puede ser la actualización» y a la tarde viste que no toca esos datos, se anota. Si no, alguien va a volver a buscar por ahí.

## La prueba de la bitácora: seguir otro día

Una buena bitácora le sirve a alguien que no estuvo. La forma de probarla es barata: cortá, y al volver **leé solo eso**. Tenés que poder contestar:

1. ¿Qué se sabe, y dónde se comprueba?
2. ¿Qué está frenado, y qué sigue funcionando?
3. ¿Qué archivo se está mirando, y cuál es su hash?
4. ¿Qué preguntas quedaron abiertas?
5. ¿Qué tiene hora límite?

Si para contestar tenés que abrir otra cosa, o acordarte, falta una entrada. En la práctica lo vas a probar con la tuya.

## Para completar

**Caso ficticio.** La barbería, el mismo día. Completá en tu hoja lo que falta de la última fila, y compará con el final de la solución de la práctica.

| Hora | Qué se decidió | Qué se sabía | Qué no se sabía |
| --- | --- | --- | --- |
| 8:20 | Suspender `julio` | Se usó a las 3:00 desde afuera | Quién la usó |
| 9:00 | No restaurar todavía | Cuatro turnos cambiados | Si hubo cambios otros días |
| 10:05 | Cerrar las sesiones del teléfono de Julio | … | … |

> **Fuente:** que los hechos y las acciones de la respuesta se registran, y que hay que cuidar la integridad de ese registro, de RS.AN-06; que el estado de un incidente se sigue y se revisa para reconocer cuándo hace falta cambiar la estrategia, de RS.MA-04, en la [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf) del NIST, dominio público en Estados Unidos. Cambios: paráfrasis en español. El cuadro, las cinco preguntas y la barbería son propios.
