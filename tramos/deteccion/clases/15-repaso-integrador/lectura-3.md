# Qué se puede firmar (8 min)

La nota final la lee alguien que no vio los registros. Cada frase tiene que decir de qué está hecha:

- **Un hecho** cita su evento: «se exportó la lista, `base.csv:40`».
- **Una deducción** dice de dónde sale: «la conexión siguió a la exportación; por la cercanía, puede ser el envío».
- **Un hueco** dice qué falta y de qué horas: «no se sabe si hubo otra conexión entre las 16 y las 20».

Cuatro lugares donde una frase dice más que sus datos:

**La cuenta no es la persona.** «`coral` exportó la lista» es un hecho. «Marina exportó la lista» es una deducción, más floja todavía si la cuenta falló diez veces y entró desde el escritorio de otro.

**Un permiso vale entero.** Si coinciden la persona, la acción y el horario pero no el equipo, no cubre lo que pasó. Un permiso que se parece mucho es una pregunta para quien lo pidió, no una explicación.

**Una conexión no muestra qué viajó.** El registro de red dice desde dónde, hacia dónde y cuántos bytes. Que haya salido justo después de una exportación importa, y no prueba el contenido.

**Dos relojes no siempre alcanzan para ordenar.** Primero se corrige cada hora con el error conocido de su reloj: si adelanta, se resta. Después se compara. Si los eventos son de **relojes distintos** y la distancia es menor o igual que la suma de los márgenes, el orden es **dudoso**. Con el mismo reloj, dos horas distintas se ordenan bien aunque estén cerca, si nadie lo ajustó en el medio: comparten el error.

## La decisión

**Escalar** es llevar el caso a quien tiene más autoridad o más gente para atenderlo. No se decide por lo grave que suena. Se decide con un criterio escrito **antes** del caso, y se dice cuál se cumplió. La guía del NIST lo plantea igual: se declara un incidente cuando los hechos cumplen criterios definidos.

Un caso se puede escalar con huecos. Esperar a saberlo todo también es una decisión, y a veces la peor.

## Para decidir sin ayuda

**Caso ficticio.** Un acuario pide un permiso escrito para bajar la lista de donantes. Su criterio: se escala si alguien la baja sin un permiso que lo cubra. Tus notas:

```text
10:02:10  puerta-1   entra la cuenta coral, sin fallos          ingresos:31
10:05:00  servidor   la cuenta coral baja «donantes»            base:18
10:05:06  puerta-1   conexión a fotos.example, 9000 bytes       flujos:77
Permiso 12: Marina (cuenta coral), bajar «donantes», desde servidor, de 14 a 16 de ese día.
Relojes: puerta-1 atrasa 2 segundos, margen 1. servidor adelanta 3, margen 2.
Señales de flujos en puerta-1: faltan las de 11, 12 y 13.
```

Escribí la hora corregida de los tres hechos, si el orden entre los dos últimos es seguro, una frase de cada clase (hecho, deducción y hueco) y si escalás. La respuesta está al final de la solución de la práctica.

## Para llevarte

- Lo que no se revisó al principio aparece como una frase falsa al final.
- Por cada hecho de la línea de tiempo: ¿qué regla tenía que avisar, y avisó?
- La prueba que falla se escribe antes que el arreglo, y después se corren todas.
- Una decisión se firma con lo que se sabe, lo que se deduce y lo que falta.

> **Fuente:** el criterio definido de antemano sale de DE.AE-08, en la guía [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf) del NIST, dominio público en Estados Unidos. Cambios: paráfrasis en español. Lo demás, y los casos, son propios.
