# Nueve avisos y uno para reparar

Caso ficticio. En la Radio Comunitaria Totoral hay un incidente y vos escribís los avisos, con la bitácora cortada en tres momentos. **No se le manda nada a nadie:** los programas leen y escriben archivos de texto en esta carpeta. No usan la red ni miran tu computadora.

Necesitás Python 3.9 o posterior. No se instala nada ni hacen falta cuentas o permisos especiales. Las pruebas automáticas del repositorio corren en Ubuntu 24.04. No se probó en Windows.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `radio.py` | Muestra la bitácora hasta cada momento, y tus frases al lado de lo que citan. |
| `revisar.py` | Revisa tus avisos. Tiene parte de las respuestas: abrilo después de terminar. |
| `comun.py` | Lo que usan los dos: cómo se lee cada archivo. |
| `textos/` | Las bitácoras enteras, los canales y el aviso para reparar. Si los abrís antes de tiempo, perdés la práctica. |
| `solucion/` | Los avisos de la solución. Para después. |

`python3 radio.py preparar en` prepara la práctica en inglés. `probar.sh` y `probar.py` son para quien mantiene la clase: no los abras antes de terminar.

## Usarlo

Desde esta carpeta:

```sh
python3 radio.py preparar
python3 radio.py momento 1
python3 revisar.py 1
python3 radio.py frases 1
python3 radio.py pista
python3 revisar.py reparado
```

`momento`, `frases` y `revisar.py` van con 1, 2 o 3. `frases` también va con `reparado`. Con Bash sirven `bash preparar.sh` y `bash check.sh`, que sin nada más revisa todo lo que ya empezaste. Para empezar de nuevo, cambiale el nombre a `trabajo/`.

## Cómo se escribe un aviso

```text
[usuarios]
canal: pagina, aire
pasa: Una frase con su cita [4]. Otra con dos [5 7].
no sabemos: Todavía no sabemos quién fue.
```

- **Un renglón por dato,** con su nombre, dos puntos y el texto. Si lo cortás en dos renglones, cuentan como uno. Entran 40 palabras.
- **Una frase termina** en un punto, un signo de pregunta o uno de exclamación. La cita va antes o justo después.
- **Para decir que algo no se sabe** valen «todavía no sabemos», «no se sabe», «falta saber», «nadie sabe», «no está claro» y «no está confirmado». En `no sabemos` también vale citar una pregunta de la bitácora.
- **`canal`** lleva solo nombres de `trabajo/canales.txt`.
- **Las horas** van en la hora de la radio, UTC−3. En `proximo` también vale la de la bitácora si escribís `UTC`.

## Qué revisa `revisar.py`

- que no falte ningún renglón y ninguno pase de 40 palabras;
- que cada frase cite una entrada o diga que no se sabe;
- que la entrada exista, estuviera anotada a esa hora y no tenga ya una corrección;
- que una afirmación no se apoye solo en una pregunta;
- la hora del próximo aviso, los canales y, en el momento 2, la corrección;
- que el aviso público no nombre lo que alguien podría probar.

`FALLA` hay que arreglarlo. `mirá` es una pregunta y no impide terminar. **El programa no sabe si tu frase dice lo mismo que la entrada:** para eso está `frases`, y lo decidís vos.

## Si algo falla

- **«can't open file»** o **«No such file or directory»**: no estás en la carpeta del laboratorio. `pwd` muestra en cuál estás.
- **«No encuentro trabajo/…»**: falta correr `preparar`, `momento` o `pista`, o cambiaste el nombre de un archivo.
- **«Antes terminá los avisos del momento…»**: el siguiente se muestra cuando el anterior no tiene ninguna `FALLA`. Si no encontrás cómo arreglar una, compará ese renglón con el de `solucion/avisos-1.txt`.
- **«no cita ninguna entrada…»** y la cita está: fijate si quedó en la frase anterior. Dos frases necesitan dos citas.
- **«cambió después de salir»**: copiá de nuevo el archivo desde `trabajo/enviados/`.
- **«No conozco el título…»**: los títulos son `[equipo]`, `[direccion]` y `[usuarios]`, solos en su renglón.
- **«no está guardado en UTF-8»**: volvé a guardar el archivo con esa opción del editor.

## Mantenimiento

`bash probar.sh` hace la práctica de punta a punta en una carpeta temporal, en menos de un minuto. Usa la solución publicada en los dos idiomas, prueba otras dos entregas válidas y rechaza las que tienen los errores previsibles. No toca `trabajo/`.
