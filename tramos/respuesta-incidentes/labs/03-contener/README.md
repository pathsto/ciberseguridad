# Una hora de incidente, de a diez minutos

Cinco casos inventados. En cada uno elegís qué frenar, qué juntar y en qué orden, y un simulador muestra qué siguió pasando, quién quedó sin trabajar y qué preguntas ya no se pueden contestar. Todo son textos: no se corta ninguna red ni se apaga nada, y el programa no mira tu computadora.

Necesitás Python 3.9 o posterior. No se instala nada ni hacen falta internet, cuentas o permisos especiales. Las pruebas automáticas del repositorio corren en Ubuntu 24.04. No se probó en Windows ni en macOS.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `simular.py` | Prepara la práctica, muestra los casos y corre tus planes. |
| `revisar.py` | Revisa lo que escribiste. |
| `comun.py` | Cómo se lee cada archivo. |
| `casos.py` | Los cinco casos y lo que el simulador supone de cada uno. Tiene las respuestas: abrilo después de terminar. |
| `solucion/` | La tabla, los planes y la bitácora de la solución. Para después. |

`preparar` crea `trabajo/`, con `tabla.csv`, `planes.txt` y `bitacora.csv` para completar. `python3 simular.py preparar en` los prepara en inglés. `probar.sh` y `probar.py` son para quien mantiene la clase.

## Usarlo

Desde esta carpeta:

```sh
python3 simular.py preparar
python3 revisar.py tabla
python3 simular.py caso 1
python3 simular.py correr 1
python3 revisar.py caso 1
python3 simular.py correr invertido
python3 revisar.py invertido
python3 revisar.py
```

Los casos van del 1 al 5. El último comando revisa todo. Con Bash también sirven `bash preparar.sh` y `bash check.sh`. Para empezar de nuevo, cambiale el nombre a `trabajo/`.

## Las reglas del simulador

- Una hora son seis turnos de diez minutos, y en cada turno se hace **una sola cosa**. Los que no escribas son de espera.
- Una medida hace efecto al empezar su turno. Juntar algo lleva el turno entero, y mientras tanto el daño sigue si nadie lo frenó.
- Lo que ya juntaste no se pierde. Lo que se perdió no vuelve, aunque deshagas la medida.
- Con el equipo aislado o sin salida se puede seguir juntando: hay alguien al lado del teclado. Con el equipo apagado, no.
- Cada caso nombra solo los rastros que importan en él.

**Es una versión simple de la realidad.** De verdad, anotar las conexiones lleva segundos y no diez minutos. En Linux, una conexión cortada puede seguir unos minutos en la lista, hasta que el sistema deja de reintentar; acá desaparece en el momento. En la radio, pausar al agente conserva lo que tenía en la memoria y suspender una cuenta también cierra sus sesiones. En otros sistemas puede no ser así: hay que comprobarlo antes.

## Cómo se escribe cada cosa

- **`tabla.csv`:** un renglón por medida. En `que_se_pierde` van los nombres `conexiones`, `sesiones`, `procesos`, `tmp` y `registro`, separados por espacios, o `nada`. Lo demás es texto tuyo.
- **`planes.txt`:** un renglón por turno. `cortar la salida`, `juntar procesos`, `volver cortar la salida` (para deshacerla) o `esperar`.
- **`bitacora.csv`:** las nueve columnas de la bitácora, que explica la tercera lectura. En `tipo` va `hecho`, `decision`, `accion` o `pregunta`. En `evidencia` va el turno del simulador, como `c1-t1`: caso 1, turno 1.

## Qué revisa `revisar.py`

- **El daño:** que esté frenado al terminar la hora. Si no se puede reparar, que no hayas pasado turnos sin intentar frenarlo.
- **Lo que se perdió:** que estuviera en tu tabla de antes de ver los casos, o que una entrada de la bitácora lo nombre con su motivo y cite un turno de ese caso.
- **Cada medida:** una entrada `decision` que cite su turno, con quién la autoriza, motivo y una hora de revisión posterior. Si no tomaste ninguna, una entrada que lo diga, con lo mismo.
- **El invertido:** los mismos pasos en otro orden, y tu explicación.

`FALLA` hay que arreglarlo. `mirá` es una pregunta y no impide terminar. Hay más de un plan que pasa. El programa busca palabras, nombres y horas: no lee si tus motivos son buenos. Eso lo comparás con la solución.

## Si algo falla

- **«can't open file»** o **«No such file or directory»**: no estás en la carpeta del laboratorio. `pwd` muestra en cuál estás.
- **«Ya existe trabajo/»**: `preparar` no pisa lo que hiciste. Cambiale el nombre a la carpeta.
- **«Primero completá tu tabla»**: los casos se muestran cuando la tabla tiene todos sus datos.
- **«tiene N columnas»**: falta o sobra una coma, o un texto con comas no está entre comillas dobles.
- **«en que_se_pierde van solo estos nombres»**: sacá el resto del texto. Con un «no» o un «menos» el programa no sabe qué quisiste decir.
- **Cambiaste de idea sobre la tabla:** podés corregir `tabla.csv`, pero lo que cuenta como previsto es la copia de antes, `tabla-antes-de-los-casos.csv`. Lo que no previste se explica en la bitácora.
- **«falta la hora de revisión»**: tiene que decir que se revisa y a qué hora, en UTC. Por ejemplo: `Revisar a las 14:00`.
- **Una planilla cambió las horas:** abrí los `.csv` con un editor de texto, o elegí que todas las columnas sean texto. Se acepta coma o punto y coma.

## Mantenimiento

`bash probar.sh` hace la práctica de punta a punta en una carpeta temporal, en menos de un minuto. Usa la solución publicada en los dos idiomas, prueba otras entregas válidas y rechaza las que tienen los errores previsibles. Compara también las salidas que publica la clase. No toca `trabajo/`.
