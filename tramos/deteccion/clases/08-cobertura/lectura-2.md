# Qué forma se escapa y qué hueco cerrar (9 min)

Lo mismo se puede hacer de varias maneras, y cada una deja un rastro distinto. Summiting the Pyramid las llama *implementations*; acá decimos **formas**. Su ejemplo es crear una tarea programada en Windows: se puede con un comando, con PowerShell, tocando el registro del sistema o con un archivo XML. Una regla que mira el comando no tiene por qué ver las otras.

Se cuenta así: si anotaste ocho formas y las pruebas muestran que la regla ve dos, son **2 de 8**. Eso no prueba que las otras seis sean invisibles. Dice que no tenés evidencia de que se vean.

## La misma hipótesis, forma por forma

**Caso ficticio.** Volvemos a la cooperativa de miel. La regla G1 avisa cuando una cuenta falla cinco veces y después entra. En `balanza`, el único equipo `probada`, se ensayaron las tres formas anotadas:

| Forma de usar una cuenta ajena | Qué queda en ingresos | ¿Avisó G1? |
| --- | --- | --- |
| Probar contraseñas hasta acertar | Varios fallos y un ingreso | Sí |
| Entrar con una contraseña que ya se conoce | Un ingreso correcto, como cualquier otro | No |
| Usar la sesión que alguien dejó abierta | Nada: no hubo ingreso | No |

La frase honesta tiene dos cuentas: «se ve **una de tres formas**, en **uno de tres equipos**». Con una sola, quien la lee completa la otra a favor.

Esta hipótesis se parece a la técnica T1078, *Valid Accounts*, de ATT&CK, el catálogo público de MITRE. En un mapa de técnicas, G1 alcanzaría para pintarla de verde. MITRE misma avisa que cubrir categorías enteras de ATT&CK no garantiza una defensa completa. Tampoco tu lista de formas: tiene las que se te ocurrieron.

## Cada hueco pide otro trabajo

| Por qué no se ve | Qué lo arregla | Qué no lo arregla |
| --- | --- | --- |
| No llega el registro | Que llegue | Otra regla sobre un registro vacío |
| Ninguna regla lo busca | Escribir una y probarla | Volver a probar la que ya está |
| La regla no se probó, o cambió | Probarla en ese equipo | Escribir otra |
| La regla falló al probarla | Buscar por qué y corregirla | Repetir la prueba igual |
| Ninguna fuente guarda ese rastro | … | … |

Completá la última fila antes de seguir. Pensá en la sesión abierta: ¿serviría una regla mejor sobre los ingresos?

## Elegir, y aceptar el resto por escrito

Nunca alcanzan las horas para todo. Para elegir sirven tres preguntas:

- **¿Qué daño haría?**
- **¿Te enterarías de otra manera**, y a tiempo? Una copia que falta se nota al revisar las copias. Una lista de lectores que se filtró puede no notarse nunca.
- **¿Cuánto cuesta** cerrarlo?

«Cuántas filas quedan en verde» no está en la lista. Lo más barato de pintar no siempre es lo que más importa.

Por lo mismo, que una regla no haya avisado no alcanza para retirarla: si mira algo grave que nada más mira, queda.

Lo que no elegís se **acepta**, y eso se escribe: qué no se va a ver, por qué se deja y qué día se vuelve a mirar. Por ejemplo: «En `oficina` no sabemos si G1 avisa. Se deja porque ahí no se manejan pagos. Se revisa el 15 de febrero». Sin fecha, un hueco aceptado se vuelve un hueco olvidado.

La tabla terminada le dice a cualquiera por dónde pasar sin ser visto. Guardala con el mismo cuidado que una clave.

> **Fuente:** la idea de *implementation*, el ejemplo de la tarea programada, la cuenta de 2 de 8 y parte de las causas de un hueco, de [Implementation Coverage](https://center-for-threat-informed-defense.github.io/summiting-the-pyramid/detection-ttv/detectioncoverage/implementationcoverage/), en Summiting the Pyramid, del Center for Threat-Informed Defense de MITRE, [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Que conviene proteger la lista de lo que se detecta, de [Detection practices](https://www.ncsc.gov.uk/collection/building-a-security-operations-centre/detection/detection-practices), del NCSC británico, [OGL v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Cambios: paráfrasis en español, y el caso y la tabla de arreglos son propios. Solo enlace: [ATT&CK, términos de uso](https://attack.mitre.org/resources/legal-and-branding/terms-of-use/) y [T1078](https://attack.mitre.org/techniques/T1078/).
