# Decir qué se vería (8 min)

Una **sospecha** es algo que alguien teme: «me parece que usan la cuenta de otra persona». Es un buen comienzo y no se puede buscar. Los registros no tienen una columna que diga «raro».

Una **hipótesis** dice lo mismo de una forma que los registros pueden contradecir. Tiene cuatro piezas:

| Pieza | Pregunta |
| --- | --- |
| **Actor** | ¿Qué cuenta? |
| **Acción** | ¿Qué hizo, con la palabra que usa el registro? |
| **Lugar** | ¿En qué equipo, y en qué fuente queda anotado? |
| **Plazo** | ¿Entre qué fecha y qué fecha? |

Una **fuente** es un registro: el de ingresos, el de la base de datos, el de la red.

## Un caso resuelto

**Caso ficticio.** Un club de astronomía tiene un telescopio que se maneja desde una computadora, `cupula`. El registro `control` anota cada vez que una cuenta lo mueve. Cada persona tiene turnos, y todo cambio de turno se escribe en una lista. Nadia dice: «Creo que alguien usa mi cuenta».

La hipótesis: «la cuenta `nadia` (actor) movió el telescopio (acción) desde `cupula`, según `control` (lugar), entre el 3 y el 9 de agosto de 2026 (plazo), fuera de sus turnos».

**Antes de mirar** se escriben tres cosas más:

1. **Qué se vería si fuera cierta.** Una fila con `actor` «nadia», acción «mover» y una hora que no cae en ningún turno suyo.
2. **Qué se vería si no.** Todas las filas de `nadia` adentro de sus turnos. O ninguna fila, con el registro funcionando.
3. **Qué explicación habitual habría que descartar.** Que Nadia se haya quedado un rato más. Se descarta con la lista de turnos y preguntándole.

Recién ahora se busca. Estas son las filas de `nadia` en esa semana, en UTC:

```text
id              hora                  accion
control.log:31  2026-08-04T22:15:08Z  mover
control.log:36  2026-08-04T23:40:51Z  mover
control.log:58  2026-08-06T22:05:30Z  mover
control.log:77  2026-08-08T01:30:12Z  mover
```

Sus turnos fueron el martes 4 y el jueves 6, de 22:00 a 24:00. Tres filas caen adentro. La del sábado 8 a la 01:30 no cae en ninguno: es lo que la hipótesis decía que se iba a ver. Y no es «un rato más»: pasó más de un día desde su último turno.

## Por qué se escribe antes

Si mirás primero, cualquier cosa parece una respuesta. Ves una fila a las 23:40, te suena tarde y armás la historia alrededor. Si escribiste antes qué ibas a buscar, la fila de las 23:40 no te distrae: está adentro del turno.

El segundo punto es el que más se saltea. Si no podés decir qué se vería cuando la sospecha es falsa, ningún resultado te va a hacer cambiar de idea. Eso no es una hipótesis: es una opinión.

## Una cuenta que existe no llama la atención

**ATT&CK** es un catálogo público de técnicas de ataque, armado con casos conocidos. A usar una cuenta verdadera que no es de uno le dice *Valid Accounts*, con el número **T1078**. Explica por qué cuesta verlo: quien entra con un usuario y una clave que funcionan no necesita instalar nada raro. La fila que queda es igual a la de cualquier día.

Por eso la hipótesis no busca «una fila mala». Busca una fila común **donde no debería estar**: otra hora, otro equipo, otra tabla, una cuenta que ya tenía que estar cerrada.

En la práctica vas a leer esa página y su **estrategia de detección**, la DET0560, que dice qué registros hacen falta para notarlo en cada tipo de sistema.

> **Solo consulta:** la técnica [T1078, Valid Accounts](https://attack.mitre.org/techniques/T1078/), de MITRE ATT&CK, en inglés. Paráfrasis. La idea de escribir la hipótesis, los datos y la consulta en un mismo documento se puede ver en [WMI Module Load](https://threathunterplaybook.com/hunts/windows/190811-WMIModuleLoad/notebook.html), del Threat Hunter Playbook, de Roberto Rodriguez y colaboradores. El club, sus registros y la tabla de cuatro piezas son propios.
