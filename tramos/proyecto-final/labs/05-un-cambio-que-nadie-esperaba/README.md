# Un cambio que nadie esperaba: La Percha Andariega

El laboratorio de la etapa 5 del Proyecto final integrador. Trabaja sobre la carpeta `proyecto` que armaste en las etapas 1 a 4. Necesitás Python 3.10 o posterior y nada más: ni `sudo`, ni conexión, ni un modelo. Git hace falta para guardar el estado de antes; la práctica dice qué hacer sin él. La web se abre solo en `127.0.0.1`.

**No abras la carpeta `noticias` antes de tiempo:** `noticia.py` elige una al azar y te la muestra.

Todos los programas se corren desde `proyecto`:

1. `python3 todo.py percha` corre todo lo que tu proyecto sabe probar: el uso normal, tus pruebas de la etapa 3, los guiones de la etapa 4 y las pruebas de esta. Termina con un resumen. También sirve con otra copia, como `ensayo`.
2. `python3 noticia.py etapa-5` abre la noticia. Antes pide un commit y `antes.txt`. Deja en `etapa-5` la hoja y `antes/`, un duplicado de tu copia. Con `--menos modelo` no sortea esa, y con `--cual copias` la elegís vos.
3. `sh check.sh percha etapa-5` revisa la entrega. Sin `sh`, por ejemplo en Windows: `py comprobar.py percha etapa-5`. Tarda menos de un minuto.

`modelo_nuevo.py` acompaña a una de las noticias: su hoja explica cómo se usa. `medidas.csv` repite las horas de las cuatro hojas. `plantillas/es` tiene los archivos de la entrega.

El verificador trabaja sobre duplicados: tu copia no cambia. Comprueba:

- que haya supuestos de las cuatro etapas, al menos uno caído, y que exista el archivo donde estaba cada uno;
- que las horas no pasen de 8, que coincidan con la hoja y que incluyan la revisión;
- que `decision.md` tenga sus cinco partes;
- que todo siga andando en tu copia, salvo las pruebas que anotaste como `dejada`;
- que, si cambiaste el programa, alguna prueba nueva falle en `antes/` y pase ahora;
- que el inventario, las flechas, los escenarios y las decisiones sigan encajando;
- que en `vuelta.txt` pase lo mismo que antes de la noticia.

Un `mirá` no frena. No sabe si encontraste el supuesto que más importa ni si tu decisión es buena: eso se valida con la lista de la práctica.

Mantenimiento: `sh probar.sh` arma un proyecto con las soluciones publicadas de las etapas 1 a 4, le aplica las cuatro soluciones de esta, compara sus salidas y comprueba que `check.sh` acepte otras entregas correctas y rechace las que no cumplen. `armar.py` y `probar.py` tienen respuestas: no los uses como referencia.
