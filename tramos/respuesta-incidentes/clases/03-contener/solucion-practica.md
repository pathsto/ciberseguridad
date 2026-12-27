# Solución: una hora, de a diez minutos

Tus planes y tus frases pueden ser otros. Las salidas de esta página son reales: salieron de `simular.py` y `revisar.py` con los archivos de `solucion/`. Los casos y sus números son inventados.

## 1. Dos textos en inglés

- **En qué se basa la decisión:** en las políticas y los procedimientos que ya existen para contener, y en el riesgo que el equipo estima para ese incidente: «existing policies and procedures» y «the team's assessment of the risk».
- **Qué pensar antes:** qué le hace cada forma de contener al trabajo: «The organization should also consider in advance the impact».
- **Más fácil y más rápido:** tener criterios y procedimientos: «if the organization has criteria and procedures in place».
- **No dice que todos:** «Most incidents require some form of containment». La mayoría, no todos. El caso 5 es de los otros.

## 2. La tabla

| Medida | Qué frena | Qué sigue | Qué se pierde |
| --- | --- | --- | --- |
| Pausar al agente | Lo que hace el agente | Todo lo demás | `nada` |
| Suspender la cuenta | Lo que alguien hace con esa cuenta | Los programas que ya empezaron y las demás cuentas | `sesiones` |
| Cortar la salida | Lo que el equipo manda a internet | Lo que pasa adentro y lo que llega desde afuera | `conexiones` |
| Aislar el equipo | Lo que sale y lo que entra | Los programas que corren adentro | `conexiones sesiones` |
| Apagar en orden | Todo, cuando termina de apagarse | Nada en ese equipo, pero al cerrar algo puede borrar rastros | `conexiones sesiones procesos tmp` |
| Quitar la corriente | Todo, en el momento | Nada en ese equipo | `conexiones sesiones procesos tmp registro` |

- **A quién deja sin trabajar:** pausar, a quien espera lo que arma el agente. Suspender, a quien usa esa cuenta. Cortar la salida, a lo que se publica en internet. Las otras tres, a todos los que usan el equipo por la red.
- **Quién la autoriza:** Marta, o quien dirige si ella no contesta. Iván puede pausar al agente sin preguntar. Nadie decide sobre su propia cuenta.
- **Cómo se vuelve atrás:** reanudar al agente; habilitar la cuenta con una clave nueva; sacar el corte; reconectar; y encender, después de copiar el disco. Encender no devuelve lo que estaba en la memoria.

**También vale una tabla más prudente,** como poner `procesos` en pausar al agente, porque en otro sistema la pausa puede cerrarlo. El verificador te lo pregunta con un `mirá`, y no es un error.

## 3. Los casos 1 y 2

**Caso 1: cortar la salida, y después juntar `procesos` y `tmp`.** El daño sigue y no se repara, así que primero se frena. El camino es una conexión hacia internet.

```text
c1-t1  13:00  cortar la salida
    daño: frenado. 30 grabaciones copiadas afuera
    se pierde: conexiones
    parado: la publicación de la grilla en la página
```

El costo es una pregunta: a qué dirección salía la copia. En esta radio no hay otra fuente, porque el router no guarda conexiones. Se anota y se sigue. En el simulador la conexión desaparece en el momento; en Linux puede seguir unos minutos en la lista, y conviene mirarla apenas se corta.

- **Suspender `ivan` no frena:** el programa ya está corriendo y no necesita la cuenta.
- **También valen aislar, apagar en orden y quitar la corriente.** Aislar deja además a Lucía sin la grilla. Las otras dos se llevan también el programa y su lista. Con cualquiera de las tres, el verificador pregunta por qué no alcanzaba con cortar la salida.
- **Juntar primero no vale,** aunque sean las conexiones: son 20 entrevistas más.

**Caso 2: juntar `sesiones` y después suspender `lucia`.** El daño sigue, pero se deshace con un botón. La dirección, en cambio, se ve solo mientras la sesión está abierta. Esperar diez minutos cuesta dos horarios en un borrador.

- **Suspender primero también pasa:** son dos horarios menos y se pierde la dirección, que tiene que estar en tu tabla o en la bitácora. El verificador te pregunta por qué no esperaste.
- **Cortar la salida no frena:** la sesión llega desde afuera.
- **Decide Marta o Iván.** Lucía ayuda contando qué hizo ella, pero la cuenta es suya.

## 4. Los casos 3, 4 y 5

**Caso 3: pausar al agente, y después juntar `procesos` y `tmp`.** Las seis medidas frenan. Pausar no se lleva ningún rastro y deja parada solo la grilla de mañana. Además, Iván ya tenía permiso. Suspender `avisos` también vale: el agente sigue con la grilla, y es Lucía la que no puede contestar. Los correos que ya salieron necesitan otro que los corrija; eso no es contener.

**Caso 4: cortar la salida, y después juntar `procesos` y `tmp`.** Es la misma medida que en el 1, con una diferencia: acá no se pierde ninguna respuesta, porque hay otra copia de las conexiones.

```text
  ¿A qué dirección salían las fichas?
    se puede contestar: hay otra copia, en el router
```

Recepción usa la red de adentro y sigue trabajando. **Aislar o apagar también frenan,** y dejan a 34 personas citadas sin que nadie vea su turno. Si elegiste una de esas, tu motivo tiene que decir qué ganabas y cómo se atendía mientras tanto, por ejemplo con la lista impresa antes de reconectar.

**Caso 5: juntar `procesos`, después `tmp`, y no cortar nada.** El daño terminó a las 03:40 y hay una copia abierta y comprobada. No es que no haya que hacer nada: el programa termina a las 12:30, así que va primero. Aislar, apagar o suspender `emision` antes de las 12:15 deja sin salir un programa, y no frena nada que esté pasando.

- **También vale cortar algo después de juntar,** si tu motivo es que no se sabe cómo entraron. Que el daño haya terminado no dice que no pueda volver. Esa pregunta queda abierta en la bitácora, con su hora de revisión.
- **Si juntaste `tmp` primero** y `procesos` en los tres primeros turnos, llegaste igual.

## Una bitácora posible

Con estas entradas, el verificador no marca ninguna `FALLA`:

```text
numero,hora_hecho,hora_anotado,quien,tipo,que,motivo,evidencia,corrige
1,2027-06-14T13:00:00Z,2027-06-14T13:01:00Z,marta,decision,Cortar la salida de grilla. Revisar a las 14:00,"Cada diez minutos salen 20 grabaciones y no vuelven. Se pierden las conexiones, y con ellas la dirección",c1-t1,
2,2027-06-14T13:01:00Z,2027-06-14T13:02:00Z,ivan,pregunta,¿A qué dirección salía la copia?,,c1-t1,
3,2027-06-15T15:00:00Z,2027-06-15T15:01:00Z,ivan,decision,Anotar la dirección de la otra sesión antes de suspender la cuenta lucia,Lo que cambia se deshace con un botón. La dirección se ve solo mientras la sesión esté abierta,c2-t1,
4,2027-06-15T15:10:00Z,2027-06-15T15:11:00Z,ivan,decision,Suspender la cuenta lucia y cerrar sus sesiones. Revisar a las 16:00,Ya está anotado desde dónde se usaba,c2-t2,
5,2027-06-16T18:00:00Z,2027-06-16T18:01:00Z,ivan,decision,Pausar a asistente-programacion. Revisar a las 18:30,"Manda correos con la fecha equivocada, y quien lo lee sale para la radio. La pausa está autorizada por escrito",c3-t1,
6,2027-06-17T11:00:00Z,2027-06-17T11:01:00Z,norma,decision,Cortar la salida a internet de turnos. Revisar a las 11:30,"Salen fichas de pacientes. Recepción usa la red del centro y sigue trabajando; aislar el equipo la dejaba sin los turnos",c4-t1,
7,2027-06-18T12:00:00Z,2027-06-18T12:01:00Z,marta,decision,No cortar nada en archivo. Revisar a las 12:30,"El daño terminó a las 03:40 y hay una copia. Cortar dejaba sin salir el programa de las 12:15",c5-t1,
8,2027-06-18T12:01:00Z,2027-06-18T12:02:00Z,ivan,pregunta,¿Cómo entraron a la cuenta emision?,,c5-t1,
```

## 5. El orden invertido

Con el caso 1:

```text
bien   son los pasos del caso 1, con el orden invertido
       tu plan: 30 grabaciones copiadas afuera; se perdió: conexiones
       invertido: 70 grabaciones copiadas afuera; se perdió: conexiones
```

**Salieron 40 grabaciones más y no se ganó ninguna respuesta.** El programa y su lista seguían en el equipo después del corte: podían esperar. Lo único que el corte se llevaba, las conexiones, se perdió en los dos.

Con el caso 2 pasa otra cosa: invertido, hay dos horarios menos cambiados y la dirección ya no se puede saber. Ahí el orden **sí** cambia una respuesta, y lo que cuesta esperar se deshace.

## 6. El archivo de fotos

1. **No está contenido.** Entre las 15:40 y las 15:45 se fueron 60 fotos. Con el cable desconectado, se fueron otras 60 entre las 15:45 y las 15:50, y 60 más hasta las 15:55. El ritmo no cambió. El programa trabaja con el disco del propio equipo y no necesita la red.
2. **Quitar la corriente, ahora.** Lo deciden Renata o Ramiro: está escrito. Son 12 fotos por minuto, y entre ellas hay de las 400 nuevas, que no tienen copia: no se reparan. Se pierden los procesos, `/tmp` y los últimos minutos del registro, y puede quedar dañado algún archivo que estuviera abierto.
   - **Apagar en orden también frena,** pero tarda unos cuatro minutos: serían hasta 48 fotos más. Vale si tu motivo es cuidar los archivos abiertos y decís ese costo.
   - **Pausar, suspender y cortar la salida no sirven acá:** no hay agente, nadie está usando una cuenta desde afuera y el equipo ya no tiene red.
   - **Cerrar solo ese programa** no está entre las seis. Si sabés hacerlo en segundos, también frena, y conserva `/tmp`. No asegura que algo no lo vuelva a iniciar: hay que seguir contando.
   - **Juntar primero no vale,** aunque el equipo ya esté sin red.
3. **Ya no se va a saber**, por ejemplo, qué tenía el programa en la memoria y qué decía la lista de `/tmp`. **Sí se va a saber** qué programa era, porque su archivo está en el disco, y lo que el registro alcanzó a guardar.
4. Una entrada posible, un minuto después de decidir:

   ```text
   numero,hora_hecho,hora_anotado,quien,tipo,que,motivo,evidencia,corrige
   1,2027-07-06T15:56:00Z,2027-07-06T15:57:00Z,ramiro,decision,Quitar la corriente de fotos. Revisar a las 17:00,"Sin red se siguen borrando 12 fotos por minuto, y las nuevas no tienen copia. Se pierden los procesos y /tmp",conteo de Renata de 15:40 a 15:55,
   ```

5. **Que no la encienda.** El programa puede volver a arrancar y seguir borrando. Además, todo lo que se escriba en ese disco puede pisar fotos borradas que quizás todavía se puedan recuperar. Primero se copia el disco, sin encender el equipo, y se trabaja sobre la copia.

## La fila que faltaba en la segunda lectura

**Las ventas van a otra computadora del mismo local.** Ese camino es la red de adentro, y cortar la salida a internet no lo toca. Aislar corta los dos.

## El club de la tercera lectura

**Cortar la salida.** La lista sale por internet y no vuelve; quienes cobran usan la red del club y siguen trabajando. Lo decide **quien dirige**, porque pasaron más de 10 minutos, y anota que la tesorera no contestó. Se pueden perder las conexiones abiertas, y con ellas la dirección, salvo que todavía aparezcan en la lista o que otro equipo las guarde. La revisión puede ser dentro de una hora: si el programa sigue ahí, el corte sigue. Aislar también frena, pero deja sin trabajar a las tres personas.
