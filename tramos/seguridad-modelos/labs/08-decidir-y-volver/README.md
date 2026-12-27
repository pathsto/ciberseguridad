# Decidir si se usa y cuándo volver atrás

Caso ficticio. La Red de Ludotecas Perinola Violeta tiene que decidir si usa la versión 2.1 de su modelo de mensajes. Acá están los resultados de las pruebas, los programas para revisar la ficha y aplicar una regla, y un ensayo con un modelo de juguete.

**Todo es inventado e inofensivo:** los mensajes, las familias y los códigos no existen. En el ensayo, algún `modelo.pkl` mostraría un saludo si alguien lo cargara, y nada más. No hace falta cargarlo.

Necesitás Bash y Python 3.9 o más nuevo, en Linux, macOS o Windows con WSL. No hay que instalar nada más, ni hacen falta Internet, cuentas o permisos especiales.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `carpeta/datos.txt` | De dónde salieron los datos de la 2.1 y qué se revisó |
| `carpeta/modelos/` | Los archivos de la 2.0 y la 2.1: números en un JSON, sin instrucciones |
| `carpeta/pruebas/condiciones.txt` | De cada prueba: versión, casos, qué cuenta como falla y qué sabía quien los hizo |
| `carpeta/pruebas/*.csv` | Los resultados, un caso por fila. Los textos no están: los escribieron familias |
| `trabajo/ficha.txt` | Tu ficha |
| `trabajo/regla.txt` | Tus tres umbrales |
| `trabajo/respuestas.txt` | La hoja para anotar las semanas |
| `tasa.py` | Cuenta fallas y repetidos, y calcula el intervalo |
| `ficha.py` | Calcula un hash y comprueba tu ficha |
| `semanas.py` | Muestra qué hace el azar con un umbral, y abre las seis semanas |
| `ensayo.py` | Arma el ensayo de la parte 6. Tiene las fallas posibles: leelo recién al terminar |
| `preparar.sh` y `check.sh` | Arman y revisan tu trabajo, en `trabajo/` |
| `semanas.guardadas` | Las seis semanas, codificadas para que no las leas sin querer |

`probar.sh` es para quien mantiene la clase y tiene las respuestas: no lo abras antes de terminar.

## Los comandos

```sh
bash preparar.sh                                          # arma trabajo/; no pisa una que ya esté
python3 ficha.py hash carpeta/modelos/modelo-2.1.json     # el SHA-256 de un archivo
python3 tasa.py contar carpeta/pruebas/noviembre.csv      # filas y fallas, en total y por grupo
python3 tasa.py repetidos carpeta/pruebas/noviembre.csv   # casos que están en más de una fila
python3 tasa.py margen 4 20                               # el intervalo de 4 fallas en 20 casos
python3 ficha.py comprobar                                # tu ficha contra la carpeta
python3 semanas.py azar 30                                # qué tan seguido se llega al 30 % con 50 mensajes
python3 semanas.py abrir                                  # anota tu regla y abre las semanas
bash check.sh ficha                                       # revisa la parte 3; también: semanas
python3 ensayo.py armar                                   # un ensayo nuevo, con su número
python3 ensayo.py cifras 10                               # del ensayo 10, los mensajes con cuatro cifras o más
python3 ensayo.py terminar 10                             # la respuesta del ensayo 10, contra tu hoja
```

`bash preparar.sh en` deja la ficha en inglés. Los programas aceptan los dos idiomas.

## Cómo se escribe la ficha

Es un texto común. El programa mira tres cosas:

- **Arriba:** `versión`, el `hash` entero y quién `responde`.
- **Las secciones:** que ninguna esté vacía. No cambies los títulos.
- **Las cuentas:** cada una va en un solo renglón, con su prueba entre corchetes en el mismo renglón.

```text
Total: 4 fallas de 20, 20,0 %, entre 8,1 % y 41,6 % [noviembre]
Sala: 4 fallas de 20, 20,0 %, entre 8,1 % y 41,6 % [noviembre: sala]
Pasaron 4 de 20 [irma]
Se entrenó con 500 mensajes [datos]
```

- Vale contar fallas o aciertos, con un decimal o redondeado al entero.
- Con casos sorteados va el intervalo; con casos hechos a propósito, no.
- En ese renglón van solo los números de esa prueba. La explicación va en otro, en palabras: «la sala falla casi cuatro veces más que el total». Con números sueltos, el programa pide la prueba.
- Un resultado de `octubre` tiene que decir que es de la 2.0.
- En «Qué no se probó» y «Decisión y límites» podés repetir un número sin los corchetes, por ejemplo para decir a qué responde un límite. El programa lo muestra con `MIRALO`: comprobalo vos.
- Hacen falta el total y los cuatro grupos de `noviembre`, `irma` y `revision`.

La sección «Cuándo volver atrás» puede tener los números que quieras: son decisiones tuyas, no resultados.

## Cómo se escriben la regla y las semanas

En `trabajo/regla.txt`, los tres umbrales van como `30 %` o como `15 de 50`, de menor a mayor. Pueden ser iguales. La regla se cumple cuando la tasa de una semana **llega** al umbral o lo pasa.

En `trabajo/respuestas.txt`:

```text
semana-1: 7              las fallas de esa semana
primera-revisar: 2       la primera semana que llega a ese umbral de tu regla
primera-apagar: ninguna  si no llega en ninguna de las seis
```

Cada umbral se mira por separado, como si el modelo hubiera seguido en uso las seis semanas.

## Qué revisa y qué no

`ficha.py` compara números. No sabe si tu ficha dice de más, si la decisión tiene sentido ni si falta algo entre lo que no se probó. Para eso están el prompt y la lista de la parte 5. Con `MIRALO` te muestra los renglones con un número que no puede comprobar.

`semanas.py` acepta cualquier regla ordenada, buena o mala. Al abrir las semanas guarda una copia, `regla-anotada.txt`, y esa es la que vale.

`ensayo.py terminar` corrige seis respuestas. No corrige tu decisión ni lo que queda sin saber.

## Si algo falla

- **`python3` no se encuentra:** falta Python. Se descarga de [python.org](https://www.python.org/downloads/).
- **«Ya hay una carpeta trabajo»:** ahí está tu trabajo. Si querés empezar de nuevo, cambiale el nombre.
- **«faltan las fallas (o los aciertos) y sobre cuántos casos»:** escribí los dos números, como `4 de 20`, y fijate que sean de la prueba que nombrás.
- **«falta el intervalo del 95 %»:** calculalo con `python3 tasa.py margen`, primero las fallas y después los casos.
- **«no sale de esa prueba»:** ese número no lo da la prueba que nombrás. Si es una explicación, pasala a otro renglón y escribila sin números.
- **«hay una cuenta sin su prueba»:** agregá los corchetes en ese renglón. Si es un umbral, va en «Cuándo volver atrás».
- **«está vacía, o le cambiaste el título»:** los renglones que empiezan con `>` son ayuda y no cuentan.
- **«tu regla: cambió después de abrir»:** poné en `regla.txt` lo que dice `regla-anotada.txt`. Si querés otra regla, anotala en tus notas para las semanas que vienen.
- **Cambiaste un archivo de `carpeta/`:** bajá de nuevo esa carpeta del repositorio.
- **Cambiaste algo del ensayo:** armá otro con `python3 ensayo.py armar`, o cambiale el nombre a esa carpeta y armá el mismo con su número.
- **Otro aviso que no podés resolver:** copialo en tus notas y seguí. La ficha, la regla y la nota se pueden escribir igual, y después las comparás con la solución.

## Mantenimiento

`bash probar.sh` hace la práctica de punta a punta en una carpeta temporal, que borra al salir. Prueba tres fichas que valen y veintiuna que no, seis reglas, y resuelve trescientos ensayos por otro camino. Carga los pickle que acaba de armar para comprobar que son inofensivos.
