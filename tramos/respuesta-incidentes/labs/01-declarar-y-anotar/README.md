# Cuatro casos y treinta mensajes

Caso ficticio. En la Radio Comunitaria Totoral trabajan tres personas y un agente de IA. Se practica a declarar un incidente y a llevar su bitácora. Todo lee archivos locales: no se usa la red ni se mira tu computadora.

Necesitás Python 3.9 o posterior. No se instala nada ni hacen falta cuentas o permisos especiales. Las pruebas automáticas del repositorio corren en Ubuntu 24.04. No se probó en Windows ni en macOS.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `radio.py` | Prepara la práctica y muestra los textos cuando toca. |
| `revisar.py` | Revisa lo que escribiste. Tiene las respuestas: abrilo después de terminar. |
| `comun.py` | Lo que usan los dos: cómo se lee cada archivo. |
| `textos/` | La tabla de la radio, los cuatro casos, el chat y las preguntas. Si los abrís antes de tiempo, perdés la práctica. |
| `solucion/` | Las declaraciones, la bitácora y las respuestas de la solución. Para después. |

`preparar` crea `trabajo/`, con cuatro archivos para completar: `tabla.txt`, `declaraciones.txt`, `bitacora.csv` y `respuestas.txt`. Los textos `.en.txt` son los mismos en inglés: `python3 radio.py preparar en` prepara la práctica en ese idioma.

`probar.sh` y `probar.py` son para quien mantiene la clase: no los abras antes de terminar.

## Usarlo

Desde esta carpeta:

```sh
python3 radio.py preparar
python3 revisar.py tabla
python3 radio.py tabla
python3 radio.py momento 1
python3 revisar.py declaraciones
python3 revisar.py filas
python3 radio.py chat 1
python3 revisar.py bitacora
python3 radio.py cerrar
python3 revisar.py respuestas
```

`momento` y `chat` van con 1, 2 o 3. Con Bash también sirven `bash preparar.sh` y `bash check.sh`, que sin nada más revisa las cuatro cosas. Para empezar de nuevo, cambiale el nombre a `trabajo/`.

## Qué revisa `revisar.py`

- **`tabla`:** que cada nivel tenga una fila, a quién se suma, quién autoriza un corte y cada cuánto se revisa. No opina sobre tus filas.
- **`declaraciones`:** que cada nivel cite una fila de tu tabla, que dirija una sola persona y no sobre su propia cuenta, y que el control entre en los minutos de tu tabla.
- **`filas`:** junta los momentos que citan la misma fila, para que los compares vos.
- **`bitacora`:** las horas, los mensajes citados, las correcciones, quién dirige en cada momento y las cuatro trampas.
- **`respuestas`:** que cada una coincida con el chat **y** salga de las entradas que citás.

`FALLA` hay que arreglarlo. `mirá` es una pregunta y no impide terminar. El programa busca palabras, números y horas: no lee si tus frases son ciertas. Eso lo comparás con la solución.

## Si algo falla

- **«can't open file»** o **«No such file or directory»**: no estás en la carpeta del laboratorio. `pwd` muestra en cuál estás.
- **«No encuentro trabajo/…»**: falta correr `preparar`, o cambiaste el nombre de un archivo.
- **«Ya existe trabajo/»**: `preparar` no pisa lo que hiciste. Cambiale el nombre a la carpeta.
- **«Primero completá tu tabla»**: la tabla de la radio y los casos se muestran cuando la tuya tiene todos sus datos.
- **«Antes declará el momento…»**: el siguiente se muestra cuando el anterior tiene `se sabe` y `estado` en los cuatro casos.
- **«tiene N columnas y tienen que ser 9»**: falta o sobra una coma, o un texto con comas no está entre comillas dobles. Un renglón sin corrección termina en coma.
- **«¿Pasaste la hora a UTC?»**: sumale tres horas a la del chat.
- **Una planilla cambió las horas:** al abrir `bitacora.csv` con una planilla de cálculo, elegí que todas las columnas sean texto. Un editor de texto no tiene ese problema. Se acepta coma o punto y coma.
- **«no encuentro quién dirige…»**: la palabra y el nombre van seguidos, en una `decision`: `Dirige marta`.
- **«es correcta, pero no sale de las entradas que citás»**: revisá los números en `entradas`. Si la entrada no lo dice, faltaba: agregá otra al final.

## Mantenimiento

`bash probar.sh` hace la práctica de punta a punta en una carpeta temporal, en menos de un minuto. Usa la solución publicada en los dos idiomas, prueba otras entregas válidas y rechaza las que tienen los errores previsibles. No toca `trabajo/`.
