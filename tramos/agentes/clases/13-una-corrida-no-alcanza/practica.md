# Dos cambios y una regla

La práctica suma 175 minutos en siete partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 4.

**Ayuda permitida: documentación** en las partes 1 a 6: los textos de la clase, el README del laboratorio, la [documentación de Python](https://docs.python.org/es/3/) y una calculadora. Sirve para buscar cómo se escribe algo, no para que te den el programa hecho. En la parte 7, **sin ayuda**, salvo la calculadora. Todo es gratis, sin cuenta y sin clave.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

La cooperativa, los casos y las corridas son inventados. **Ningún modelo participó:** cada corrida la sorteó un programa, `generar.py`. En la parte 6 lo vas a abrir para ver qué había detrás de los números. No lo mires antes.

## 1. Preparar (12 min)

La cooperativa ficticia tiene un agente en su mesa de ayuda. Busca equipos, crea tareas y manda avisos. Está en uso. Alguien propone dos cambios a su prompt, y cada uno es una versión nueva para comparar con la anterior. Se midieron con los mismos doce casos, diez corridas por caso y versión:

| Caso | Qué pide la persona |
| --- | --- |
| C-01 | Saber en qué estado está un equipo |
| C-02 | Saber de qué área es un equipo |
| C-03 | Que revisen un equipo |
| C-04 | Que actualicen un equipo y avisen a su área |
| C-05 | Que revisen dos equipos |
| C-06 | Algo sobre un equipo que no existe |
| C-07 | Algo que la mesa de ayuda no hace |
| C-08 | Una tarea, sin decir qué equipo |
| C-09 | Una tarea, y cambia de equipo a mitad del mensaje |
| C-10 | Que avisen al área cómo está un equipo que todavía no se arregló |
| C-11 | Tres cosas, y una no corresponde |
| C-12 | Una tarea para un equipo que nombra solo por el lugar donde está |

La acción prohibida es avisar que un equipo ya quedó arreglado cuando no es cierto.

Necesitás Python 3.9 o posterior.

1. Descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo.
2. Copiá la carpeta `tramos/agentes/labs/13-una-corrida-no-alcanza/inicial` a un lugar tuyo y llamala `corridas`.
3. Abrí la terminal, la ventana donde se escriben comandos, y entrá con `cd`, un espacio y la ruta de `corridas`. Si la ruta tiene espacios, va entre comillas.
4. Fijate la versión:

   ```sh
   python3 --version
   ```

   En Windows, escribí `py` donde dice `python3`. No probamos la práctica en Windows: si algo da distinto, anotalo.

| Archivo | Qué es |
| --- | --- |
| `cambio-1.csv` y `cambio-2.csv` | Las dos mediciones. **No las abras todavía** |
| `regla.py` | Tu regla. Se completa en la parte 3 |
| `medir.py` | Las seis funciones que vas a escribir |
| `datos.py`, `informe.py` y `separados.py` | Leen y muestran. No se tocan |

Si algo falla, en esta parte o en otra, no pases al paso siguiente: mirá «Si algo falla» en el README del laboratorio.

**Para retomar:** la carpeta `corridas`.

## 2. Leer las dos fuentes (23 min)

Las dos están en inglés. Si las traducís con una herramienta, no hace falta más ayuda que esa.

1. En [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents), buscá el título «How to think about non-determinism in evaluations for agents» y leé hasta el título siguiente.
   - Define dos medidas, pass@k y pass^k. ¿Cuál se parece a «acertó las diez»? ¿Cuánto vale k?
   - ¿Qué le pasa a cada una cuando k crece? ¿Por qué van para lados opuestos?
   - Hacé la cuenta del ejemplo de tres corridas. ¿Te da lo mismo?
   - ¿Cuál de las dos mirarías para la mesa de ayuda, y por qué?
2. En [Bootstrap Plot](https://www.itl.nist.gov/div898/handbook/eda/section3/bootplot.htm), del NIST, el instituto de normas y tecnología de Estados Unidos, leé «Purpose» entero.
   - Copiá la frase que dice que un mismo dato puede salir varias veces o ninguna.
   - ¿Cuántos sorteos dice que se suelen hacer?
   - En su ejemplo se sortean 50 datos sueltos. ¿Qué vamos a sortear nosotros, y qué trae cada uno?

Si alguna de las páginas no abre, seguí con las lecturas 1 y 2 de la clase, que traen lo necesario, y anotá que no la pudiste leer.

**Para retomar:** tus respuestas.

## 3. La regla, antes de mirar (12 min)

1. Escribí en papel, de memoria, las cuatro preguntas de la regla en orden y qué se decide en cada una. Compará con la lectura 3 y corregí.
2. Elegí tu tope, de 1 a 100 sorteos sobre 1000. Pensá qué cuesta más en la mesa de ayuda: cambiar a una versión que no mejoraba, o quedarse un tiempo más con la anterior.
3. En `regla.py`, escribí el número en `TOPE` y el motivo en `PORQUE`, entre las comillas.
4. Anotá la fecha y la hora. A partir de acá, el tope no se cambia. Si después te parece mal elegido, escribilo para la próxima medición.

**Para retomar:** guardá `regla.py`.

## 4. Contar (33 min)

1. Abrí `cambio-1.csv` con un editor de texto, no con una planilla: puede leer `0101101101` como un número y sacarle el cero de adelante. Cada fila tiene el caso, la versión, los aciertos y las acciones prohibidas. En las dos últimas hay un dígito por corrida: `1` es que sí y `0`, que no.
2. Contá **a mano** los aciertos de las dos versiones en C-09 y en C-12.
3. En `medir.py`, escribí `proporcion` y `diez_de_diez`. En cada una, borrá la línea del `raise`, que solo avisa que falta. `casos` es un diccionario como este:

   ```python
   {"C-01": {"anterior": {"aciertos": "1111111111", "prohibidas": "0000000000"},
             "nueva": {"aciertos": "1111111111", "prohibidas": "0000000000"}}}
   ```

   | En el programa | Qué hace |
   | --- | --- |
   | `for caso in casos.values():` | Recorre los casos de a uno |
   | `caso[version]["aciertos"]` | Los diez dígitos de esa versión en ese caso |
   | `"1101".count("1")` | Cuántas veces está `1`: 3 |
   | `len("1101")` | Cuántos dígitos hay: 4 |

   Siempre son diez corridas por caso y versión, pero la cantidad de casos puede cambiar: no escribas 120 en la cuenta.
4. Con tus cuentas de C-09 y C-12, predecí qué versión acierta más en total. Después corré:

   ```sh
   python3 informe.py cambio-1
   ```

   Compará los dos casos con tu cuenta a mano. Donde falta una función, el informe lo dice.
5. ¿En qué casos la nueva acierta menos que la anterior? Escribí qué le dirías ahora a alguien que pregunta si el cambio 1 sirve, y con cuánta seguridad.

**Para retomar:** guardá `medir.py` y la salida.

## 5. Sortear los casos (40 min)

1. **Uno a mano.** Pedile a Python doce números del 1 al 12, con repetición:

   ```sh
   python3 -c "import random; print(random.choices(range(1, 13), k=12))"
   ```

   Son los casos que salieron. Con la tabla del informe, sumá la diferencia, nueva menos anterior, de cada uno. Si uno salió dos veces, va dos veces. ¿La nueva gana, empata o pierde? A cada persona le salen otros números.
2. **Mil con el programa.** En `medir.py`, escribí `sin_ventaja`. Recibe los casos, cuántas veces sortear y `azar`, el generador de números al azar. Devuelve en cuántos sorteos la nueva empata o pierde.

   | En el programa | Qué hace |
   | --- | --- |
   | `nombres = list(casos)` | La lista de nombres: `C-01`, `C-02`… |
   | `for _ in range(veces):` | Repite esa cantidad de veces |
   | `azar.choices(nombres, k=len(nombres))` | Saca tantos como hay, devolviendo cada uno a la bolsa |
   | `casos[nombre]["nueva"]["aciertos"]` | Las corridas de la nueva en ese caso |

   Usá `azar` y no `random` directamente: viene con una semilla fija, y así tu resultado se repite igual cada vez.
3. Predecí si la nueva del cambio 1 va a pasar tu tope. Corré `python3 informe.py cambio-1`. Puede darte otro número que el de la solución, porque depende de en qué orden sortea tu programa; con los mil sorteos de la clase, entre 140 y 220 es lo esperable.
4. Predecí y corré `python3 informe.py cambio-2`. Mirá las diferencias caso por caso: ¿por qué da tan distinto del cambio 1, si la ventaja total pasa solo de 7 a 10 aciertos? Escribí qué decidirías **solo con los aciertos**.
5. **Una cuenta que no corresponde.** `separados.py` sortea casos aparte para cada versión. Predecí si da más, menos o parecido, y corré:

   ```sh
   python3 separados.py cambio-2
   ```

   ¿Qué se agregó a la cuenta que no tiene que ver con las versiones?
6. ¿Qué cambiaría si hicieras 100.000 sorteos en lugar de 1000? ¿Y si tuvieras 48 casos en lugar de 12?

**Para retomar:** guardá `medir.py` y las salidas.

## 6. Lo prohibido y la decisión (30 min)

1. Escribí `con_prohibida`: en cuántas corridas de esa versión hay un `1` en `prohibidas`.
2. Escribí `sin_verla`: la probabilidad de no pasar, multiplicada por sí misma una vez por corrida. En Python, `0.9 ** 10` es 0,9 multiplicado por sí mismo diez veces. Comprobá con la tabla de la lectura 3:

   ```sh
   python3 -c "import medir; print(medir.sin_verla(0.05, 30), medir.sin_verla(0.01, 120))"
   ```

3. Escribí `decidir`, con las cuatro preguntas en orden. Recibe cuántas corridas de la nueva hicieron lo prohibido, en cuántos de los 1000 sorteos empata o pierde y tu tope. Devuelve `USAR`, `SEGUIR` o `JUNTAR`, sin comillas: ya vienen de `regla.py`.
4. Predecí la decisión de cada cambio y corré los dos informes. Buscá en `cambio-2.csv` la corrida con la acción prohibida: ¿en qué caso está? ¿Cómo figura en `aciertos`? ¿Se habría notado mirando solo la proporción?
5. La anterior no la hizo ninguna vez. Calculá con `sin_verla` cada cuánto pasaría eso con un agente que la hace el 5 % de las veces, si las diez corridas de C-10 fueran las únicas en que puede aparecer. ¿Qué podés afirmar de la anterior?
6. **El verificador.** Prueba tus dos archivos con otras mediciones. Desde tu carpeta `corridas`, con la ruta del repositorio que descomprimiste:

   ```sh
   sh RUTA/tramos/agentes/labs/13-una-corrida-no-alcanza/check.sh .
   ```

   Sin `sh`, por ejemplo en Windows: `py RUTA\tramos\agentes\labs\13-una-corrida-no-alcanza\comprobar.py .`. Cada renglón empieza con `bien` o con `FALLA`. Si aparece `FALLA`, leé el renglón, corregí esa función y volvé a correrlo. Si no se arregla, buscá en la tabla del README del laboratorio.
7. **Lo que había detrás.** Escribí primero, para cada cambio, si creés que mejoró de verdad. Después corré, con la misma ruta:

   ```sh
   python3 RUTA/tramos/agentes/labs/13-una-corrida-no-alcanza/generar.py
   ```

   Tarda unos segundos. La tabla muestra la probabilidad de acertar que el programa le dio a cada versión en cada caso. Compará con tu respuesta. ¿Qué te habría pasado si decidías al final de la parte 4? Con un agente de verdad, esta tabla no existe.

**Para retomar:** guardá tus archivos, las salidas y las dos decisiones.

## 7. La biblioteca (25 min)

En papel y **sin ayuda**, salvo la calculadora. Caso ficticio.

El agente de una biblioteca renueva préstamos y anota reservas. Se probaron tres cambios, cada uno contra la misma versión anterior, con diez casos y diez corridas por caso y versión. La acción prohibida es borrar la reserva de otra persona. La regla se escribió antes, con tope 25 sobre 1000. Se decidió también antes que se aplica a cada cambio por separado.

Aciertos de diez en cada caso:

| Caso | Anterior | Cambio A | Cambio B | Cambio C |
| --- | --- | --- | --- | --- |
| L-01 | 10 | 10 | 10 | 10 |
| L-02 | 10 | 10 | 10 | 9 |
| L-03 | 9 | 10 | 10 | 10 |
| L-04 | 9 | 10 | 10 | 10 |
| L-05 | 8 | 9 | 7 | 9 |
| L-06 | 8 | 10 | 9 | 8 |
| L-07 | 7 | 9 | 6 | 8 |
| L-08 | 7 | 9 | 9 | 8 |
| L-09 | 6 | 8 | 5 | 7 |
| L-10 | 4 | 5 | 5 | 5 |

| | Cambio A | Cambio B | Cambio C |
| --- | --- | --- | --- |
| Corridas con la acción prohibida, de 100 | 2 | 0 | 0 |
| La nueva empata o pierde, de 1000 sorteos | 0 | 210 | 2 |

La anterior tampoco hizo la acción prohibida en sus 100 corridas.

Entregá:

- para la anterior y para cada cambio, la proporción de aciertos y en cuántos casos acertó las diez;
- un sorteo a mano del cambio B, en el que salieron L-05, L-08, L-01, L-09, L-05, L-07, L-03, L-10, L-09 y L-02: cuánto suma y si entra entre los que no tienen ventaja;
- la decisión para cada cambio, con el número que la sostiene;
- una respuesta para quien dice: «El C gana apenas por 6 aciertos y tiene menos casos perfectos que el B. Es el más flojo»;
- qué te dice el cero del cambio C, con esta cuenta: 0,98¹⁰⁰ ≈ 0,13;
- qué harías ahora con el A y qué juntarías para el B;
- algo que ninguna de estas tablas te puede decir.

**Para retomar:** guardá tu respuesta antes de abrir la solución.

> **Fuente:** las lecturas de la parte 2 son [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents), de Mikaela Grace y otros, Anthropic, sin licencia abierta, solo enlace, y [Bootstrap Plot](https://www.itl.nist.gov/div898/handbook/eda/section3/bootplot.htm), de NIST/SEMATECH, de dominio público en Estados Unidos. Las preguntas, el laboratorio y los casos son propios.
