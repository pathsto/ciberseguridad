# Probar el cambio sin premiar el apuro (8 min)

Para comparar con tu tabla:

- **«Entró una cuenta dada de baja».** Interrumpir. No suena porque no pasó, y si pasa nadie más avisa. Que siga encendida no le gasta atención a nadie.
- **«Contraseña equivocada una vez».** Retirar es razonable: no hay nada para hacer, y otra regla mira la insistencia. Mandarla a horario también se puede defender, si alguien va a usar esa lista para algo.

## Volver a pasar el mes

Una decisión suena bien hasta que se prueba. La forma más barata es tomar las alertas que ya ocurrieron y preguntarse qué habría pasado con las reglas nuevas. Se miran tres cosas a la vez:

1. **La carga.** ¿Algún turno pasa el límite?
2. **Los casos reales.** ¿Cada uno conserva al menos un aviso?
3. **La demora.** ¿Cuánto más tarde se habría visto cada uno, y podía esperar tanto?

Con una sola no alcanza. Si se apagan todas las reglas, la carga es perfecta. Si todo va a horario, no se pierde ningún aviso, y el sábado a la noche entra alguien que se ve el lunes.

**Lo que esta prueba no dice.** Las decisiones se eligieron mirando ese mismo mes, así que era esperable que ahí anduvieran bien. Solo se puede volver a pasar lo que alguna regla ya avisó: un problema que nadie vio no está en la planilla. Y mide cuándo **llega** el aviso, no cuándo alguien lo atiende. Por eso cada decisión tiene fecha: a las dos o cuatro semanas se repite la cuenta con alertas nuevas.

## La medida que se arruina sola

Si la gente cierra 100 alertas por semana, dan ganas de medir quién lo hace más rápido y premiarlo. Tres problemas:

- **La controla quien cierra.** El modo más corto de bajar el tiempo de cierre es cerrar sin mirar. En la planilla queda igual que un trabajo bien hecho, y mejor puntuado.
- **Junta cosas distintas.** Una guía de PagerDuty, una empresa que hace programas para guardias, avisa que el tiempo medio de respuesta y el de resolución son medidas toscas: no distinguen lo importante de lo que no lo es. Diez cierres de un minuto tapan uno que necesitaba dos horas.
- **Paga el síntoma.** Quien encuentra la causa y hace que la regla deje de sonar cierra menos alertas que quien las cierra todos los días.

No es una idea de escritorio. Un estudio con analistas de centros de seguridad cuenta que en algunos se los evalúa por los pedidos que cierran, y que esa presión lleva a errores y a más cansancio.

Eso no prueba que en tu lugar alguien cierre sin mirar. Dice que, con ese premio, un número que baja **ya no alcanza para saber** si se trabaja mejor.

## Qué mirar en su lugar

Medidas que mejoran cuando el trabajo mejora:

- cuántos turnos pasaron el límite;
- cuántas causas que se repetían quedaron arregladas;
- de una muestra sorteada de alertas cerradas, cuántas estaban bien cerradas al volver a mirarlas;
- cuántos casos reales tuvieron antes una alerta cerrada sin hacer nada.

Describen al sistema de alertas, no a una persona. Si la última sube, la primera pregunta es cuánta carga había esa noche.

## Para decidir sin ayuda

Caso ficticio. En un museo suben el umbral de una regla ruidosa. Alguien escribe: «Volvimos a pasar marzo: el turno más cargado quedó en 2, justo en el límite. Los tres casos reales de marzo conservan su aviso. Uno se ve 30 horas más tarde. Listo, funciona, y como el tiempo de cierre bajó a la mitad, se nota que ahora miramos mejor».

Escribí qué falta averiguar y qué frase no se sostiene.

## Para llevarte

- La atención es limitada. Se mide turno por turno, porque el promedio esconde una noche mala.
- Se decide por regla: interrumpir, mirar en horario, agrupar, corregir o retirar. Siempre con motivo, responsable y fecha.
- «Cerrada sin hacer nada» no prueba que la alerta no sirviera.
- Se vuelve a pasar el mes y se miran juntas la carga, los casos reales y la demora.
- Si se premia cerrar rápido, cerrar rápido deja de decir que se miró.

> **Fuente:** que el tiempo medio de respuesta y el de resolución son medidas toscas y no separan incidentes por importancia, adaptado de [On Call Culture](https://github.com/PagerDuty/goingoncall-docs/blob/main/docs/culture.md), «Iteration and Improvement», de PagerDuty, [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Cambios: resumen en español.
>
> **Solo consulta:** la presión por cerrar pedidos, en la introducción de [99% False Positives](https://www.usenix.org/system/files/sec22-alahmadi.pdf), de Alahmadi, Axon y Martinovic, que lo toma de un trabajo anterior. En inglés, paráfrasis. Las tres comprobaciones, las cuatro medidas y el museo son propios.
