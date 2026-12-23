# Seis casos y una nota

Caso ficticio. La Biblioteca Rodante Amancay tiene tres personas, un servicio de copias y un agente de IA. Se practica a decidir cuándo un caso necesita a alguien más y a escribir una nota con la que otra persona pueda seguirlo. Todo lee archivos locales: no se usa la red ni se miran registros de tu computadora.

Necesitás Python 3.9 o posterior, que ya trae SQLite, en Linux, macOS o Windows. No se instala nada ni hacen falta cuentas o permisos especiales.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `traspaso.py` | Prepara la práctica, muestra los textos, consulta los registros y cierra la nota. |
| `registros/` | El miércoles 10 de marzo de 2027, de 9 a 21 UTC: `permisos.log`, `agente.log`, `lecturas.log` y `flujos.log`. `bitacora.txt` son tus apuntes del caso E. |
| `textos/` | Los criterios de la biblioteca, los seis casos y las ocho preguntas. El programa los muestra cuando toca: si los abrís antes, perdés la práctica. |
| `revisar.py` | Revisa lo que escribiste. Tiene las respuestas: abrilo después de terminar. |

`preparar` crea `trabajo/`, con cuatro archivos para completar: `criterios.txt`, `casos.csv`, `nota.txt` y `respuestas.txt`. Los textos `.en.txt` son los mismos en inglés: `python3 traspaso.py preparar en` prepara la práctica en ese idioma.

`probar.sh` y `probar.py` son para quien mantiene la clase: no los abras antes de terminar.

## Usarlo

Desde esta carpeta:

```sh
python3 traspaso.py preparar
python3 revisar.py criterios
python3 traspaso.py criterios
python3 traspaso.py casos
python3 revisar.py casos
python3 traspaso.py pausar 14:33
python3 traspaso.py bitacora
python3 traspaso.py consulta "SELECT id, hora, actor, accion FROM eventos WHERE fuente = 'permisos'"
python3 revisar.py nota
python3 traspaso.py cerrar
python3 revisar.py respuestas
```

En Windows el comando puede ser `py` en lugar de `python3`. Con Bash también sirven `bash preparar.sh` y `bash check.sh`, que sin nada más revisa las cuatro cosas. Para empezar de nuevo, cambiale el nombre a `trabajo/`.

## La tabla `eventos`

La arma `consulta` cada vez, con una fila por línea de los cuatro registros. Tiene las columnas de todo el tramo:

| Columna | Qué guarda |
| --- | --- |
| `id` | El archivo y el número de línea: `agente.log:12`. Es lo que se cita |
| `hora`, `hora_llegada` | Cuándo pasó y cuándo se guardó, en UTC. Un solo reloj le pone la hora a todo |
| `fuente`, `equipo` | De qué registro es y qué equipo lo mandó |
| `actor`, `en_nombre_de` | La cuenta que actuó y el número de permiso, si la línea lo dice |
| `accion`, `objeto`, `resultado` | Qué hizo, sobre qué y cómo salió. La señal de cada hora es una fila más, con `accion` «señal» |
| `origen` | La dirección desde la que se actuó, si la línea la dice |
| `original` | La línea como estaba |
| `repite` | Si es igual a una línea anterior de la misma fuente, sin contar la hora de llegada, el `id` de la primera |

Lo que la línea no dice queda en `NULL`. `flujos` no trae cuenta: anota qué dirección se conectó con cuál.

## Qué revisa `revisar.py`

- **`criterios`:** que haya uno por tema, con su flecha y una persona. No opina sobre tus ideas.
- **`casos`:** la decisión, el criterio que se cumple, a quién se llama y qué se pausa.
- **`nota`:** que estén las siete partes, que las líneas citadas existan, que haya responsable y que la revisión llegue a tiempo.
- **`respuestas`:** que cada una coincida con los registros **y** que se pueda sacar de la nota y sus líneas.

Busca palabras y números. No lee el resto del texto: eso lo comparás con la solución.

## Si algo falla

- **«can't open file»** o **«No such file or directory»**: no estás en la carpeta del laboratorio. `pwd` muestra en cuál estás.
- **«No encuentro trabajo/»**: falta correr `preparar`.
- **«Ya existe trabajo/»**: `preparar` no pisa lo que hiciste. Cambiale el nombre a la carpeta.
- **«Primero escribí tus criterios…»**: los casos se muestran después de correr `python3 traspaso.py criterios` con los tuyos completos.
- **«dos criterios van separados por un espacio»**: en `casos.csv`, la coma separa columnas. Va `1 4` y no `1,4`.
- **«SQLite no pudo con la consulta»**: el final del mensaje dice cerca de qué palabra. Los textos van entre comillas simples, `'agente'`, y la consulta entera, entre comillas dobles.
- **«La nota tiene un título que no conozco»**: los siete títulos van entre corchetes, como en la plantilla.
- **«falta la línea que lo muestra»**: ese renglón de «se sabe» no cita ninguna. Se escribe como `lecturas.log:25`.
- **«Si la pusiste de memoria, faltaba»**: la respuesta es correcta y no está en la nota, o está en otra parte. Lo que no se sabe va en «no se sabe»; lo que no hay que hacer, y a qué hora pasaría solo, en «no tocar»; la acción, quién la hace y la hora, en «próximo paso». Corregila, corré `cerrar` y volvé a comprobar.
- **«no coincide con los registros»** y creés que está bien: escribí la respuesta con las palabras de la pregunta, los números en cifras y las horas así: `14:21`.

## Mantenimiento

`bash probar.sh` hace la práctica de punta a punta en una carpeta temporal, en menos de un minuto. Usa la nota y la tabla de casos publicadas en la solución, prueba otras válidas y rechaza las que tienen los errores previsibles. También comprueba que las salidas publicadas en la clase, en los dos idiomas, sean las que salen. No toca `trabajo/`.
