# Lo anotado se corrige, no se borra (8 min)

Una **bitácora** es la lista de lo que se supo, se decidió y se hizo durante un incidente, en el orden en que se fue anotando. Se escribe mientras pasa. Al día siguiente, cada uno se acuerda de una versión distinta.

## Nueve columnas

| Columna | Qué va |
| --- | --- |
| `numero` | 1, 2, 3… No se saltea ni se repite |
| `hora_hecho` | Cuándo pasó, en UTC |
| `hora_anotado` | Cuándo lo anotaste, en UTC |
| `quien` | Quién lo hizo, lo decidió, lo contó o lo preguntó |
| `tipo` | `hecho`, `decision`, `accion` o `pregunta` |
| `que` | Una sola cosa, en una frase |
| `motivo` | Por qué. En una decisión va siempre |
| `evidencia` | De dónde sale: un mensaje, un renglón de un registro |
| `corrige` | El número de la entrada que esta corrige, o nada |

**UTC** es la hora de referencia, igual en todas partes. Si la radio está en UTC−3, se suman tres horas: las 9:30 de la radio son las 12:30 UTC. Así la bitácora se puede comparar con los registros de cualquier equipo.

**Por qué dos horas.** A las 13:40 alguien cuenta que a las 13:05 se cortó la luz. `hora_hecho` es 13:05 y `hora_anotado`, 13:40. Con una sola, o se pierde cuándo pasó, o parece que se sabía desde las 13:05. Eso explica por qué nadie hizo nada en el medio.

## Cuatro tipos, y una confusión que sale cara

- **Hecho:** algo que se vio o se comprobó. También es un hecho que algo **no** se hizo.
- **Decisión:** lo que se resolvió hacer, con su motivo.
- **Acción:** lo que alguien **ya hizo**.
- **Pregunta:** lo que falta saber.

«Ya reviso las copias» **no es una acción**. Es un anuncio: se anota como decisión, y pasa a ser una acción cuando alguien dice que lo hizo. Un anuncio anotado como hecho consumado hace que nadie vuelva a preguntar.

**Si una decisión no trae motivo,** escribí `no consta`. No lo completes con el que te parece lógico: dentro de un mes nadie va a saber que lo pusiste vos.

## Corregir sin borrar

Una entrada equivocada queda como está. Se agrega otra al final, con el dato bueno y el número de la que corrige:

```text
numero,hora_hecho,hora_anotado,quien,tipo,que,motivo,evidencia,corrige
4,2027-03-02T13:05:00Z,2027-03-02T13:40:00Z,bruno,hecho,Se cortó la luz en la sala,,m07,
5,2027-03-02T13:50:00Z,2027-03-02T13:50:00Z,elsa,decision,Pasar la función a las 18:00,no consta,m09,
6,2027-03-02T12:55:00Z,2027-03-02T14:10:00Z,bruno,hecho,La luz se cortó a las 12:55 según el medidor,,m12,4
```

La entrada 4 sigue ahí. Explica por qué entre las 13:40 y las 14:10 se trabajó con una hora equivocada. Si se borrara, esa parte de la historia no se entendería.

**Si dos personas se contradicen,** van las dos, cada una con su fuente, y una pregunta. Cuando algo lo resuelve, la entrada nueva corrige la que quedó mal. Si nada lo resuelve, la pregunta queda abierta.

## Dónde se guarda

**Nunca en el equipo o con la cuenta que se está investigando.** Quien haya entrado podría leerla o cambiarla, y si hay que apagar ese equipo te quedás sin ella. Sirve otra computadora, una cuenta que el incidente no toca o un cuaderno. El NIST pide además cuidar quién la lee: puede nombrar a personas y contar por dónde se puede entrar.

## Para llevarte

- Declarar es decir qué se sabe, desde cuándo, qué nivel, quién dirige, cuándo se vuelve a mirar y qué falta para cerrar.
- Primero se comprueba si hay un incidente. Después se busca la fila, y la misma tabla vale para todos los casos.
- Dirige una sola persona, y nunca sobre su propia cuenta.
- Un anuncio no es una acción, y lo que se corrige no se borra.

> **Fuente:** que se registren los hechos y las acciones, y que se cuiden la confidencialidad y la integridad de ese registro, de RS.AN-06 en la [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf) del NIST, dominio público en Estados Unidos. Anotar las acciones y las decisiones a medida que ocurren, de «Scribe» en [Different Roles](https://github.com/PagerDuty/incident-response-docs/blob/master/docs/before/different_roles.md), de PagerDuty, [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Cambios: paráfrasis en español; las nueve columnas, las reglas para corregir y los ejemplos son propios. **Solo enlace:** no llevar el documento en el mismo sistema que se está arreglando, de [Managing Incidents](https://sre.google/sre-book/managing-incidents/), de Andrew Stribblehill.
