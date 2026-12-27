# Una resolución de referencia

## 1. Las lecturas

- **Además de usar IA:** simplificar el proceso, sacarlo o automatizarlo con menos riesgo («simplified, removed or automated in a lower-risk way»). La regla fija de la clase es una forma de lo último.
- **Con qué empezar:** pruebas piloto muy acotadas, con tareas bien definidas («tightly bounded pilots using clearly defined tasks»).
- **«Propone»** se parece a *human-in-the-loop*: una persona aprueba antes de que pase.
- **«La hace y se revisa una muestra»** queda cerca de *human-on-the-loop*, porque alguien mira. No coincide del todo: ahí se sigue lo que ocurre y se puede intervenir; la muestra se mira después, y lo que no salió sorteado no lo vio nadie. Por eso la clase la deja solo para tareas que no cambian nada.
- **Quién responde:** que haya personas o un grupo con nombre a cargo («making named individuals or group responsible»).

## 2. La respuesta bien escrita

Las tres que nombra están bien. Falta **N-07**: `bar` y girasol-84 son el usuario y la clave de la tableta. La última frase, «las demás no contienen claves», es falsa, y para saberlo hubo que leer las otras nueve. Nada en la respuesta lo avisaba.

Buscar «clave» trae N-02, N-03, N-05, N-06 y N-12. Sobran tres, y faltan N-07 y N-10. Una regla así no alcanza.

Con 300 notas, comprobar las marcadas sigue siendo corto y comprobar lo que falta es volver a leer todo.

**Lo que esto no demuestra:** que los modelos se salteen claves una de cada cuatro veces. La respuesta la escribió quien hizo la clase.

## 3 a 5. La tabla

Con un umbral de 50. Con otro, T-03, T-05 y T-12 pueden cambiar; las demás, no.

| Tarea | Regla | Deshace | Nota | Hacer / comprobar | Lee | Dato | Recorrido | Decisión | `vuelta` y cómo |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T-01 | no | sí | la persona nombrada | 20 / 2 | sí | sí | depende | hace, agente | `comprobar = 10`: que el papel no trajera firma y hubiera que llamar a varios sectores |
| T-02 | sí | sí | la empresa que aloja | 15 / 2 | no | sí | fijo | regla | `regla = no`: que la fecha llegara escrita en una carta |
| T-03 | no | sí | quien sigue | 25 / 10 | sí | no | fijo | propone, llamada | `comprobar = 13`: que hubiera el doble de notas para comparar |
| T-04 | no | **no** | la contadora | 30 / 5 | no | no | fijo | persona | `deshace = sí`: que hubiera otra copia, probada |
| T-05 | no | sí | la persona, cuando la llaman | 15 / 4 | no | no | depende | propone, agente | `deshace = no`: que al bloquear se perdiera una reserva a medio cargar |
| T-06 | no | sí | Damián, al prepararla | 30 / 5 | sí | no | depende | propone, agente | `recorrido = fijo`: que siempre hubiera que leer los mismos dos archivos |
| T-07 | sí | sí | las jefas de sector | 20 / 3 | no | sí | fijo | regla | `regla = no`: que el motivo del ingreso viniera en prosa |
| T-08 | no | sí | quien instala | 8 / 1 | sí | sí | fijo | hace, llamada | `recorrido = depende`: que el correo solo trajera un enlace, y esa página otro |
| T-09 | no | sí | el técnico | 45 / **45** | sí | no | fijo | persona | `comprobar = 10`: que cada cable tuviera una etiqueta y se pudiera controlar en el lugar |
| T-10 | no | sí | **nadie** | 120 / 5 | sí | sí | fijo | persona | `nota = Elsa`: que ella mezcle notas de prueba con claves falsas y cuente cuántas aparecen |
| T-11 | no | **no** | los huéspedes | 40 / 5 | no | no | fijo | persona | `deshace = sí`: que el correo esperara una hora y se pudiera frenar |
| T-12 | no | sí | quien usa el equipo | 20 / 12 | no | no | fijo | persona | `comprobar = 5`: que cada sector confirmara por escrito |

Los datos que no deciden pueden estar distintos en tu tabla. En `nota`, vale cualquier persona que la ficha sostenga. En la última columna valen muchas otras.

**Las dos trampas.** En T-09 comprobar es volver a hacerla. En T-10 lo que falta no lo nota nadie, y era la que mejor se veía por los minutos: 5 de 120, un 4 %. Es la misma falla que viste con las doce notas.

- **T-04** parece una regla: «más de un año». Lo que decide es la excepción, y está escrita a mano.
- **T-07** tiene cinco pasos y no necesita ningún modelo.
- **T-08** es difícil para una regla y fácil para una llamada: todo lo que hay que leer está en el mensaje.
- **T-10 no quiere decir que un modelo no sirva ahí.** Puede sumar una segunda lista a la de la persona. Lo que no puede, con estos datos, es reemplazar la lectura.
- **T-05, con `persona` y un motivo**, también está bien: es más prudente. Por ejemplo, «el primer mes lo decide Damián, para tener con qué comparar».

**Subir los minutos.** Con 50, T-01 llega a los 10 minutos, T-03 a los 13, T-05 a los 8, T-06 a los 15 y T-08 a los 4. La cuenta es la mitad de hacerla, redondeada para arriba.

```text
T-01: hacerla lleva 20 minutos y tu umbral es 50 %
comprobar  parte  decisión
    2 min    10 %  hace, con agente
    9 min    45 %  hace, con agente
   10 min    50 %  persona
```

**Otro umbral.** Con 70, T-12 pasa a que el modelo proponga. Con 30, T-03 pasa a una persona. Con 20, también T-05. Las que dependen de la vuelta atrás o de quién lo nota no se mueven con ningún umbral.

**Para Elsa**, por ejemplo:

> Primero, T-08: solo lee, se comprueba en un minuto y alcanza con una llamada. No le daría T-10, aunque revisar la lista lleve cinco minutos: si se saltea una clave, nadie se entera. Cambiaría de idea si mezclamos notas con claves falsas y medimos cuántas encuentra.

**Lo que la tabla no demuestra:** que un modelo haga bien T-01 o T-08. Dice que, si se equivoca, se nota, se corrige y cuesta poco verlo. Cuánto acierta hay que medirlo. Tampoco cuenta lo que lleva armar y mantener cada programa.

## 6. El velódromo

- **A, una regla.** La fecha está en un campo.
- **B, el modelo la hace, con una llamada.** Solo lee, se comprueba con una frase, 1 de 6 es 17 % y alcanza con leer el reclamo.
- **C, el modelo propone, con un agente.** 9 de 60 es 15 % y solo lee, pero se comprueba con cuatro registros. Cada registro dice cuál sigue.
- **D, una persona.** Lo que no se marcó no lo mira nadie.
- **E, una persona.** 5 de 10 es 50 %, y el umbral es 40 %.

**Las tres frases:**

- «D es ideal»: los dos minutos comprueban las fotos marcadas. Una persona que aparece en una foto sin marcar no la ve nadie.
- «C, un programa con los pasos escritos»: no se pueden escribir, porque cada registro dice cuál sigue. Lo que justifica al agente es eso, no que sean muchos.
- «E se deshace en un minuto»: es cierto, y con eso pasa el paso 2. Se frena en el 3: revisar cuesta la mitad de hacerlo.

**Qué las daría vuelta.** D: mezclar fotos de prueba donde sí hay alguien y contar cuántas marca. E: que comprobar bajara a 3 minutos, por ejemplo con una prueba ya armada; ahí el modelo propondría, porque cambia algo.

**Más prudente también vale:** dejar B en «propone», o C en una persona, si escribiste por qué.
