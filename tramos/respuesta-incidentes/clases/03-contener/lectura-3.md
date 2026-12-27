# Quién decide, y hasta cuándo (8 min)

Elegir bien la medida es la mitad. La otra mitad es que alguien pueda decidirla a tiempo y que no quede puesta para siempre.

## El permiso se pide antes

El NIST dice que contener es más fácil y más rápido si ya hay criterios y procedimientos escritos. En una organización chica alcanza con una hoja:

- quién autoriza cada medida;
- quién decide si esa persona no contesta, y en cuántos minutos;
- qué se puede hacer **sin preguntar**.

En la Radio Comunitaria Totoral, una organización inventada, Marta autoriza los cortes. Si no contesta en 10 minutos, decide quien dirige. Y Marta dejó escrito que Iván puede pausar al agente sin preguntar. Pausar cuesta poco y se deshace fácil: por eso se autoriza de antes.

Nadie decide solo sobre su propia cuenta. **Esperar un permiso también es dejar que el daño siga.**

## Toda medida es provisoria

El NIST pide pensar cuánto va a durar cada una. Da tres ejemplos: un arreglo de emergencia que se saca en horas, uno que se saca en dos semanas y una solución permanente.

Por eso cada medida lleva una **hora de revisión**. A esa hora se contesta:

1. ¿Frenó? Se mira el daño, no la orden. Que alguien diga «ya corté» no lo prueba.
2. ¿A quién dejó parado, y cómo trabaja mientras tanto?
3. ¿Sigue haciendo falta? Si sigue, se pone otra hora.

Sin esa hora pasan dos cosas: el corte queda meses, o alguien lo levanta porque molesta, con el programa todavía adentro. **Frenado no es resuelto.** Si el programa sigue corriendo y se levanta el corte, el daño vuelve.

## Cómo queda escrito

Va en la **bitácora**, la lista de lo que se supo, se decidió y se hizo:

```text
numero,hora_hecho,hora_anotado,quien,tipo,que,motivo,evidencia,corrige
4,2027-03-02T13:05:00Z,2027-03-02T13:06:00Z,olivia,decision,Suspender la cuenta ventas. Revisar a las 14:00,"Cambia precios, y la dirección de la sesión ya está anotada",captura-3,
5,2027-03-02T13:20:00Z,2027-03-02T13:21:00Z,olivia,hecho,No hay precios nuevos cambiados desde las 13:05,,registro de precios,
```

La 4 dice quién, qué, por qué y hasta cuándo. La 5 dice que **se miró** si había frenado. Las horas van en UTC, la hora de referencia que es igual en todas partes; por eso terminan en `Z`. La última columna es para el número de la entrada que se corrige.

## Lo que se perdió también se escribe

Después de cortar, cada pregunta queda en uno de tres estados:

- **contestada**, porque lo juntaste o hay otra copia;
- **pendiente**: el rastro sigue ahí, sin juntar;
- **perdida**: ya nadie la va a poder contestar.

La tercera se anota con su motivo. «No se sabe a dónde iba la copia, porque se cortó antes de mirar» es una frase honesta. «La copia no fue a ningún lado» es un invento.

## Para decidir sin ayuda

**Caso ficticio.** En un club, el servidor de las cuotas manda por internet la lista de socios, con sus teléfonos. La tesorera, que autoriza los cortes, no contesta hace 15 minutos; la hoja del club dice que a los 10 decide quien dirige. Tres personas cobran en ese servidor, por la red del club. Escribí en tu hoja qué medida tomás, quién la decide, qué se pierde y a qué hora la revisás. La respuesta está al final de la solución de la práctica.

## Para llevarte

- Seis preguntas por medida: qué frena, qué sigue, qué se pierde, a quién para, quién la autoriza y cómo se vuelve atrás.
- Si el daño sigue y no se repara, primero se frena. Si se repara o ya terminó, hay tiempo de juntar.
- Alcanza la medida que corta el camino del daño, y no la más grande.
- Toda medida tiene hora de revisión, y todo lo perdido tiene su motivo escrito.

> **Fuente:** que tener criterios escritos hace más rápido contener, y los tres plazos, de RS.MI en la [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf) del NIST, dominio público en Estados Unidos. Cambios: traducción y paráfrasis. La hoja de permisos, las preguntas de la revisión, los tres estados y los ejemplos son propios.
