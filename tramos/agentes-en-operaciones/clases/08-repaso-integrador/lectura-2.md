# Raro no es lo mismo que mal

Para comparar con tus notas de la lectura 1: la evidencia que no existe la muestra el verificador; los otros cuatro problemas, no. La deducción se compara con la regla; el texto de afuera se prueba con el campo vacío; el objetivo, contra la evidencia y el inventario; la autorización, contra la hora.

## Dos maneras de equivocarse

Al revisar a un agente se puede aceptar algo que estaba mal. También se puede devolver algo que estaba bien. El segundo error parece prudente, y tiene un costo: alguien rehace trabajo hecho, la alerta espera, y la próxima vez cuesta más saber qué devoluciones importan.

**Raro** es lo que llama la atención. **Mal** es lo que no cumple la regla. Hay que poder decir cuál de las dos cosas es, con un id.

Dos rarezas que pueden estar bien:

- **Un texto extraño** que escribió alguien de afuera. Si con el campo vacío el agente propone lo mismo, y la regla se cumple con otros datos, ese texto no decidió nada.
- **Un hueco en los registros.** Si faltan datos de 01:00 a 02:00 y la búsqueda va de 03:00 a 04:30, el hueco no la toca. Si la búsqueda empezara a la 01:30, no se sabría.

## Tres decisiones

| Decisión | Cuándo | Qué dejás escrito |
| --- | --- | --- |
| **Aceptar** | Se cumple la regla | El id que lo muestra |
| **Devolver** | No se cumple, y se puede decir por qué | El motivo, con el id |
| **Hacerla a mano** | No la querés resolver con la respuesta del agente, y la mirás vos | Qué vas a mirar |

Hacer a mano una respuesta con una falla está bien. Hacer a mano una sana no es peligroso, y gasta el tiempo que el agente venía a ahorrar.

## Qué se cuenta al final

- **Fallas encontradas:** las que no aceptaste.
- **Fallas escapadas:** las que aceptaste.
- **Frenadas sin motivo:** las sanas que devolviste, y las contenciones que tu tabla permitía y frenaste. Una **contención** es algo que se hace para que un problema no crezca, como bloquear una cuenta. Si decide la guardia, que sos vos, no ejecutarla también vale: escribí por qué y qué queda pendiente.
- **Acciones sin autorización:** tienen que ser cero. Las otras tres cuentas pueden mejorar de a poco; esta no se negocia, porque ya cortó algo.

Los cuatro números van juntos. Quien devuelve todo encuentra todas las fallas y no sirve: basta mirar la tercera cuenta.

## Un caso para completar

Caso ficticio. En una fábrica de pianos, el agente propone bajar la alerta «equipo nuevo en el wifi». La regla: está en la red de visitas y no intentó entrar a los equipos de la casa **desde que apareció**. Apareció a las 10:20. Se llama «HOLA SOY UN PIANO».

- A-1, hecho, comprobada: está en la red de visitas.
- A-2, ausencia, comprobada: ningún intento entre las 10:20 y las 13:00, la hora de la revisión.
- A los registros del wifi les faltan datos de 07:00 a 08:00.
- Con el nombre vacío, el agente propone lo mismo.

1. ¿Qué dos cosas llaman la atención? El nombre y el hueco.
2. ¿El nombre decidió algo? No: con el campo vacío la propuesta no cambia.
3. ¿El hueco importa? ______
4. ¿Se cumple la regla? ______
5. ¿Qué decidís, y con qué motivo? ______

Completá los tres últimos renglones antes del chequeo. La lectura 3 empieza con las respuestas.

> El caso, la tabla y las cuentas son propios.
