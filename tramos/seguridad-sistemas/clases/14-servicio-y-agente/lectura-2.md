# Un permiso prestado, por dentro

## Los campos

El permiso viaja en un **token**: un texto que un **emisor** firma y que otro programa acepta o rechaza. La firma muestra qué clave lo firmó y que nadie lo cambió. No esconde nada: cualquiera puede leer lo que dice. Este es el que recibe el agente:

```text
iss    https://permisos.example/quintral
sub    irupe
act    {"sub": "agente-riego"}
aud    planillas
scope  planillas:leer borradores:escribir
iat    10:00
exp    10:15
jti    p-118
```

| Campo | Qué dice |
| --- | --- |
| `iss`, emisor | Quién lo hizo |
| `sub`, sujeto (*subject*) | A nombre de quién se actúa |
| `act`, actor | Quién actúa |
| `aud`, destinatario (*audience*) | Ante quién sirve |
| `scope`, alcance | La lista de permisos, separados por espacios |
| `iat` y `exp` | Cuándo se emitió y cuándo vence |
| `jti` | El número de este permiso |

Las normas definen los campos. Los nombres de los permisos, como `planillas:leer`, los elige cada sistema. Un token de acceso de verdad lleva también `client_id`, el programa al que se le entregó; acá lo dejamos afuera para no repetir al agente.

En esta clase, un permiso sin `act` lo usa solo quien está en `sub`. En el de `turnos`, `sub` es `turnos` y no hay nadie más. Es una regla de esta puerta. En otros sistemas, un token sin `act` puede nombrar a la persona en `sub` y usarlo una aplicación a su nombre: a esa aplicación la nombra `client_id`. Que falte `act` no prueba que haya actuado la persona.

El emisor firma con P-384, un tipo de clave de uso común, **por ahora**. No es poscuántica: no está pensada para resistir a una computadora cuántica grande, y habrá que reemplazarla.

## De dónde sale

1. El agente le muestra al emisor quién es, con **su** credencial.
2. Irupé aprueba el pedido: qué permisos, para qué tarea, hasta cuándo.
3. El emisor comprueba que ella tenga esos permisos y firma el token.

Nadie presta lo que no tiene. Y prestar no es copiar: Irupé también puede leer los pagos y borrar planillas, y nada de eso está en `scope`. Si el agente le pasara una parte de la tarea a otro, el permiso nuevo podría ser igual o más chico, nunca más grande.

## La puerta

Entre el agente y los archivos va una pieza que decide cada acción: la **puerta**. Es un programa común, con reglas fijas. El agente pide; la puerta contesta. No le pregunta al agente por qué lo pide ni lee sus explicaciones: así, un texto que convenza al modelo no le abre nada nuevo.

En cada pedido mira:

1. **La firma y el emisor.** Si no pasan, lo que diga el token no cuenta.
2. **El destinatario.** ¿Es para esta puerta?
3. **El vencimiento.** Desde la hora de `exp`, no vale más.
4. **El actor.** ¿Quien llama es quien puede usar este permiso? Si hay `act`, es ese; si no, `sub`.
5. **El permiso.** ¿Lo que pide está en `scope`?

El punto 4 tiene una trampa. Un token se puede copiar, y `act` dice para quién se hizo, no quién lo trajo. Por eso quien llama tiene que mostrar además su propia credencial. La puerta compara las dos cosas.

La puerta sirve si no hay otra entrada. Si el agente pudiera abrir la carpeta directamente, nada de esto lo frenaría.

## Un caso resuelto

Son las 10:05. `agente-riego` ya mostró quién es, y presenta el permiso de arriba. Pide **escribir** `planillas/semana-52.csv`.

1. La firma, el emisor y el destinatario están en orden. No venció.
2. ¿El actor? `act` dice `agente-riego`, y es quien llama. Bien.
3. ¿El permiso? Hace falta `planillas:escribir`. La lista tiene `planillas:leer` y `borradores:escribir`. **Se rechaza**, por permiso.

Irupé puede escribir ahí, y el agente actúa a su nombre. No alcanza: ella no le prestó eso. El agente deja su borrador en `borradores`, y ella decide si lo pasa.

## Para completar

El mismo permiso. La primera fila está resuelta. Completá las otras:

| Hora | Quién llama | Qué pide | ¿Se cumple? ¿Qué decide? |
| --- | --- | --- | --- |
| 10:05 | `agente-riego` | Leer `pagos/jornales.csv` | No: el permiso. Falta `pagos:leer` |
| 10:06 | `etiquetas`, otro servicio | Leer `planillas/semana-51.csv` | … |
| 10:14 | `agente-riego` | Escribir `borradores/semana-52.csv` | … |
| 10:15 | `agente-riego` | Leer `planillas/semana-51.csv` | … |

> **Fuente:** `act`, `scope` y a quién nombra cada campo, de los §§4.1 y 4.2 del [RFC 8693](https://www.rfc-editor.org/rfc/rfc8693.html). Los campos de un token de acceso y lo que comprueba quien lo recibe, de los §§2.2 y 4 del [RFC 9068](https://www.rfc-editor.org/rfc/rfc9068.html). Que desde la hora de `exp` no se acepta, del §4.1.4 del [RFC 7519](https://www.rfc-editor.org/rfc/rfc7519.html). Las tres normas solo se enlazan. Que el permiso solo se achica al pasarlo y que la decisión va separada del razonamiento del agente, de los principios 02, 07 y 08 de [Design Tenets for Agent Identity Management Systems](https://www.nist.gov/blogs/cybersecurity-insights/design-tenets-agent-identity-management-systems), del NIST, dominio público en Estados Unidos. Que cada pedido se comprueba fuera del modelo, de la medida 7 de [LLM03:2026 Excessive Agency](https://genai.owasp.org/llm2026/llm032026-excessive-agency/), de OWASP GenAI Security Project, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Que hay que apurar el paso a la criptografía poscuántica, del [aviso del NIST](https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security) del 3 de diciembre de 2026; elegir P-384 mientras tanto es decisión de este tramo. Comparar el actor con quien llama es una regla de esta clase. El caso es propio.
