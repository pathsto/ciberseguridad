# Una hora, de a diez minutos

La práctica suma 175 minutos en seis partes. Podés cortar al terminar cualquiera. El mejor lugar es después de la 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 6, **sin ayuda**. Todo es gratis, sin cuenta y, salvo la parte 1, sin internet.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia.

Necesitás Python 3.9 o posterior. **Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README.

## El caso

**Todo es ficticio.** En la Radio Comunitaria Totoral, Marta Quiroga dirige, Iván Sosa se ocupa de los sistemas y Lucía Ferreyra atiende al público. `asistente-programacion` es un agente de IA. Vas a resolver cuatro casos de la radio y uno de un centro de salud. Cada uno dura una hora simulada: no se corta ni se apaga nada de verdad.

## 1. Dos textos en inglés (20 min)

1. En la [SP 800-86](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf) del NIST, leé el §3.1.3, en la página 3-5. Es el número impreso al pie.
2. En la [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf), buscá en la tabla los renglones RS.MI y RS.MI-01, en las páginas 32 y 33. No confundas RS.MI-01 con RS.MI-02, que habla de sacar lo que quedó.
3. Contestá con tus palabras y copiá la frase corta en la que te apoyás:
   - Según el §3.1.3, ¿en qué dos cosas se basa la decisión de contener?
   - ¿Qué pide pensar **antes** sobre el trabajo de la organización?
   - Según RS.MI, ¿qué hace más fácil y más rápido elegir una medida?
   - ¿RS.MI-01 dice que todos los incidentes necesitan contención?

Si una página no abre, seguí con la otra y anotá cuál faltó.

**Para retomar:** guardá las respuestas.

## 2. Tu tabla de seis medidas (30 min)

1. Conseguí el laboratorio, si no lo tenés: [descargá el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo. Abrí la terminal y entrá en su carpeta:

   ```sh
   cd ciberseguridad-main/tramos/respuesta-incidentes/labs/03-contener
   python3 simular.py preparar
   ```

   `preparar` crea `trabajo/`, con tres archivos para completar. En Windows, el comando puede ser `py` en lugar de `python3`; no lo probamos ahí.
2. Abrí `trabajo/tabla.csv` con un editor de texto. Tiene un renglón por medida y las seis preguntas de la primera lectura. Pensá en un equipo de la radio: tiene programas corriendo, `/tmp` en memoria y el registro en el disco; Lucía lo usa por la red de la radio, y el equipo publica cosas en internet. Si un texto lleva una coma, va entre comillas dobles.
3. En `que_se_pierde` usá estos nombres, separados por espacios, o escribí `nada`:

   | Nombre | Qué es |
   | --- | --- |
   | `conexiones` | Las que el equipo tenía abiertas hacia afuera |
   | `sesiones` | Quién estaba adentro con una cuenta, y desde qué dirección |
   | `procesos` | Los programas que corrían y lo que tenían en la memoria, también el agente |
   | `tmp` | Los archivos de `/tmp` |
   | `registro` | Los últimos minutos del registro del sistema |

4. Comprobá que esté completa. No te dice si acertaste:

   ```sh
   python3 revisar.py tabla
   ```

Cuando veas el primer caso se guarda una copia. Lo que cuenta como **previsto** es lo que pusiste ahora.

**Para retomar:** guardá `trabajo/`.

## 3. Dos casos (45 min)

Hacé el caso 1 entero, y después el 2.

1. Mostrá el caso y leelo dos veces:

   ```sh
   python3 simular.py caso 1
   ```

2. Contestá en papel las dos preguntas de la segunda lectura, y por qué camino pasa el daño.
3. En `trabajo/planes.txt`, debajo de `[caso 1]`:
   - completá `espero:` en un solo renglón: qué va a frenar, qué se va a perder y quién va a quedar parado;
   - agregá abajo **un renglón por turno de diez minutos**, seis como máximo. En cada turno se hace una sola cosa. Los turnos que no escribas son de espera.

   | Se escribe | Qué hace |
   | --- | --- |
   | `pausar al agente`, `suspender la cuenta`, `cortar la salida`, `aislar el equipo`, `apagar en orden`, `quitar la corriente` | Toma esa medida, al empezar el turno |
   | `juntar procesos`, o cualquiera de los otros cuatro nombres | Lo guarda fuera del equipo. Lleva todo el turno |
   | `volver cortar la salida` | Deshace una medida |
   | `esperar` | Deja pasar el turno |

4. Corré la hora:

   ```sh
   python3 simular.py correr 1
   ```

   Compará con lo que esperabas. Cada turno tiene un código, como `c1-t1`: caso 1, turno 1. Cada corrida se guarda también en `trabajo/corridas.txt`.

   En el simulador, una conexión cortada desaparece de la lista en el momento. Fuera de él no siempre es así: en Linux puede seguir unos minutos. Mirala apenas cortes, sin contar con que esté.
5. Si querés cambiar el plan, cambialo y corré de nuevo. Anotá qué decidiste distinto y qué salida te convenció. No borres la primera corrida.
6. En `trabajo/bitacora.csv`, anotá las decisiones del plan que quedó. Son las nueve columnas de la tercera lectura:
   - **una entrada `decision` por cada medida**, con quién la autoriza en `quien`, el motivo, el turno en `evidencia` (`c1-t1`) y, en `que`, la hora de revisión: `Revisar a las 14:00`;
   - si no tomás ninguna medida, una entrada `decision` que lo diga, con lo mismo;
   - si se perdió algo que tu tabla no preveía, una entrada de tipo `hecho` que nombre ese rastro y su motivo, y que lleve en `evidencia` el turno en que se perdió (`c1-t1`).

   Usá las horas del simulador, que ya están en UTC.
7. **Predecí** qué va a decir el verificador, y comprobá:

   ```sh
   python3 revisar.py caso 1
   ```

   `FALLA` hay que arreglarlo. `mirá` es una pregunta para vos: contestala por escrito. Hay más de un plan que pasa.

**Para retomar:** guardá `trabajo/`. **Podés cortar acá.**

## 4. Tres casos más (45 min)

Repetí los siete pasos con los casos 3, 4 y 5, de a uno. Antes de escribir cada plan, contestá en una frase qué cambia respecto del anterior.

En el 4, si tu plan deja a recepción sin los turnos, escribí en `motivo` por qué hacía falta y cómo atienden mientras tanto.

Al terminar, volvé a tu tabla de seis medidas. Corregí en `tabla.csv` lo que el simulador contradijo, y anotá qué dato te hizo cambiarlo.

**Para retomar:** guardá `trabajo/`.

## 5. El orden invertido (15 min)

1. Elegí un caso en el que hayas tomado una medida **y** juntado algo. En `[invertido]`, poné su número en `caso:` y copiá los mismos pasos con el orden invertido: si primero frenaste, ahora primero juntás, y al revés.
2. Completá `espero:` y corrélo:

   ```sh
   python3 simular.py correr invertido
   ```

3. En `diferencia:`, en un solo renglón, explicá qué cambió y por qué. ¿El orden invertido te dejó contestar alguna pregunta más? ¿Qué costó?
4. Comprobá esto, y después todo junto:

   ```sh
   python3 revisar.py invertido
   python3 revisar.py
   ```

**Para retomar:** guardá `trabajo/`.

## 6. El archivo de fotos (20 min)

En papel y **sin ayuda**. Caso ficticio.

Un museo de barrio guarda sus fotos en la computadora `fotos`. A las 15:40 UTC, Renata ve que van desapareciendo. A las 15:45, Ramiro desconecta el cable de red, que es la única conexión de ese equipo, y escribe: «Listo, contenido. Ahora juntemos todo con calma».

Renata fue contando las fotos de la carpeta:

| Hora | Fotos |
| --- | --- |
| 15:40 | 2.600 |
| 15:45 | 2.540 |
| 15:50 | 2.480 |
| 15:55 | 2.420 |

Lo que se sabe del equipo:

- La última copia es de hace diez días. Desde entonces se agregaron 400 fotos. Las que faltan son viejas y nuevas, mezcladas.
- Corre un programa que nadie reconoce. Su archivo está en el disco, sin borrar.
- `/tmp` vive en memoria, y ahí hay una lista que creó ese programa. El registro se guarda en el disco.
- Apagar en orden tarda unos cuatro minutos. Al practicarlo vieron que los programas pueden seguir trabajando hasta el final.
- Nadie más usa `fotos`. La directora dejó escrito que Renata o Ramiro pueden apagarla sin preguntar.

Son las 15:56.

1. ¿Está contenido? Decí qué dato lo muestra y por qué camino pasa el daño.
2. ¿Qué hacés ahora, y quién lo autoriza? Compará al menos dos medidas de las seis.
3. Escribí dos cosas que ya no se van a poder saber, y una que sí.
4. Escribí la entrada `decision` de la bitácora, con sus nueve columnas.
5. Ramiro propone encenderla mañana, para ver si sigue borrando. ¿Qué le contestás?

**Para retomar:** guardá las cinco respuestas antes de abrir la solución.
