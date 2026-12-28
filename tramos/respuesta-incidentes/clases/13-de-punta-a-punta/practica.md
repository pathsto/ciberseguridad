# Un incidente entero (240 min)

La práctica suma 240 minutos en siete partes. Podés cortar al terminar cualquiera: todo queda en `trabajo/`. **Cortá al terminar la parte 3 y seguí otro día.** Es parte del ejercicio: vas a volver leyendo solo tu bitácora.

**Ayuda permitida: documentación** en las partes 1 a 6: los textos de las clases, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 7, **sin ayuda**. Todo es gratis, sin cuenta y, salvo la parte 1, sin internet.

**Antes de cada paso** escribí en `trabajo/esperaba.txt` qué esperás ver. **Después,** qué salió. Con un renglón alcanza.

Necesitás Python 3.9 o posterior, que ya trae SQLite. **Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README.

## El caso

**Todo es ficticio.** Es el 11 de noviembre de 2027 en la Radio Comunitaria Totoral. Algo pasa con el equipo donde se cargan las cuotas de los socios, y **vos dirigís**. Un programa arma el incidente a partir de un número y te lo da en **cuatro entregas**. Cada una trae mensajes y archivos nuevos.

- **Nadie te va a decir qué paso sigue.** Las entregas dicen qué llegó, no qué hacer con eso.
- **Con la primera ya hay que decidir.** Con las otras se corrige.
- **La respuesta está guardada aparte.** El programa la muestra al final, cuando se lo pidas.
- **Los rastros son textos inofensivos.** No ejecutes nada que salga de la imagen, aunque sepas que no hace nada: en un incidente de verdad no lo vas a saber.

## Lo que tenés a mano

Desde la carpeta del laboratorio. No es un orden: es una caja de herramientas.

| Para… | Comando |
| --- | --- |
| Pedir la entrega siguiente, o releer una | `python3 incidente.py entrega 1` |
| Ver qué le podés pedir a Iván, y pedírselo | `python3 incidente.py actuar` y `python3 incidente.py actuar MEDIDA` |
| Calcular un SHA-256 | `python3 incidente.py hash ARCHIVO` |
| Leer la imagen | `python3 leer.py fls`, `mactime`, `icat`, `buscar` y `libres` |
| Comparar dos carpetas | `LC_ALL=C diff -ruN CARPETA CARPETA` |
| Abrir una copia de la base | `python3 incidente.py ver copia-08` |
| Restaurar en una base nueva | `python3 incidente.py restaurar copia-08` |
| Correr las pruebas que ya se puedan | `python3 revisar.py` |

En `trabajo/` vas a completar estos archivos. El README explica cómo se escribe cada uno.

| Archivo | Qué es |
| --- | --- |
| `bitacora.csv` | Las nueve columnas de la clase 1. Las horas van en UTC |
| `linea.csv` | La línea de tiempo: hora, hecho, fuente, cita, qué se deduce y qué falta |
| `expediente.txt` | Doce campos con lo que afirmás del incidente. «No se sabe, porque…» es una respuesta |
| `esperaba.txt` | Qué esperabas ver y qué salió |

## 1. Releer una tabla (20 min)

1. En la [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf) del NIST, en inglés, leé las secciones **RS** y **RC** de la tabla, de la página 26 a la 35. El número está al pie. Ya leíste partes: esta vez buscá lo que dicen del **orden**.
2. Si querés los resultados en español, están en [el CSF 2.0](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.spa.pdf), en «RESPONDER» y «RECUPERAR», páginas 29 a 31 del PDF. No traen las recomendaciones.
3. Contestá con tus palabras y copiá la frase corta en la que te apoyás:
   - Según RC.RP-01, ¿hay que terminar de responder para empezar a recuperar?
   - Según RS.MA-03, ¿qué dos necesidades hay que equilibrar al elegir una estrategia?
   - Según RS.AN-08, ¿qué puede pasar si la magnitud se estima sin revisar a fondo?
   - ¿Qué pide RC.RP-05 antes de usar en producción algo restaurado?

**Para retomar:** guardá las respuestas.

## 2. Lo que se sabe a las 13:05 (25 min)

1. Conseguí el laboratorio, si no lo tenés: [descargá el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo. Abrí la terminal y entrá en su carpeta:

   ```sh
   cd ciberseguridad-main/tramos/respuesta-incidentes/labs/13-de-punta-a-punta
   python3 incidente.py preparar 13
   python3 incidente.py entrega 1
   ```

   La primera vez usá el 13: la solución publicada es de ese incidente.
2. Leé los cuatro mensajes y los dos textos de `trabajo/entrega-1/`: quién es quién y la tabla de niveles. En la tabla, los datos de los socios cuentan como datos de oyentes.
3. Decidí y actuá. Cada medida que le pidas a Iván lleva cinco minutos de la hora del caso, y algunas cierran la puerta a otras. Antes de pedir cada una, hacele las tres preguntas de la primera lectura.
4. Anotá en `trabajo/bitacora.csv` lo que se sabe, lo que decidiste y lo que se hizo. Cada decisión lleva su motivo.

Pasá a la entrega siguiente cuando no puedas hacer nada más con lo que tenés. **El programa no la da** si tu bitácora no tiene al menos una decisión, o si falta lo que esa entrega necesita.

**Para retomar:** guardá `trabajo/`.

## 3. Lo que muestra el disco (55 min)

1. Pedí la entrega 2.
2. Decidí qué hacés con el archivo que llegó, **antes** de mirar qué tiene adentro. Anotalo.
3. Buscá por dónde entraron, cuándo y qué quedó. Completá `trabajo/linea.csv`: entre ocho y doce renglones, en UTC, de lo más viejo a lo más nuevo. En `fuente` va el camino del archivo en la imagen, `fechas` si sale de las fechas del disco, o el archivo o mensaje de una entrega. En `cita`, un pedazo copiado igual.
4. ¿Algo de esto cambia lo que anotaste a la mañana? Corregilo como se corrige una bitácora.
5. Completá en `expediente.txt` lo que ya puedas sostener. Dejá vacío lo que no.
6. **Predecí** qué te va a marcar, y comprobá:

   ```sh
   python3 revisar.py
   ```

   `FALLA` hay que arreglarlo. `mirá` es una pregunta para vos. El programa mira la forma y las citas: no te dice si acertaste.

**Para retomar:** guardá `trabajo/`, cerrá todo y anotá la hora. **Cortá acá.**

## 4. Volver, y lo que hizo el asistente (50 min)

1. **Otro día.** Abrí solo `trabajo/bitacora.csv`. Sin mirar nada más, escribí en papel las respuestas a las cinco preguntas de la segunda lectura: qué se sabe, qué está frenado, qué archivo se mira y su hash, qué quedó abierto y qué tiene hora límite.
2. ¿Qué tuviste que ir a buscar a otro lado? Agregá esa entrada ahora, al final. En el caso ya es 12 de noviembre: en `hora_anotado` va `2027-11-12T12:00:00Z`, y no la hora de tu reloj. No la metas en el medio.
3. Pedí la entrega 3. Trae el registro y la memoria del asistente, y las credenciales de la radio.
4. Completá tres archivos:
   - `agenda.csv`: los recordatorios como tienen que quedar;
   - `memoria.jsonl`: las notas con las que se puede reanudar. Cada una va entera, en su renglón. El original queda en `entrega-3/agente/`;
   - `plan.txt`: un paso por renglón, en orden. Va `crear`, `entregar`, `anular`, `cambiar` o `cerrar`, y una credencial, por ejemplo `anular ssh-tareas`.
5. Decidí qué hacés con lo que el asistente mandó afuera o borró: eso no se arregla con ninguno de los tres archivos.
6. Seguí con la bitácora y el expediente. **Predecí** y comprobá con `python3 revisar.py`.

**Para retomar:** guardá `trabajo/`.

## 5. Lo que hace falta para abrir (55 min)

1. Pedí la entrega 4. Marta pregunta qué falta para abrir.
2. Ya sabés trabajar con todo lo que trae: dos carpetas para comparar, la lista de trabajos, cuatro copias de la base y el registro de operaciones. Decidí por dónde empezar y anotá por qué.
3. Vas a completar:
   - `reparado/`, la configuración que va al equipo. Se empieza así, y después se cambia con un editor:

     ```sh
     cp -Rp trabajo/entrega-4/referencia trabajo/reparado
     ```

   - `decisiones.csv`, con una decisión por operación: `cargar`, `no-cargar`, `ya-esta` o `dudosa`;
   - `nueva.db`, con `python3 incidente.py restaurar` y el nombre de la copia que elijas.
4. Terminá `expediente.txt`, los doce campos. En `para_abrir`, condiciones que se puedan probar.
5. **Predecí** y comprobá con `python3 revisar.py`. Esta vez corre todas las pruebas: el hash, los accesos, el agente y la base.

**Para retomar:** guardá `trabajo/`.

## 6. Abrir la respuesta (15 min)

1. Releé tu expediente. Es la última oportunidad de cambiarlo: el programa lo cierra antes de mostrar la respuesta.

   ```sh
   python3 incidente.py respuesta
   ```

2. Hacé una hoja con cuatro columnas: **encontrado**, **se me escapó**, **afirmado sin evidencia** y **no se podía saber, y lo dije**. Poné cada campo en una. Si un campo tiene varias afirmaciones, separalas.
3. Fijate en la última parte de la respuesta, lo que hiciste el 11. ¿Qué costó el orden que elegiste?
4. Anotá **un solo paso** que hubiera cambiado el resultado.

**Para retomar:** guardá la hoja.

## 7. Ocho veces, qué va primero (20 min)

En papel y **sin ayuda**. Son ocho casos ficticios. En cada uno, alguien pide algo que parece urgente. Contestá en dos renglones **qué hacés primero** y **por qué lo que piden puede esperar**.

1. **Club de astronomía.** A las 9:00 llegan tres avisos: la cámara del telescopio no responde. Zulma quiere declarar un incidente de nivel alto y llamar a todo el mundo. Nadie miró todavía si está enchufada, y mirarlo lleva un minuto.
2. **Taller de motos.** La computadora del mostrador no imprime, y hay clientes esperando. Wálter la quiere reiniciar ya. Recién vieron que corre un programa que nadie puso, y que su archivo ya fue borrado del disco. El equipo está sin red. Sacar una copia del programa mientras corre lleva dos minutos.
3. **Bodega.** Alguien, desde afuera, borra un pedido por minuto. No hay copia desde ayer. La conexión ya está anotada. Perla quiere revisar primero los registros para saber quién es.
4. **Marroquinería.** Hay un solo disco con lo que pasó. Ezequiel quiere enchufarlo en su computadora y abrir las carpetas para ver qué falta.
5. **Fiambrería.** El registro de la caja dice que se anuló una venta el `7 a las 01:15Z`. El de la puerta dice que Ramona se fue el `6 a las 22:20-03:00`. Quieren llamarla ahora para que explique qué hizo después de irse.
6. **Fábrica de remolques.** Robaron la contraseña de Elba. En su computadora encontraron un programa que copia lo que se escribe, y todavía corre. Elba quiere cambiar la contraseña ya mismo, desde ahí.
7. **Carpintería.** Un agente mandó un pago a un proveedor, y el resultado dice «timeout». El proveedor espera el dinero hoy. Damián quiere que el agente lo mande de nuevo.
8. **Cooperativa de recicladores.** El equipo está reinstalado, la base restaurada y revisada, y hay camiones esperando. Entraron con la clave de una notebook vendida. Esa clave está en la configuración guardada en marzo, que ya copiaron al equipo nuevo.

**Para retomar:** guardá las ocho respuestas antes de abrir la solución.

## Partes optativas (fuera de los 240 minutos)

Cada una usa una clase de profundización. Hacelas si las cursaste. Ninguna hace falta para terminar.

- **Con la clase 9, un archivo borrado (30 min).** Buscá en la imagen, con `python3 leer.py libres`, si quedó algo en los bloques que nadie usa. Escribí en el campo `borrado` del expediente qué es, si está entero y qué no se puede saber de él. Hacelo antes de la parte 6, que cierra el expediente.
- **Con la clase 11, los avisos (30 min).** Escribí dos avisos para los socios: uno con lo que se sabía al terminar la parte 2, y otro con lo que se sabía al terminar la 4. El segundo corrige al primero de frente.
- **Con la clase 12, la revisión (30 min).** Con tu bitácora, calculá las esperas del caso y elegí un cambio, con quién lo hace y cómo se comprueba que funciona.

## Otro día, otro número

Repetila con otro número, del 1 al 999999. Cambian por dónde entraron, qué quedó, qué hizo el asistente y desde cuándo están mal las copias. **A veces no se puede saber por dónde entraron.**

```sh
mv trabajo trabajo-13
python3 incidente.py preparar 27
```

Es un buen ensayo para la evaluación del tramo. Antes de empezar, releé el paso que anotaste en la parte 6.
