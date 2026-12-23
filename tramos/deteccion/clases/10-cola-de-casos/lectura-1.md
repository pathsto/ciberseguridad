# Qué alertas cuentan lo mismo (8 min)

Una regla avisa cada vez que ve algo. Si un programa borra fichas en tres tandas, llegan tres alertas de un solo asunto. Quien las atiende por separado busca tres veces lo mismo, y puede no notar que forman una sola historia.

Un **caso** junta las alertas que cuentan lo mismo, para investigarlas de una vez. Por eso primero se junta y después se ordena.

## Con qué se juntan

En esta clase, una alerta entra en un caso si cumple tres cosas con **la anterior de ese caso**:

1. **La misma identidad**, y se sabe cuál es.
2. **El mismo equipo.**
3. **Poco tiempo entre las dos.** Acá, hasta 30 minutos, y los 30 justos entran.

Si no cumple alguna, abre un caso nuevo. Es una regla de esta clase, no de una norma. Otra organización puede usar otro plazo. Lo que importa es que esté escrita, para que dos personas armen los mismos casos.

## Un ejemplo resuelto

**Caso ficticio.** Un observatorio de aves tiene ocho alertas de una mañana. `salon` es una cuenta que usan varias personas:

| | Hora | Identidad | Equipo | Dirección | Qué pasó |
| --- | --- | --- | --- | --- | --- |
| B1 | 09:00 | dana | fichas | 10.6.1.8 | Borró 3 fichas |
| B2 | 09:04 | salon (compartida) | fichas | 10.6.1.8 | Una contraseña equivocada |
| B3 | 09:20 | dana | fichas | 10.6.1.9 | Borró 5 fichas |
| B4 | 09:50 | dana | fichas | 10.6.1.9 | Borró 2 fichas |
| B5 | 09:52 | dana | camara | 10.6.1.9 | Cambió la configuración |
| B6 | 10:30 | dana | fichas | 10.6.1.9 | Borró 8 fichas |
| B7 | 10:31 | sin dato | fichas | sin dato | Un ingreso sin nombre |
| B8 | 10:33 | sin dato | fichas | sin dato | Un ingreso sin nombre |

- **B1, B3 y B4 son un caso.** De B1 a B3 pasan 20 minutos y de B3 a B4, 30 justos. Entre la primera y la última hay 50, y no importa: se mide desde la anterior.
- **B2 es otro.** Tiene otra identidad, aunque comparta el equipo y la dirección.
- **B5 es otro.** Cambia el equipo.
- **B6 es otro.** Pasaron 40 minutos desde B4.
- **B7 y B8 son dos casos.** A las dos les falta la identidad, y dos datos que faltan no son el mismo dato.

Son seis casos. Cada alerta está en uno solo. Si estuviera en dos, alguien la investigaría dos veces; si no estuviera en ninguno, nadie la vería.

## Por qué no alcanza con la dirección

Es tentador agrupar solo por la dirección, porque casi siempre está. Falla de dos maneras:

- **Junta asuntos distintos.** B1 y B2 salieron de `10.6.1.8`, la computadora de la entrada. Una dirección señala un equipo, y ahí se sienta más de una persona.
- **Separa un asunto.** B1 y B3 son la cuenta de Dana borrando fichas. Cambió la computadora, y con ella la dirección.

La dirección sirve como pista. No reemplaza a la identidad.

## Lo que la regla no sabe

Los casos de B1, B5 y B6 son de la misma identidad y de la misma mañana. La regla los separa, y puede que convenga leerlos juntos. También puede juntar de más: con `salon`, dos personas distintas quedan en un mismo caso. Por eso el caso dice que la cuenta es compartida. También separa de más: B7 y B8 pueden ser lo mismo. Se prefiere ese error porque se nota, ya que los dos casos muestran el mismo equipo y casi la misma hora. Si se juntaran, parecería que se sabe algo que nadie sabe.

Juntar no prueba que todo lo haya hecho una sola persona. Solo dice por dónde empezar a mirar.

Antes del chequeo, tapá la lista y decí de memoria las tres condiciones.

> **Fuente:** reunir datos relacionados que anotaron distintas fuentes sale de DE.AE-03, R2, de la [SP 800-61r3](https://doi.org/10.6028/NIST.SP.800-61r3) del NIST, dominio público en Estados Unidos. Cambios: idea resumida en español. La regla de las tres condiciones, el plazo y el caso son propios.
