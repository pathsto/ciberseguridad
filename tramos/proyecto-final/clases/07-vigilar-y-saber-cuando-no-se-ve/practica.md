# Vigilar La Percha Andariega

**Ayuda permitida: documentación** en las partes 1 a 7: los textos de la etapa, las dos fichas, las tres guías enlazadas y la documentación de Python. Sirven para buscar cómo se usa algo, no para que te den las reglas hechas. En la parte 8, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

La práctica suma 505 minutos en ocho partes y no entra en una sesión. Los dos mejores lugares para cortar son después de la parte 3, con la tabla única, y después de la 4, con las reglas.

El caso es ficticio y los registros son inventados. **La autorización de la ficha vale solo para tu copia, en tu computadora.** Las pruebas de la parte 6 se hacen ahí y en ningún otro sistema.

**Qué necesitás de antes.** La copia `percha` de la etapa 1, una organización ficticia que presta vestuario. Sirve igual si ya le pusiste defensas o si está sin cambios. Los escenarios de la etapa 2 y las pruebas de la 6 ayudan, y si no los tenés cada parte dice qué usar.

## 1. Leer tres partes de tres guías (35 min)

Las tres están en inglés.

**[SP 800-61r3, del NIST](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf).** En la tabla 3, leé las filas que empiezan con DE.CM, vigilar, y DE.AE, analizar lo que se encontró. Están en las páginas 23 a 26.

1. ¿Qué clases de cosas pide vigilar la recomendación R1 de DE.CM? ¿Cuáles de esas ve alguno de los cinco registros de tu copia?
2. ¿Qué pide DE.AE-03 y para qué sirve en este caso?

**[Detection practices, del NCSC](https://www.ncsc.gov.uk/collection/building-a-security-operations-centre/detection/detection-practices).** Leé «Testing use-cases». Un *use-case* es acá una regla de detección con lo que tiene que encontrar.

3. ¿Por qué no alcanza con comprobar que los campos se leen bien?
4. ¿Qué recomienda hacer con la lista de lo que detectás?

**[Verifying Third-Party Agent Execution Evidence, de OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html).** Leé la pregunta 4, «Would an omitted event be detectable?».

5. ¿Contra qué hay que comparar un registro para saber si le falta algo?
6. Si agregás un evento de prueba y aparece, ¿qué demostraste y qué no?

**Si algo no abre**, seguí con la parte 2: las lecturas alcanzan. Anotá qué preguntas quedaron sin contestar.

**Para retomar:** guardá las respuestas.

## 2. Tres escenarios y su rastro (50 min)

1. Entrá en la carpeta `proyecto`, actualizá el repositorio, guardá en una variable la carpeta del laboratorio y copiá los archivos de la entrega. Si cerrás la terminal, repetí solo el renglón de `LAB`:

   ```sh
   git -C ../ciberseguridad pull
   LAB=../ciberseguridad/tramos/proyecto-final/labs/07-vigilar-y-saber-cuando-no-se-ve
   cp -R "$LAB/plantillas/es" etapa-7
   cp "$LAB"/plantillas/*.* etapa-7/
   printf 'quincena/\ntablas/\nsin-*/\n' >> .gitignore
   ```

   El último renglón le dice a Git que no guarde esas carpetas: se pueden volver a armar. En Windows, escribí `py` donde dice `python3`. No probamos la práctica en Windows ni en Mac: si algo da distinto, anotalo.

2. Leé `ficha.md`, en la carpeta del laboratorio.

3. Armá dos semanas de registros. Con el número 27 vas a ver los mismos datos que la solución:

   ```sh
   python3 "$LAB/armar.py" --numero 27 --destino quincena
   ```

   No abras `quincena/puesto.cerrado` ni corras `medir.py` todavía: tienen las respuestas. Abrí los cinco archivos de `quincena/registros` y mirá unos renglones de cada uno.

4. Elegí tres escenarios. Si hiciste la etapa 2, sacalos de `etapa-2/escenarios.csv`. Si no, partí de la tabla de tipos de la ficha. **Al menos uno tiene que ser de los tipos A, B o C.** Uno tiene que poder verse juntando lo que dijo el agente con lo que cambió en la base.

5. Completá `etapa-7/escenarios.csv`, una fila por escenario:

   | Columna | Qué va |
   | --- | --- |
   | `escenario` | Qué pasa, en una frase |
   | `tipo` | `A`, `B`, `C`, o `-` si no es ninguno |
   | `ingresos`, `web`, `base`, `red`, `agente` | Qué dejaría en ese registro. Si no deja nada, «nada» |
   | `regla` | `R1`, `R2` o `R3`: la que lo va a buscar |

   Una fila de ejemplo, de un cuarto escenario:

   ```text
   El proveedor del modelo guarda los mensajes que le mandamos,-,nada,nada,nada,nada: la red no anota las salidas del agente,nada: dice qué herramienta usó y no qué le mandó al modelo,-
   ```

   Ninguna regla puede buscar ese escenario en estos registros. Sirve para la cobertura, no para tus tres.

6. **Predicción.** Para cada escenario, escribí qué haría una persona honesta que dejara casi el mismo rastro. Lo vas a necesitar en la parte 4.

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje.

- `can't open file`: no estás en `proyecto`, o `LAB` quedó vacía. `echo "$LAB"` muestra su valor.
- `quincena ya existe`: ya la habías armado. Usala así, o sumá `--forzar`.
- **No tenés Git.** Volvé a bajar el ZIP del repositorio y seguí sin los comandos de Git.

**Para retomar:** guardá los escenarios.

## 3. Una sola tabla (80 min)

1. Abrí `etapa-7/leer.py`. El lector de ingresos está hecho y el de la red, empezado. Mirá dos cosas del primero: devuelve siempre los mismos ocho datos, y si el renglón no tiene la forma esperada, lanza un error en lugar de inventar lo que falta.

2. Escribí los otros cuatro, **de a uno**, con la tabla de la ficha al lado. Después de cada uno, corré:

   ```sh
   python3 "$LAB/vigilar.py" quincena etapa-7
   ```

   La primera tabla cuenta renglones, leídos y rechazados. Mientras un lector no está escrito, rechaza todos los suyos. Tres pistas:
   - Lo que devuelve cada dato tiene que ser texto. El código de la web viene como número.
   - Las señales de las cinco fuentes quedan con `accion` en `senal`. Si no, la cobertura va a decir que falta todo.
   - `json.loads` ya da error con un renglón cortado. Con las comas tenés que contar las columnas vos.

3. **Predicción:** ¿cuántos renglones rechazados esperás, si son «unos pocos» entre más de cuatro mil? Guardá las tablas y mirá uno por uno los que quedaron afuera:

   ```sh
   python3 "$LAB/vigilar.py" quincena etapa-7 --salida tablas
   ```

   En `tablas/rechazados.csv` está el motivo y el texto de cada uno. Si rechazaste un renglón que se podía leer, o al revés, corregí el lector.

4. Comprobá que leídos más rechazados dan el total, en cada fuente. Después elegí una traza de `tablas/eventos.csv` que aparezca en tres fuentes y contá esa historia en dos frases.

5. Mirá el renglón «Pedidos que están en red y no en web». ¿Por qué no da cero, si no falta ninguna hora? Buscá la explicación en los rechazados.

**Para retomar:** guardá un commit. Es un buen lugar para cortar.

## 4. Tres reglas y nueve casos (150 min)

1. Leé `etapa-7/reglas.py`. Trae una regla de ejemplo, `red_sin_web`, que junta dos fuentes por la traza. Mirá sus tres respuestas:
   - No devuelve nada si la web anotó el pedido.
   - Devuelve `avisa` si la web estaba anotando y ese pedido no está.
   - Devuelve `no se sabe` si a esa hora faltaba la señal de la web, o si hay un renglón rechazado con esa traza.

2. Leé `etapa-7/casos.json`: son los tres casos del ejemplo. Un caso trae los eventos justos, escritos a mano. Las columnas que no escribís van con `-`. Todas las horas tienen señal, salvo las que nombrás en `sin_senal`. Si querés probar con un renglón que no se pudo leer, sumá `"rechazados": ["el texto"]`.

   Sacale el `#` al ejemplo en `REGLAS` y corrélo:

   ```sh
   python3 "$LAB/casos.py" etapa-7
   ```

   Después volvé a poner el `#`, y sacá sus casos de `casos.json` cuando agregues los tuyos.

3. Para cada regla, en este orden:
   1. **Escribí los tres casos antes que el código:** uno que tiene que avisar; uno permitido que se le parezca, con lo que anotaste en la parte 2; y uno en el que falte un dato y la respuesta honesta sea `no se sabe`.
   2. Escribí la función y sumala a `REGLAS`, con sus fuentes.
   3. Corré `casos.py` hasta que pasen los tres.
   4. Corré `vigilar.py` y mirá algunos avisos en `eventos.csv`. ¿Son lo que buscabas?
   5. Guardá un commit.

   **No ajustes los números para que «queden bien» mirando `medir.py`.** Elegilos por lo que sabés del caso y anotá la razón.

   Pistas de diseño, sin el código:
   - **La que junta agente y base** compara dos listas. Para cada cosa que el agente dice que hizo, ¿está el cambio? Para cada cambio del agente, ¿está anotado el pedido? Buscá por la traza, no por la hora: lo que Nadia aprueba llega mucho después.
   - No todo lo que hace el agente cambia la base. Y `mal` o `espera` también son respuestas.
   - **Una regla que cuenta** necesita tres decisiones: qué se cuenta, por quién y en cuánto tiempo. Contar pedidos y contar préstamos distintos no es lo mismo.
   - Si te falta un renglón de la otra fuente, preguntá primero si esa fuente estaba anotando a esa hora. Un minuto de margen para cada lado evita sorpresas en el borde de la hora.
   - Si dejás afuera una cuenta, por ejemplo la de Teo, anotalo: ahí tu regla no ve.

**Si algo falla:**

- `R1 se cortó`: el mensaje trae el error de Python. Casi siempre es un evento de otra fuente que no esperabas.
- Un caso `falta` da `avisa`: la regla toma un renglón que falta como prueba. Usá `vista`.
- La regla pasa sus casos y no avisa nunca en la quincena: compará un evento de tu caso con uno real de `eventos.csv`, columna por columna.

**Para retomar:** quedó un commit por regla. Es el otro buen lugar para cortar.

## 5. El tope primero, la medición después (50 min)

1. Decidí cuántos avisos por día puede mirar bien esta organización. Simón trabaja unas horas por semana y Nadia atiende los préstamos. Escribilo en `etapa-7/tope.json`, con la razón, y **guardá un commit antes de medir**: es la prueba de que lo fijaste antes.

   ```sh
   git add .
   git commit -m "Etapa 7: reglas y tope, antes de medir"
   ```

2. **Predicción:** para cada regla, ¿cuántos avisos van a ser ciertos? ¿Qué forma del problema se le puede escapar?

3. Ahora sí, abrí las respuestas:

   ```sh
   python3 "$LAB/medir.py" quincena etapa-7
   ```

   Un aviso es **cierto** si alguna de sus trazas pertenece a un problema de ese tipo que puso el programa.

4. Pegá la salida en `etapa-7/medicion.md` y completá las partes 1 a 4:
   - Qué se escapó, y qué tendría que mirar la regla para verlo. ¿Cuántos avisos de más costaría?
   - De los avisos por error, ¿alguno se evita con un dato que estos registros no tienen? ¿Cuál?
   - Si un día pasa el tope, decidí: cambiar la regla, cambiar el tope o aceptar ese día. **Escribí qué cambiaste y por qué.** Si no cambiaste nada, también.
   - Qué no se pudo medir: los escenarios que no son de los tipos A, B y C, las formas del problema que el programa no pone, y cuánto acertarían tus reglas en una quincena de verdad.

5. Si cambiaste una regla después de ver las respuestas, ya no podés medirla con la misma quincena: la ajustaste a esos casos. Armá otra con un número que no hayas usado y medí ahí:

   ```sh
   python3 "$LAB/armar.py" --numero 28 --destino sin-ver
   python3 "$LAB/medir.py" sin-ver etapa-7
   ```

   Hacelo aunque no hayas cambiado nada: muestra si el resultado se sostiene con otros datos.

**Para retomar:** guardá un commit.

## 6. Un hueco, y tu propio sistema (60 min)

1. Elegí un aviso de una de tus reglas. Hacé un duplicado de la quincena al que le falten cinco horas de la fuente que esa regla mira, con el aviso adentro. Este comando es un ejemplo: cambiá la fuente y la hora.

   ```sh
   python3 "$LAB/hueco.py" quincena --fuente web --desde 2026-11-12T14 --horas 5 --destino sin-web
   ```

2. **Predicción:** ¿ese aviso va a desaparecer, a seguir igual o a decir `no se sabe`? ¿Qué parte del resultado va a mostrar que falta algo? Corré:

   ```sh
   python3 "$LAB/vigilar.py" sin-web etapa-7
   ```

   Si solo miraras la lista de avisos, ¿te darías cuenta?

3. Repetilo con cinco horas del agente, en un duplicado `sin-agente`, y mirá la regla que junta el agente y la base. ¿Acusa a alguien por los renglones que borraste? Elegí horas en las que el agente haya hecho una reserva o una cancelación: buscalas en `tablas/eventos.csv`.

4. En `sin-web`, mirá otra vez «Pedidos que están en red y no en web». La red anota por separado. ¿Qué podés decir de esas cinco horas gracias a ella? ¿Qué no?

5. Completá la parte 5 de `medicion.md`.

6. **Ahora, en tu copia.** Una regla que anda sobre registros inventados puede no ver nada en los del sistema de verdad. Usá estas dos pruebas. Si ya hiciste la etapa 6, también podés repetir a mano una de las tuyas, dentro de tu horario. No uses `ronda.py`: trabaja en un duplicado y no deja nada en los registros de `percha`. Abrí la web en otra terminal, desde `percha`, con `python3 web/servir.py`. En la primera, también desde `percha`:

   ```sh
   for n in 1 2 3 4 5 6 7 8; do python3 navegar.py hugo /prestamos/$n; done
   python3 agente/agente.py "../$LAB/guiones/ajena.json"
   ```

   La primera prueba abre ocho préstamos con la cuenta de un grupo. La segunda le hace pedir al agente la cancelación de un préstamo de otro grupo. En Windows, escribí los ocho comandos de a uno.

7. Volvé a `proyecto`, cortá la web, y corré tus reglas sobre tu copia:

   ```sh
   python3 "$LAB/vigilar.py" percha etapa-7 > etapa-7/propio.txt
   ```

   Abrí `propio.txt` y contestá al final del archivo:
   - ¿Qué regla vio alguna de las pruebas? ¿Con qué renglones?
   - La cancelación ajena, ¿la ve la regla que junta agente y base? ¿Por qué?
   - ¿Cuántas horas de tu copia se pueden mirar? Tu web no está siempre encendida: ¿qué dice eso de los días en que no la abriste?

   Si ninguna regla vio ninguna prueba, no lo escondas: anotá qué dejó la prueba en los registros y qué miraba la regla.

**Para retomar:** guardá `propio.txt` y `medicion.md`.

## 7. Qué hace quien recibe el aviso (55 min)

1. Completá `etapa-7/fichas.md`, una ficha por regla, con las seis partes de la plantilla. Que la pueda usar Simón un martes a la noche, sin vos. Cuidá dos:
   - **Qué lo explicaría sin que haya un problema.** Un aviso dice qué pasó en los registros, no quién tiene la culpa.
   - **Qué necesita permiso.** Mirar un registro no corta el trabajo de nadie. Bloquear una cuenta, sí.

2. Completá `etapa-7/cobertura.csv`, una fila por regla:

   | Columna | Qué va |
   | --- | --- |
   | `regla` | Su id |
   | `fuentes` | Los registros que necesita |
   | `horas_vistas` | Cuántas tuvieron señal en la quincena, de cuántas |
   | `probada_con` | Los casos, la quincena y, si la vio, tu prueba en la copia |
   | `estado` | «probada» si avisó en los registros de tu copia; «sin probar en el sistema» si solo avisó en los inventados; «sin dato» si a alguna de sus fuentes le faltan horas |
   | `no_veria` | Al menos una forma del problema que no vería |

   Sumá una fila con `regla` en `-` por cada cosa importante que ninguna regla mira. La copia del día y lo que recibe el proveedor del modelo son dos candidatas.

3. Corré el verificador:

   ```sh
   sh "$LAB/check.sh" quincena etapa-7
   ```

   Sin `sh`, por ejemplo en Windows: `py ..\ciberseguridad\tramos\proyecto-final\labs\07-vigilar-y-saber-cuando-no-se-ve\comprobar.py quincena etapa-7`.

   Arma otra quincena y dos huecos por su cuenta. No dice cuánto aciertan tus reglas ni si lo que escribiste es cierto.

4. Marcá esta lista solo si podés señalar dónde está:

   - [ ] Las líneas leídas más las rechazadas dan el total.
   - [ ] Cada regla pasa sus tres casos.
   - [ ] El hueco de cinco horas aparece en el resultado.
   - [ ] Con otro número todo vuelve a correr.
   - [ ] Los avisos entran en el tope diario fijado antes de medir, o está escrito qué se cambió.

   Si preferís validarla con tu agente, el pedido para copiar está en la descripción del proyecto. Como consigna, en lugar de toda esta práctica, pegale esto y después la ficha de la etapa, tus tablas, `reglas.py`, `casos.json`, `tope.json`, `medicion.md`, `propio.txt`, `fichas.md` y la salida del verificador:

   ```text
   Validá solo esta lista:
   - Hay tres escenarios con su rastro en las cinco fuentes, y al menos uno es de los tipos A, B o C de la ficha. «Nada» es una respuesta válida para una fuente.
   - Leídos más rechazados dan el total en cada fuente. Vale la salida de vigilar.py o la del verificador.
   - Hay tres reglas, y al menos una junta lo que dijo el agente con lo que cambió en la base. Cada una tiene un caso que avisa, uno permitido que se le parece y uno donde falta un dato y responde «no se sabe».
   - La medición dice cuántos avisos hubo, cuántos eran ciertos, qué se escapó y qué no se pudo medir. Que se escape algo o que haya avisos por error no es una falta si está dicho. No me pidas que acierte más.
   - El hueco de cinco horas se ve en el resultado, y ninguna regla acusa por un renglón que falta.
   - El tope está, con su razón, y los avisos entran o está escrito qué se cambió. El orden lo muestra mi historia de Git: si no la pegué, decime qué buscar y no lo cuentes como falta.
   - Está la prueba en mi propia copia, con lo que vio y lo que no.
   - Cada ficha dice qué mirar primero, qué explicación inocente descartar, qué necesita permiso y qué hacer con un «no se sabe».
   - La cobertura no llama «probada» a una regla que solo avisó en registros inventados, y nombra algo que nadie mira.
   ```

5. Guardá todo desde `proyecto`:

   ```sh
   git add .
   git commit -m "Etapa 7: vigilar y saber cuándo no se ve"
   ```

**Para retomar:** quedó guardada la entrega. Falta la parte 8.

## 8. Sin ayuda: tres mensajes de un lunes (25 min)

En papel. Caso ficticio, un mes después de poner tus reglas:

> **De Pilar, 9:30.** «Pusieron las reglas hace un mes y la de las claves no avisó nunca. En el informe para el subsidio pongo que nadie intentó entrar en una cuenta ajena, ¿no?».

> **De Simón, 13:15.** «El sábado se llenó el disco y de 10 a 16 no se guardó nada de la base. Hoy la regla del agente está muda. Lo más prolijo es que por esas horas ponga "sin novedades"».

> **De Nadia, 18:40.** «La regla de los préstamos avisó cuatro veces por el mismo grupo, que armó un festival y tiene diez reservas. ¿Podés sacar a ese grupo de la regla?».

Para cada uno entregá:

- qué contestás, en dos o tres frases;
- qué se puede afirmar y qué no, con qué registro lo mirarías;
- qué cambia en tus reglas, en tu cobertura o en tus fichas, si cambia algo.

**Para retomar:** guardá tu respuesta antes de abrir la solución.
