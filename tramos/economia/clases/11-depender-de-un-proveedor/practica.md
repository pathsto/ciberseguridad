**Ayuda permitida:** en las partes 1 y 5, **documentación**: un traductor para la página en inglés, y el README del laboratorio. En el resto, **sin ayuda**: papel, calculadora u hoja de cálculo, y las lecturas de esta clase. Escribí cada predicción antes de comprobarla.

# Ocho servicios y una salida (154 min)

**Caso ficticio.** Una escuela de música usa ocho servicios. El que lleva las inscripciones avisó que va a subir el precio. Antes de decidir, querés saber de quién depende la escuela y si de verdad podría irse.

La práctica tiene dos mitades. Podés cortar al final de la parte 4 y seguir otro día: guardá el mapa y la cuenta.

## 1. Lo que dice la guía (18 min)

Abrí [Managing technical lock-in in the cloud](https://www.gov.uk/guidance/managing-technical-lock-in-in-the-cloud), en GOV.UK. Está en inglés. Leé dos partes: «The different types of lock-in» y «Balancing risk and opportunity in the cloud».

1. Copiá con tus palabras las tres causas de la dependencia técnica que nombra la guía.
2. ¿Qué ejemplo da de algo difícil de mover que puede valer la pena, y por qué? ¿Y de algo que conviene evitar?
3. ¿Qué hacen algunas organizaciones, cada tanto, para saber si pueden cambiar de proveedor?
4. ¿Qué dos cosas dice que hay que estimar sobre la salida?

**Si la página no abre,** anotalo y usá este resumen. Las causas: que otros proveedores no ofrezcan algo equivalente, que lo armado dependa de hacer las cosas de cierta manera y que falte gente que sepa hacerlo de otra. Vale la pena mirar la tecnología *serverless*, en la que el proveedor se ocupa de los servidores: se mueve con dificultad, pero se ocupa sola de tareas como instalar correcciones. También un modelo de aprendizaje automático ya entrenado: no hay que armarlo y entrenarlo. Se evita un depósito de archivos poco conocido, elegido por una función cómoda, si no usa estándares comunes. Algunas organizaciones vuelven a estimar cada tanto el costo de cambiar, y para eso rearman o prueban partes importantes en otro proveedor. Se estiman el costo de salir y el tiempo.

## 2. El mapa (26 min)

Esto es **todo** lo que se sabe. Los proveedores tienen una letra.

1. **Dominio.** Es el nombre de la escuela en internet: con él la encuentran el correo y la página web. Lo da P. Para llevárselo, P entrega un código de traslado, y el trámite tarda hasta 10 días.
2. **Correo.** Lo da Q. Los mensajes se bajan en MBOX, un formato que abren varios programas. Hay que avisar 30 días antes. Los mensajes llegan a direcciones con el dominio de la escuela.
3. **Cuenta única.** Con un solo usuario se entra a varios programas. También la da Q. Entrega la lista de usuarios en CSV, sin las contraseñas, con 30 días de aviso. Cada vez que alguien entra, le manda un código al correo de la escuela.
4. **Archivos.** Partituras y grabaciones, en T. Se bajan tal como se subieron, con 30 días de aviso. Se entra con un usuario propio de T.
5. **Página web.** La da S. Al irse entrega solo un PDF de cada página, en el día. La gente llega por el dominio. En su página de estado, S cuenta que sus servidores son de T.
6. **Inscripciones.** Quién estudia qué y cuánto paga. Lo da R, que entrega los datos en JSON con 60 días de aviso. Se entra con la cuenta única. El contrato dice que todo corre en servidores de T.
7. **Cobros.** Los hace U, que entrega los pagos en CSV con 90 días de aviso. Cada mañana toma de Inscripciones la lista de quién paga y cuánto. Sin esa lista, no cobra.
8. **Copias de seguridad de los archivos.** Las hace V, con 30 días de aviso. Las entrega en un formato que solo abre el programa de V. Según su ayuda, las guarda en servidores de T.

Armá una tabla con un renglón por servicio y estas columnas: **servicio, proveedor, para qué se usa, formato, plazo para irse, se apoya en**. En la última, anotá solo lo que necesita **directamente** para funcionar: un servicio de la lista o un proveedor. Si no necesita nada, escribí «nadie más».

Después dibujá las flechas en papel: de cada servicio a lo que necesita.

**Comprobá:** hay 8 renglones y 7 proveedores, porque Q da dos servicios. Sin contar la de cada servicio a su propio proveedor, las flechas son 8, o 9 si las copias apuntan a Archivos y también a T. Si te da otro número, releé las notas buscando «con él», «se entra con», «servidores de» y «toma de».

## 3. Tachar uno por vez (16 min)

Imaginá que un proveedor deja de funcionar una semana entera. Durante esa semana nadie tiene una sesión abierta: todos tienen que entrar de nuevo. Lo que se apoya en algo cortado también se corta.

**Antes de seguir las flechas,** escribí qué proveedor creés que corta más servicios.

1. Tachá los siete proveedores, uno por vez, borrando la marca anterior. Anotá qué servicios se cortan y cuántos son, contando los propios.
2. ¿Cuál corta más? Compará con tu predicción.
3. ¿Qué servicios se cortan si falla P aunque su nota no nombre el dominio?
4. Supongamos que T pierde para siempre lo que tenía guardado. ¿Dónde está la copia de las partituras?
5. V dice la verdad: hace una copia todos los días. ¿Qué frase sobre esa copia sería falsa?

Elegí tres dependencias del mapa, con al menos una que aceptarías y una que cambiarías. Completá:

| Dependencia | Qué me da | Qué pasa si falla una semana | Qué tan difícil es irse, y por qué | Decisión | Qué me haría revisarla |
| --- | --- | --- | --- | --- | --- |

## 4. El aumento (22 min)

R cobra hoy 500 por mes. Desde el mes 1 va a cobrar **700**. W, otro proveedor, hace lo mismo por **550** por mes. Pasarse a W cuesta **3600**, una sola vez, antes del mes 1:

- 2500 en horas para pasar los datos y comprobarlos;
- 550 en horas para aprender a usarlo;
- 550 de un mes de W en paralelo, para probar. Ese mes a R se le paga igual, se vaya o no la escuela: por eso no está en la cuenta.

Los dos precios quedan fijos por tres años y no hay otros costos.

**Predecí** desde qué mes conviene irse. Después armá la tabla en una hoja de cálculo o en papel, con los meses 1, 12, 23, 24, 25 y 36. Si el mes está en la celda A2, las fórmulas son:

```text
Quedarse:   =700*A2
Irse:       =3600+550*A2
```

1. ¿En qué mes empatan y desde cuál conviene irse? Llegá también con una división, y compará.
2. Alguien dice: «Hoy pagamos 500 y W cobra 550. Encima hay que poner 3600. No se recupera nunca». Contestale.
3. Hace dos años, la escuela pagó 1200 para que R adaptara el programa. ¿Cambia tu cuenta?
4. ¿Qué conviene si la escuela va a usar el servicio 12 meses? ¿Y 36? ¿Por cuánto?
5. La escuela piensa seguir 36 meses y le pide a R un precio mejor. ¿Desde qué precio mensual le daría lo mismo quedarse?
6. El plazo es de 36 meses y pasar los datos termina costando el doble: 5000 en lugar de 2500. ¿Qué conviene?

Escribí la decisión en una frase: «Conviene… si…». Al lado, qué número de la cuenta es el que menos conocés.

**Para retomar:** guardá el mapa, la tabla de tachados, la cuenta y tu frase. En la segunda mitad vas a ensayar la salida de R.

## 5. Ensayar la salida (24 min)

R entregó una exportación con las 200 inscripciones, en **JSON**: un texto donde cada dato va con su nombre al lado. La vas a pasar a **CSV**: un renglón por registro y los datos separados por comas, que abre cualquier hoja de cálculo.

**Qué necesitás.** Linux o macOS, con Bash y Python 3.9 o posterior. No se instala nada más, y después de bajar el laboratorio nada usa la red. En Windows sirve WSL, el Linux que se instala dentro de Windows. **Si no podés correr Python,** leé los programas, hacé las predicciones y usá las salidas de la solución. Anotá «leído», no «ejecutado».

Abrí una terminal. `git clone` baja una copia del camino, `cd` entra en una carpeta y `preparar.sh` copia los archivos a `trabajo/`, donde vas a trabajar:

```sh
git clone --depth 1 https://github.com/pathsto/ciberseguridad
cd ciberseguridad/tramos/economia/labs/11-ensayar-una-salida
bash preparar.sh
cd trabajo
```

Si no tenés `git`, entrá a esa dirección con el navegador, tocá **Code** y **Download ZIP**, y descomprimilo. La primera carpeta se va a llamar `ciberseguridad-main`. Si otra cosa falla, no sigas: mirá «Si algo falla» en el README del laboratorio.

1. `head -n 5` muestra los primeros cinco renglones de un archivo. Mirá la exportación y anotá los nombres de los siete datos de cada inscripción:

   ```sh
   head -n 5 exportacion.json
   ```

2. Leé el programa que la convierte, `pasar.py`:

   ```python
   import csv
   import json

   with open("exportacion.json", encoding="utf-8") as archivo:
       inscripciones = json.load(archivo)["inscripciones"]

   columnas = list(inscripciones[0])

   with open("salida.csv", "w", encoding="utf-8", newline="") as archivo:
       escritor = csv.DictWriter(archivo, fieldnames=columnas)
       escritor.writeheader()
       escritor.writerows(inscripciones)

   print("Listo: salida.csv")
   ```

   Lee la lista de inscripciones, toma los nombres de los datos de la primera, los escribe como encabezado y después escribe un renglón por inscripción.

3. **Predecí:** ¿cuántos renglones va a tener `salida.csv`? Corré el programa. `wc -l` cuenta renglones:

   ```sh
   python3 pasar.py
   wc -l salida.csv
   head -n 4 salida.csv
   ```

4. Buscá la primera inscripción de canto con `grep -m 1 Canto salida.csv`. ¿Qué tiene de distinto el taller, y qué pasaría sin eso?

5. `volver.py` lee otra vez los dos archivos. De cada uno cuenta los registros y suma las cuotas. Predecí qué va a decir y correlo:

   ```sh
   python3 volver.py
   ```

   **Comprobá** los dos números contra el segundo renglón de `pantalla.txt`, que copia lo que muestra R: `head -n 2 pantalla.txt`.

No abras `salida.csv` con una hoja de cálculo para guardarlo: puede cambiar los números que empiezan con cero, como `0001`. Excel [los quita solo](https://support.microsoft.com/es-es/office/mantener-ceros-a-la-izquierda-y-n%C3%BAmeros-grandes-1bf7b935-36e1-4985-842f-5dfa51f85fe7).

## 6. Qué ve cada control (16 min)

Hay un control más estricto: `check.sh` compara el CSV con la exportación, registro por registro y dato por dato.

```sh
bash ../check.sh
```

Ahora vas a romper copias a propósito. `cp salida.csv prueba.csv` crea la copia. Abrila con un editor de texto: `nano prueba.csv`, por ejemplo. En `nano`, Ctrl+O y Enter guardan, y Ctrl+X sale.

- **Copia 1:** eliminá el renglón de la inscripción `0001`.
- **Copia 2:** volvé a copiar `salida.csv` y cambiá entre sí las cuotas de `0001` y `0002`: `0001` queda con 130 y `0002`, con 110.

**Antes de correr nada,** completá las dos primeras columnas con «lo ve» o «no lo ve»:

| | Predicción: `volver.py` | Predicción: `check.sh` | Resultado: `volver.py` | Resultado: `check.sh` |
| --- | --- | --- | --- | --- |
| Falta un registro | | | | |
| Dos cuotas cambiadas entre sí | | | | |

Con cada copia corré los dos:

```sh
python3 volver.py prueba.csv
bash ../check.sh prueba.csv
```

1. Explicá con una cuenta por qué `volver.py` no ve uno de los dos errores.
2. ¿Qué error no podría ver ninguno de los dos, aunque los programas estén bien hechos?

## 7. Lo que no vino (14 min)

Esto muestra R en la pantalla para una de las inscripciones:

```text
ESCUELA DE MÚSICA · Inscripciones                         30/11/2026
200 inscripciones · cuotas por 19945 · 17 con aviso

Inscripción 0041
  Persona ............ P-306
  Taller ............. Canto, nivel inicial
  Empezó ............. 24 de noviembre de 2023
  Cuota por mes ...... 90
  Cuota trimestral ... 270
  Contacto ........... p306@example.org
  Situación .......... pausada
  Aviso .............. No escribirle: lo pidió el 12 de mayo
```

La cuota trimestral es siempre tres veces la mensual. `cat pantalla.txt` muestra dos inscripciones más. Y esta es la misma inscripción en la exportación:

```sh
grep 0041 exportacion.json
```

1. Hacé una lista con los nueve datos de la pantalla, contando el número. Al lado de cada uno anotá: con qué nombre está en la exportación, si no está pero se puede calcular, o si no está y no hay cómo recuperarlo.
2. ¿Cuál es el dato importante que no vino? Decí qué le pasaría a alguien si la escuela se va sin él.
3. ¿Cuántas inscripciones lo tienen, y de dónde sale ese número?
4. Escribí qué harías antes de irte para no perderlo y cómo comprobarías que lo tenés completo.
5. Copiar cada aviso a mano lleva 3 minutos, y la hora vale 25. Sumalo al costo de irse. ¿Cambia el mes de la parte 4?

**Comprobá tu lista:** los siete datos de la exportación tienen que aparecer una vez cada uno. Los que sobran en la pantalla son los que no vinieron.

## 8. El cineclub, sin guía (18 min)

**Caso ficticio.** Un cineclub usa un programa para vender entradas. Hoy paga 200 por mes, sin contrato. El proveedor le ofrece pagar **150 por mes si firma por 36 meses**. Si se va antes, paga igual los meses que falten.

La sala donde funciona es prestada por 18 meses. En el mes 18, los dueños deciden si la prestan 18 más. Si no la prestan, el cineclub cierra y no necesita el programa. Nadie sabe hoy qué van a decidir. Los precios no van a cambiar.

El cineclub ya ensayó la salida: bajó todos los datos en CSV, los abrió en otro programa y no faltaba nada.

Alguien escribió:

> «Firmemos. Son 50 menos por mes, y los datos los sacamos cuando queremos: lo probamos. Nada nos ata».

Decidí y contestale. Tu respuesta tiene que incluir cuánto se paga en cada caso, desde cuántos meses de uso conviene el contrato, qué parte de la frase es cierta y una condición que le pedirías al proveedor antes de firmar.

Antes de abrir la solución, anotá qué dato te haría cambiar de decisión.
