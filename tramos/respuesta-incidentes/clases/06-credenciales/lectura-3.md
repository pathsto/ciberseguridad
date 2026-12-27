# En qué orden (8 min)

Cuando hay varias credenciales para cambiar, el orden decide si quien entró queda afuera o se lleva también las nuevas.

## Desde dónde

Los cambios se hacen **desde un equipo que no estuvo comprometido**. Si creás una clave en el equipo tocado, quien está ahí la lee en el momento, y cambiaste una clave expuesta por otra.

**Aislar** un equipo es desconectarlo de toda red. Se hace antes, y corta el camino por el que se irían las nuevas. No devuelve lo que ya se copió: por eso, después de aislar, todavía hay que cambiar.

## Primero, la que lee otras

Mirá el recorrido de la primera lectura. Si una credencial abre un lugar donde se guardan otras, va antes que ellas:

> **No entregues una clave nueva en un lugar que quien entró todavía puede leer.**

En la escuela de música, `token-avisos` se guarda en `aulas`. Si Yanina entrega el token nuevo mientras `ssh-taller` sirve, quien entró vuelve a `aulas` y lo lee. Primero anula `ssh-taller`, y después entrega el token.

Fuera de esa regla hay muchos órdenes buenos. Entre ellos, conviene cerrar antes lo que más daño puede hacer.

## ¿Cortar o no cortar?

Mirá el daño, no la incomodidad:

- **No se ve daño en curso:** crear, entregar y anular. El servicio no para. Cada minuto con la vieja viva igual cuenta: no se deja para mañana.
- **El daño sigue y no se puede reparar:** anular ya, aunque el servicio pare. Un mensaje falso que salió no vuelve; un servicio parado quince minutos, sí.

Parar un servicio puede ser lo correcto. Lo que no va es que pare **porque nadie pensó el orden**. Si se corta, alguien con permiso lo decide, y queda anotado cuánto duró y por qué.

En la Radio Comunitaria Totoral, una organización inventada, Marta autoriza los cortes, y dejó escrito que Iván puede pausar al agente sin preguntar. Un **agente** es un programa que usa un modelo de IA para elegir pasos y los ejecuta.

## Cómo se comprueba

«Ya cambié todo» no es una prueba. Se comprueban tres cosas:

1. **Con cada credencial vieja se prueba entrar, y no abre.** También con las sesiones. Se prueba solo en sistemas propios.
2. **Quien la usaba trabaja con la nueva.**
3. **Lo que no estaba expuesto sigue igual.**

Esa prueba dice cómo está **ahora**. No dice qué pasó antes: para saber si alguien usó una clave hay que mirar los registros, y puede que no alcancen.

## Cómo queda escrito

En la **bitácora**, la lista de lo que se supo, se decidió y se hizo. Las horas van en UTC, la hora de referencia que es igual en todas partes, y por eso terminan en `Z`:

```text
numero,hora_hecho,hora_anotado,quien,tipo,que,motivo,evidencia,corrige
4,2027-05-04T15:05:00Z,2027-05-04T15:06:00Z,yanina,accion,Anular ssh-taller,"Abre aulas, donde se va a guardar el token nuevo",paso 1,
5,2027-05-04T15:20:00Z,2027-05-04T15:21:00Z,yanina,accion,Cambiar token-avisos,Entregado con ssh-taller ya anulada. Los avisos no pararon,pasos 2 a 4,
```

`hora_hecho` es cuándo pasó, y `hora_anotado`, cuándo se escribió. En `tipo` va `hecho`, `decision`, `accion` o `pregunta`. En `evidencia` va dónde se puede comprobar, como el paso del plan. La última columna es para el número de la entrada que se corrige.

## Para decidir sin ayuda

**Caso ficticio.** En un taller de cerámica entraron a la computadora del mostrador. Ya está aislada. Ahí estaba la clave `ssh-horno`, que abre el servidor donde un programa guarda `token-tienda` y publica las piezas en venta. Ahora mismo, alguien está publicando con ese token piezas que no existen, y hay gente pagando. Escribí en tu hoja qué anulás primero, qué anulás antes de entregar el token nuevo y qué anotás sobre el corte. La respuesta está al final de la solución de la práctica.

## Para llevarte

- Expuesta es la que se pudo leer, y también la que se lee con otra expuesta.
- Borrarla de un archivo no la desactiva. Se anula en la puerta que la acepta.
- Se cambia desde un equipo limpio, y primero la que permite leer otras.
- Contraseña y después sesiones. Crear, entregar y anular, salvo que el daño siga: ahí se corta, y se anota.

> **Fuente:** que después de un incidente hay que mirar qué claves alcanzó quien entró y cambiar las que hagan falta, de «Compromised Data» y «Apply Additional Mitigations» en [Security Incident Response](https://github.com/PagerDuty/incident-response-docs/blob/master/docs/during/security_incident_response.md), de PagerDuty, [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Cambios: paráfrasis en español. La regla de entrega, los criterios del corte, la bitácora y los casos son propios.
