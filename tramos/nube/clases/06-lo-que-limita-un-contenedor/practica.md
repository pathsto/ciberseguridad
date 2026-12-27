# Ocho configuraciones, un sitio y un agente

La práctica suma 185 minutos en ocho partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos días, el mejor corte es al final de la parte 4.

**Ayuda permitida: documentación** en las partes 1 a 6: los textos de la clase, el README del laboratorio y las páginas enlazadas. En las partes 7 y 8, **sin ayuda**: solo tus notas. Es gratis, y no hace falta Docker ni una cuenta de nube. Internet se usa para descargar el laboratorio y para la parte 2.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia.

**Todas las organizaciones son ficticias.** Las configuraciones se leen y se corrigen. Ninguna se lanza.

## 1. Mirar lo que hay (15 min)

Necesitás Python 3.9 o posterior.

1. Descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo.
2. Copiá la carpeta `tramos/nube/labs/06-lo-que-limita-un-contenedor/inicial` a un lugar tuyo y llamala `contenedores`.
3. Abrí la terminal, la ventana donde se escriben comandos, y entrá con `cd`, un espacio y la ruta de `contenedores`. Si la ruta tiene espacios, va entre comillas.
4. Fijate la versión:

   ```sh
   python3 --version
   ```

   En Windows, escribí `py` donde dice `python3`. No probamos la práctica en Windows: si algo da distinto, anotalo.

| Archivo | Qué es |
| --- | --- |
| `ocho/` | Ocho configuraciones para revisar |
| `aparte/` | Otras dos, para la parte 4 |
| `revisar.py` | La comprobación, a medio hacer. Es el único programa que se cambia. `revisar.en.py` es igual, con los comentarios en inglés |
| `mirar.py` y `leer.py` | Los programas que la corren. No se tocan |
| `catalogo-anterior.json` y `catalogo.json` | El sitio de las bibliotecas, para la parte 6 |
| `salidas-docker.txt` | Salidas de comandos de Docker corridos de verdad. **No lo abras** hasta la parte 5 |

Las configuraciones usan los nombres de campo de `docker inspect`, con un recorte: once campos y el nombre. Si un campo no está, vale lo que Docker hace cuando nadie elige.

5. Corré la comprobación como viene, que ya mira dos cosas:

   ```sh
   python3 mirar.py ocho
   ```

   Cada renglón tiene el nombre de una configuración y lo que se encontró.
6. Dice «sin hallazgos» en varias. ¿Eso quiere decir que están bien? Escribí tu respuesta en un renglón.

**Para retomar:** la carpeta `contenedores` y tu renglón.

## 2. Tres lecturas cortas (20 min)

Están en inglés. Si no leés inglés, podés usar un traductor.

**[Docker Engine security](https://docs.docker.com/engine/security/).** Leé «Linux kernel capabilities».

1. ¿Cuál es la mejor práctica con las capabilities, según el último párrafo de la sección?

**[Docker Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Docker_Security_Cheat_Sheet.html), de OWASP.** Leé la regla 1 y «Stronger isolation with VM-based containers», cerca del final.

2. ¿Con qué compara la regla 1 darle a alguien acceso al socket?
3. ¿Qué tres cosas cruzan la separación de una máquina virtual?

**[SP 800-190](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-190.pdf), del NIST.** Leé el §3.4.3, en la página 17 según el número impreso.

4. Nombra tres configuraciones inseguras. ¿Cuáles?

**Si una no abre**, seguí con las lecturas de la clase, que explican lo mismo, y anotá cuál faltó.

**Para retomar:** tus cuatro respuestas.

## 3. La tabla de las ocho (30 min)

En papel o en una planilla, y **antes** de tocar el programa. Esto es lo que hace cada una:

| Configuración | De quién | Qué tiene que hacer |
| --- | --- | --- |
| `boletin` | Una radio | Lee notas y arma un boletín |
| `panel` | Una cooperativa | Muestra en una página qué contenedores están corriendo |
| `respaldo` | Un club | Copia cada noche la configuración de la máquina |
| `medidor` | Un vivero | Pasa a una planilla las medidas que otro programa deja en una carpeta |
| `etiquetas` | Una editorial | Imprime en una impresora conectada por USB |
| `reloj` | Una sala de ensayo | Muestra la hora en una pantalla |
| `conversor` | Un archivo histórico | Convierte escaneos viejos a otro formato |
| `indice` | Un museo | Arma el índice de búsqueda de las fichas |

En la máquina de la cooperativa, el grupo 988 es `docker`: quien está en él puede conectarse al socket.

1. Abrí cada archivo de `ocho/` con un editor de texto y completá una tabla de cuatro columnas:

   | Configuración | Qué límite se perdió, y qué campo lo muestra | Qué queda al alcance | Qué opción se cambia |
   | --- | --- | --- | --- |

   Cada una perdió por lo menos un límite. **Tres perdieron dos.** Para «qué opción se cambia» pensá en lo que tiene que hacer: el arreglo no tiene que cortar el trabajo.
2. Marcá las dos donde el límite se perdió **porque falta un campo**.
3. `panel` monta el socket con `:ro`. Explicá en no más de tres renglones, sin copiar la lectura, por qué igual puede dar órdenes a Docker.
4. Ordená las ocho: cuál arreglarías primero y cuál al final, con el motivo de esas dos.

**Para retomar:** la tabla, tu explicación y el orden.

## 4. La comprobación (30 min)

Completá `revisar.py`. La función `revisar` recibe una configuración y devuelve una lista con el nombre de cada hallazgo. Ya están hechos `root` y `socket`. Faltan seis:

| Nombre | Cuándo se agrega |
| --- | --- |
| `carpeta` | El origen de un montaje es una carpeta del sistema, también si termina en `:ro` |
| `red` | `NetworkMode` es `host` |
| `privilegiado` | `Privileged` es verdadero |
| `capability` | `CapAdd` tiene algo, sea lo que sea |
| `filtro` | `SecurityOpt` tiene `seccomp=unconfined` |
| `memoria` | `Memory` es 0 |

`leer.py` ya pone el valor que corresponde donde falta un campo, así que siempre están todos.

1. Completá los seis. Cada uno son dos renglones, con la misma forma que el de `root`: un `if` y un `append`. Respetá la sangría, los espacios del comienzo.

   Dos ayudas: `config["CapAdd"]` es una lista, y `if` con una lista vacía no entra. Para saber si algo está en una lista se escribe `"algo" in lista`.
2. Corré y compará con tu tabla, renglón por renglón:

   ```sh
   python3 mirar.py ocho
   ```

   Si difieren, volvé al archivo y decidí **cuál está mal, tu tabla o tu programa**.
3. Abrí los dos archivos de `aparte/`. Predecí qué va a dar cada uno y corré:

   ```sh
   python3 mirar.py aparte
   ```

   Uno tiene que pasar. El otro usa un campo que esta clase no mira. ¿Por qué el programa contesta «no lo puedo evaluar» y no «sin hallazgos»?
4. **El verificador.** Prueba tu programa con configuraciones que no viste. Desde tu carpeta `contenedores`, con la ruta del repositorio que descomprimiste:

   ```sh
   sh RUTA/tramos/nube/labs/06-lo-que-limita-un-contenedor/check.sh . programa
   ```

   El punto es la carpeta donde estás. Sin `sh`, por ejemplo en Windows: `py RUTA\tramos\nube\labs\06-lo-que-limita-un-contenedor\comprobar.py . programa`. El renglón que falla muestra la configuración y lo que esperaba.

   Si no te sale, el README del laboratorio tiene «Si algo falla». Si seguís sin poder, abrí la solución de esta parte, copiá el programa y explicá con tus palabras cada línea.
5. Escribí un caso de tu mundo donde esta comprobación señalaría algo que está bien así. Señalar es una pregunta: la respuesta la da la tarea.

**Para retomar:** `revisar.py` y la salida. **Es el mejor lugar para cortar.**

## 5. Mirarlo de verdad (20 min)

Hasta acá leíste configuraciones. `salidas-docker.txt` tiene lo que pasó al correr comandos con Docker en una máquina descartable de GitHub. Es del 27 de diciembre de 2026, con Docker 28.0.4.

Antes de abrirlo, predecí:

1. Un programa intenta cambiar los permisos de un socket montado con `:ro`. ¿Puede? Después, por ese mismo socket, le pide a Docker que cree un contenedor. ¿Puede?
2. En la máquina hay una página que escucha en `127.0.0.1`. ¿La ve un contenedor con su propia red? ¿Y uno con `--network host`?
3. A un contenedor se le suma `NET_ADMIN`, la capability que permite cambiar la configuración de red. ¿Puede cambiarla si corre como root? ¿Y con otra cuenta?
4. Un contenedor común y uno privilegiado cuentan los dispositivos de `/dev`. ¿Cuál ve más?

Ahora abrí el archivo y buscá cada sección. En la 1 aparecen tres datos que el kernel guarda de cada proceso:

- `CapEff`: qué capabilities puede usar, escritas como un número en base 16. Todo ceros quiere decir ninguna.
- `NoNewPrivs`: 1 si no puede ganar privilegios después.
- `Seccomp`: 2 si tiene un filtro de llamadas, 0 si no.

5. Compará cada predicción con la salida y anotá las que cambiaste.
6. Elegí una sección y escribí qué **no** muestra.

**Optativo:** si ya tenés Docker, podés repetir los dos primeros comandos de la sección 1, y los de las secciones 5 y 6. No hace falta para seguir. No repitas en tu computadora los que usan `--privileged`, `seccomp=unconfined`, el socket o `--network host`.

**Para retomar:** las predicciones y lo observado.

## 6. El sitio, con lo justo (30 min)

La **Red de Bibliotecas Populares Calafate** tiene el catálogo en «catalogo-web», un contenedor en su máquina de la nube. Celia Brizuela coordina y Nahuel Ortiz se ocupa de los sistemas. Quien lo instaló dejó `catalogo-anterior.json`.

La ficha dice **toda** la tarea:

> - **S1.** No necesita ser root. La imagen trae la cuenta 10001, llamada `catalogo`.
> - **S2.** Lee los archivos de `/srv/calafate/publicado`. Adentro del contenedor los busca en `/datos`. No los cambia. Al lado, en `/srv/calafate/prestamos`, está qué se llevó cada persona, y no lo usa.
> - **S3.** Escucha en el puerto 8080. Las visitas se las pasa otro contenedor, por una red de Docker que se llama `red-sitio`. Antes escuchaba en el 80 de la máquina, que pide una capability.
> - **S4.** Guarda archivos temporales en `/tmp`, y pueden perderse. No escribe en ningún otro lado.
> - **S5.** En el día de más visitas usó 180 MB de memoria y 20 procesos. La máquina tiene 2 GB y corren otros programas: el tope de memoria no puede pasar de 1 GB, ni el de procesos de 200.
> - **S6.** No necesita ninguna capability, ni ejecutar programas que le den más privilegios.

1. Pasale tu comprobación:

   ```sh
   python3 mirar.py catalogo-anterior.json
   ```

   Después leelo vos. Hay un problema grave que la comprobación **no** señala, porque no es una opción peligrosa en general. ¿Cuál es, y qué línea de la ficha lo muestra?
2. Cambiá `catalogo.json`, que empieza igual que el anterior. Escribilo campo por campo, y anotá al lado de cada uno la línea de la ficha que lo decide. Tres formas para copiar:

   ```json
   "SecurityOpt": ["no-new-privileges"],
   "Tmpfs": { "/tmp": "size=64m" },
   "Memory": 268435456,
   ```

   `Memory` va en bytes: 256 × 1024 × 1024 es 268435456. Elegí tu propio tope, con margen.
3. Corré tu comprobación con `catalogo.json`, y después el verificador completo:

   ```sh
   sh RUTA/tramos/nube/labs/06-lo-que-limita-un-contenedor/check.sh .
   ```

   Tiene que terminar en «Todo bien.». No prueba que el sitio ande: compara la configuración con la ficha.
4. Escribí el comando `docker run` que daría esa configuración. La lectura 3 tiene las opciones. La imagen se llama `calafate/catalogo:7`.
5. Escribí dos cosas que probarías antes de reemplazar el contenedor viejo: una que tiene que andar y una que tiene que fallar.

**Para retomar:** `catalogo.json`, el comando y las dos pruebas.

## 7. El agente que corre su propio código (25 min)

En papel y **sin ayuda**. «asistente-consultas» es el agente de la Red: un programa que usa un modelo de IA para contestar preguntas del público. Quieren que también haga cuentas:

> - **G1.** Cuando la pregunta lo pide, el agente escribe un programa corto en Python y lo corre. Por ejemplo, para saber cuántos libros de poesía hay en cada biblioteca. Nadie lee ese programa antes.
> - **G2.** Las preguntas llegan de cualquiera, por la página. Lo que alguien escribe puede cambiar el programa que sale.
> - **G3.** Para esas cuentas alcanza con `libros.json`, que ya está publicado.
> - **G4.** El agente tiene una clave para usar el modelo. El programa que escribe no la necesita.
> - **G5.** Todo corre en la misma máquina que el sitio, donde está `/srv/calafate/prestamos`.
> - **G6.** Nahuel midió: cada cuenta tarda un segundo en un contenedor y tres en una máquina virtual chica. Hay unas doscientas por día.

1. Completá la tabla:

   | | Contenedor común | Contenedor con lo justo | Máquina virtual chica |
   | --- | --- | --- | --- |
   | De quién es el kernel | | | |
   | Si el código aprovecha una falla del kernel | | | |
   | Si se le monta `/srv/calafate/prestamos` | | | |
   | Si se le da la clave del modelo | | | |

2. **Decidí** dónde corre ese código. Escribí el motivo con las líneas de la ficha, qué costo aceptás y qué te haría cambiar de opinión.
3. Escribí qué recibe el código y qué no: archivos, claves y red.
4. Nahuel pregunta: «Si ya está en una máquina virtual, ¿podemos lanzarlo como root ahí adentro?». Contestale.

**Para retomar:** la tabla y tu decisión.

## 8. La escuela (15 min)

En papel y **sin ayuda**. Caso ficticio.

Una escuela técnica corrige programas que escriben sus estudiantes. Hoy los corre una docente, a mano. Hay dos propuestas:

> **Propuesta A.** Una máquina virtual chica para cada programa, que se borra al terminar. Se le monta la carpeta `/srv/escuela/notas`, con permiso para escribir, para que el resultado quede anotado solo. También lleva la clave del correo de la escuela, para avisar.
>
> **Propuesta B.** Un contenedor con lo justo para cada programa, sin red, que recibe solo los casos de prueba y se borra al terminar. Devuelve texto. Otro programa, que escribió la docente, lee ese texto, anota la nota y avisa.

Los programas los escriben personas que la escuela conoce, y nadie los revisa antes. En la misma máquina no hay nada más que las notas.

Decidí qué hacés mañana y entregá, en menos de una página, la decisión con su motivo, qué puede salir mal con cada propuesta y qué cambio las mejora.

**Para retomar:** guardá tu respuesta antes de abrir la solución.

> **Fuentes:** las tres lecturas de la parte 2: Docker, solo enlace; [OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Docker_Security_Cheat_Sheet.html), CC BY-SA 4.0; [NIST](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-190.pdf), dominio público de Estados Unidos. Las salidas de `salidas-docker.txt` son de una corrida propia. El laboratorio y los casos son propios e inventados, también las medidas de tiempo y de memoria.
