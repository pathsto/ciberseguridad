# Qué prueba una prueba, y qué no (8 min)

La prueba de esta ronda llegó. ¿Qué quedó demostrado? Que **ese** pedido, desde **esa** zona, por **ese** camino y con **esa** regla, terminó en un aviso **a esa hora**. Cada «ese» es un límite.

**Caso ficticio.** Una escuela de ala delta tiene tres zonas: `aulas`, `taller` y `agente`, donde trabaja un agente de IA. La prueba sale de `aulas` cada hora y siempre llega. Aun así:

- **Otra zona.** El sensor mira la interfaz de `aulas`. Lo que pide `agente` no pasa por ahí, y la prueba no se entera. Por eso conviene **una prueba por zona**.
- **Otra regla.** La regla que reconoce la prueba anda. La que busca pedidos a `/legajos` puede tener un número mal copiado en la lista que usa el script. Por eso se prueba **un evento por alerta**, por lo menos cada vez que se cambia algo.
- **Otra hora.** Entre la prueba de las 10 y la de las 11, el sensor pudo caerse y volver.

## ¿Y quién mira al que mira?

El script escribe `FALLA` cuando falta una prueba. Pero si el script no corre, tampoco escribe eso. **La falta de `FALLA` no es una buena noticia: la buena noticia es un `PRUEBA … bien` con la hora de hoy.**

Por eso el script deja un renglón en cada pasada, también cuando está todo bien. Y algo que no depende de él espera ese renglón: una persona con un horario fijo o un programa en otro equipo. La pregunta que hace es corta: ¿de qué hora es la última pasada?

Siempre queda un último eslabón que nadie controla. No se elimina: se elige uno simple y se anota cuál es.

## Después de un arreglo, se prueba todo

Un cambio en un paso puede romper otro. Si alguien achica el filtro para sacar un permiso de más, puede cortar el pedido de prueba. Entonces, después de tocar algo, se vuelve a pasar **la tabla entera**:

1. Los accesos permitidos, que tienen que pasar.
2. Los prohibidos, que tienen que fallar.
3. Un evento por cada alerta, que tiene que llegar a la lista.
4. El sensor apagado un momento, para ver si algo lo avisa.

Una red con todo cortado cumple el segundo punto. Un sensor que avisa con todo cumple el tercero. Ninguno de los dos alcanza solo.

El último punto es el que se suele saltear. Si apagás el sensor y nadie se entera, encontraste una falla sin que pasara nada malo.

## Para decidir sin ayuda

**Caso ficticio.** En la escuela, el lunes a la mañana los últimos renglones de la lista son estos, y son las 9:40:

```text
== ronda 511, revisada 2026-12-14T07:00:09Z
PRUEBA  aulas: bien
== ronda 512, revisada 2026-12-14T08:00:08Z
PRUEBA  aulas: bien
```

Las 9:40 son la hora UTC. Hay una ronda por hora, a la hora en punto. Alguien dice: «Todo bien: no hay ninguna `FALLA`, y nadie pidió los legajos». Antes del chequeo, anotá qué renglón falta y qué dos partes de esa frase no se sostienen. La lectura no lo resuelve.

## Para llevarte

- Que no haya avisos puede querer decir que no pasó nada o que nadie miraba. Un evento de prueba permite distinguirlo.
- El corte está en el primer paso que recibió el pedido y no lo entregó.
- Una prueba vale para su zona, su regla y su hora.
- Buscá el renglón que dice que hoy anduvo, no la falta de errores.
- Después de cada arreglo: lo permitido, lo prohibido, un evento por alerta y el sensor apagado.

> **Fuente:** los casos, los límites de la prueba y la lista de cuatro puntos son propios. La idea de vigilar también las partes del sistema que vigila sale de [SP 800-94](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-94.pdf), §3.3.2.2, del NIST, dominio público en Estados Unidos. Cambios: paráfrasis en español.
