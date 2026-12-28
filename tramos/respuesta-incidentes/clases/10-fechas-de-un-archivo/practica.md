# Seis archivos y varias historias (165 min)

La práctica suma 165 minutos en siete partes. Podés cortar al terminar cualquiera: todo queda en `trabajo/`. **El mejor lugar es después de la 4.**

**Ayuda permitida: documentación** en las partes 1 a 6: los textos de la clase, el README del laboratorio, los manuales y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 7, **sin ayuda**. Todo es gratis y sin cuenta, y no hace falta ser root.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia.

Hacen falta Linux y Python 3.9 o posterior. En macOS se puede hacer, con otros resultados en la fecha de nacimiento: el README dice cuáles. **Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README.

## 1. Dos textos (20 min)

1. En [inode(7)](https://manpages.debian.org/trixie/manpages/inode.7.en.html), en inglés, leé las cuatro fechas: «Last access timestamp», «File creation (birth) timestamp», «Last modification timestamp» y «Last status change timestamp».
2. En la [SP 800-86](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf) del NIST, en inglés, leé el §4.2.3, en la página 4-9. El número está al pie de cada página. Es una guía de 2006.
3. Contestá con tus palabras y copiá la frase corta en la que te apoyás:
   - Según inode(7), ¿qué cambios **no** mueven la fecha de contenido?
   - ¿Qué dice de la fecha de nacimiento después de crear el archivo?
   - Según el NIST, ¿qué pasa con la fecha de creación y con la de modificación cuando se copia un archivo? Guardá esta respuesta: la vas a poner a prueba.
   - ¿Qué tres razones da para que una fecha no sea exacta?

Si una página no abre, seguí con la otra y anotá cuál faltó.

## 2. Predecir (15 min)

1. Conseguí el laboratorio, si no lo tenés: [descargá el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo. Abrí la terminal y entrá en su carpeta:

   ```sh
   cd ciberseguridad-main/tramos/respuesta-incidentes/labs/10-fechas-de-un-archivo
   python3 fechas.py preparar
   ```

   Crea `trabajo/`, con los archivos para completar.
2. Completá `trabajo/prediccion.csv` con un editor de texto. Hay un renglón por prueba: las ocho operaciones, una segunda lectura y `touch`.

   | Prueba | Qué se hace | Qué archivo se mira |
   | --- | --- | --- |
   | `crear` | Escribir un archivo que no existía | Ese |
   | `agregar` | Agregarle una línea | El mismo |
   | `leer` | Leerlo con `cat` | El mismo |
   | `leer-otra-vez` | Leerlo de nuevo, unos segundos después | El mismo |
   | `permisos` | Cambiarle los permisos con `chmod` | El mismo |
   | `renombrar` | Cambiarle el nombre con `mv`, en la misma carpeta | El mismo |
   | `cp` | Copiarlo con `cp`, sin opciones | La copia |
   | `cp-p` | Copiarlo con `cp -p` | La copia |
   | `tar` | Guardarlo en un `.tar` y sacarlo en otra carpeta | El que se sacó |
   | `touch` | Pedirle a `touch` una fecha de 2019 | El mismo |

   En cada fecha va una palabra:
   - `ahora`: tiene la hora de esa prueba;
   - `igual`: el mismo archivo conserva la que tenía;
   - `original`: el archivo es nuevo, y tiene la del original;
   - `pedida`: la que se le pidió a `touch`;
   - `otra`, si no es ninguna de esas, y `-` si no se ve.

   Predecí todo, aunque no estés seguro. No se corrige.
3. Comprobá que esté completa:

   ```sh
   python3 revisar.py prediccion
   ```

## 3. Ocho operaciones, de a una (40 min)

1. Entrá en la carpeta para las pruebas. `LC_ALL=C` hace que `stat` escriba en inglés, con los nombres de la lectura:

   ```sh
   cd trabajo/carpeta
   export LC_ALL=C
   ```

2. Creá el archivo y miralo. `date` muestra la hora de la prueba, para comparar:

   ```sh
   date; echo "Lunes 9:00 Noticias" > grilla.txt; stat grilla.txt
   ```

   `stat` muestra dos renglones que empiezan con `Access:`. El primero tiene los permisos. El segundo es la fecha de acceso. Las otras son `Modify`, contenido; `Change`, metadatos, y `Birth`, nacimiento. Si preferís las cuatro con su nombre en español y en UTC, usá `python3 ../../fechas.py mirar grilla.txt` en lugar de `stat`.

   Completá el renglón `crear` de `trabajo/observado.csv`, con las mismas palabras de la parte 2. Dejá `nota` vacía.
3. Seguí con las que tocan el mismo archivo. **De a una**, con unos segundos entre una y otra, y completá su renglón antes de pasar a la siguiente. Compará con la salida anterior:

   ```sh
   date; echo "Lunes 10:00 Folclore" >> grilla.txt; stat grilla.txt
   ```

   ```sh
   date; cat grilla.txt; stat grilla.txt
   ```

   ```sh
   date; cat grilla.txt; stat grilla.txt
   ```

   ```sh
   date; chmod 600 grilla.txt; stat grilla.txt
   ```

   ```sh
   date; mv grilla.txt grilla-lunes.txt; stat grilla-lunes.txt
   ```

4. Ahora las que dejan un archivo nuevo. Antes de cada una se mira el original, porque sus fechas son la referencia:

   ```sh
   stat grilla-lunes.txt; sleep 2
   date; cp grilla-lunes.txt copia.txt; stat copia.txt
   ```

   ```sh
   stat grilla-lunes.txt; sleep 2
   date; cp -p grilla-lunes.txt conservada.txt; stat conservada.txt
   ```

   ```sh
   mkdir sacado; tar -cf grilla.tar grilla-lunes.txt
   stat grilla-lunes.txt; sleep 2
   date; tar -xf grilla.tar -C sacado; stat sacado/grilla-lunes.txt
   ```

   Compará hasta los segundos: al pasar por un `.tar` se pueden perder los decimales. Y fijate en la fecha de acceso del original antes de `cp` y antes de `cp -p`: ¿por qué no es la misma?

## 4. Atrasar una fecha y repetir todo (20 min)

1. Pedile a `touch` una fecha de 2019. **Predecí** cuál de las cuatro la va a delatar:

   ```sh
   date; touch -d "2019-04-02T15:20:10Z" grilla-lunes.txt; stat grilla-lunes.txt
   ```

   `stat` puede mostrar otra hora, porque usa el huso de tu computadora: lo dice al final del renglón. Completá el renglón `touch`.
2. Volvé a la carpeta del laboratorio y repetí las diez con el programa. Tarda unos 20 segundos:

   ```sh
   cd ../..
   python3 fechas.py repetir
   ```

   Arriba dice tu sistema de archivos. Anotalo.
3. Compará tu tabla con esa:

   ```sh
   python3 revisar.py observado
   ```

   `FALLA` es una diferencia sin explicar: hacé esa prueba otra vez. **Si te vuelve a dar lo mismo, vale lo que viste.** Contalo en `nota`, con tu sistema de archivos. `mirá` es una pregunta para vos.
4. Contestá en papel:
   - ¿La frase del NIST sobre copiar se cumple con `cp`? ¿Y con `cp -p`? ¿Cómo la escribirías para que valga siempre?
   - ¿Qué mostró la segunda lectura? ¿Qué no se puede decir mirando la fecha de acceso?
   - Después de `touch`, ¿qué quedó sin atrasar?
   - ¿Qué predicción fallaste, y qué regla te faltaba?

**Para retomar:** guardá `trabajo/`. **Podés cortar acá.**

## 5. Seis fichas (40 min)

**Caso ficticio.** En la Radio Comunitaria Totoral, `guiones` es la computadora donde se escriben los programas. Iván Sosa, que se ocupa de los sistemas, encontró seis archivos que nadie recuerda haber puesto ahí. El 6 de octubre de 2027 anotó sus fechas. No se sabe si es un incidente: hace falta saber qué pudo pasar.

1. Abrí `trabajo/fichas.txt`. Leé primero los supuestos: las seis se resuelven con ellos.
2. Para cada ficha, aplicale las reglas a cada una de las cuatro historias, en papel. **Hay al menos dos posibles en cada una.** No busques la más probable: buscá las que no se pueden descartar.
3. Completá `trabajo/fichas.csv`:

   | Columna | Qué va | Ejemplo |
   | --- | --- | --- |
   | `posibles` | Los números de las historias posibles | `1 y 4` |
   | `descartadas` | El número de cada una de las otras y **una** fecha que no cierra: contenido, metadatos, acceso o nacimiento | `2 acceso; 3 contenido` |
   | `otro_dato` | Qué mirarías, fuera de estas cuatro fechas, que dé distinto según cuál de las posibles pasó | |

   El ejemplo muestra la forma, y no es la respuesta de ninguna. Si dos fechas no cierran, alcanza con una. Un texto con comas va entre comillas dobles.
4. **Predecí** en cuál te va a marcar algo, y comprobá:

   ```sh
   python3 revisar.py fichas
   ```

   No dice si tu `otro_dato` es bueno. Para probarlo, contestá: si pasó una historia, ¿qué veo? Si pasó la otra, ¿qué veo? Si las dos respuestas son iguales, no separa.

## 6. ¿Y si el reloj estaba mal? (15 min)

Hasta acá supusiste que el reloj de `guiones` andaba bien. Nadie lo comprobó.

Iván encuentra un renglón en el registro de `archivo`, otro equipo de la radio. A ese reloj sí lo comparan todos los días con uno confiable:

```text
2027-10-05T15:50:40Z recibido contactos.csv desde guiones
```

1. Mirá la ficha 4. ¿Qué tiene de raro ese renglón? Escribí **dos** explicaciones distintas, y qué mirarías para separarlas.
2. Iván ya había empezado la bitácora. Abrí `trabajo/bitacora.csv`. Tiene una entrada, y dice más de lo que se sabe. **No la borres ni la cambies.** Agregá, abajo:
   - una entrada `hecho` que la corrija, con un `1` en `corrige`, y que diga solo lo que muestra el disco;
   - una entrada `pregunta`, con lo que falta averiguar.

   Las columnas son las de siempre en este tramo:

   | Columna | Qué va |
   | --- | --- |
   | `numero` | 1, 2, 3… |
   | `hora_hecho` | Cuándo pasó, en UTC. En la corrección, cuándo se miraron las fechas |
   | `hora_anotado` | Cuándo lo anotaste, en UTC. Es la misma o posterior |
   | `quien` | Quién lo hizo, lo vio o lo preguntó. Podés usar `ivan` |
   | `tipo` | `hecho`, `decision`, `accion` o `pregunta` |
   | `que` | Una sola cosa, en una frase |
   | `motivo` | Por qué, si hace falta |
   | `evidencia` | De dónde sale |
   | `corrige` | El número de la entrada que corrige, o nada |

   En el caso, las fechas se miraron el 6 de octubre a las 12:00:00Z y vos anotás después de las 12:20:00Z.
3. Comprobá, y después revisá todo junto:

   ```sh
   python3 revisar.py bitacora
   python3 revisar.py
   ```

## 7. El criadero (15 min)

En papel y **sin ayuda**. Caso ficticio.

En un criadero de truchas, dos archivos de la computadora `galpon` preocupan a Noemí, que lo dirige. Se miraron el 20 de noviembre de 2027 a las 15:00:00Z. El disco es ext4, con `relatime`. Hoy el reloj está bien; de los días anteriores no se sabe.

```text
raciones.csv
contenido    2027-11-12T08:00:00Z
metadatos    2027-11-19T23:40:10Z
acceso       2027-11-12T08:30:00Z
nacimiento   2027-11-12T08:00:00Z

pedidos.csv
contenido    2027-11-19T23:41:55Z
metadatos    2027-11-19T23:41:55Z
acceso       2027-11-19T23:41:55Z
nacimiento   2027-11-19T23:41:55Z
```

Noemí tiene además un correo del 10 de noviembre, con `pedidos.csv` adjunto. Pregunta dos cosas: «¿alguien cambió las raciones el 19 a la noche?» y «¿los pedidos se escribieron ese día?».

Para cada archivo, escribí dos historias posibles, una que descartás y con qué fecha, y otro dato que separe las posibles. Después, qué le contestás a Noemí, en tres o cuatro oraciones.

Guardá tu respuesta antes de abrir la solución.
