# Doce conexiones y dos reglas (150 min)

La práctica suma 150 minutos en seis partes. Son dos mitades: predecir y programar (partes 1 a 3), y corregir y decidir (4 a 6). **Se puede cortar después de la 3 y seguir otro día.** Todo queda en `trabajo/`.

**Ayuda permitida: documentación** en las partes 1, 3 y 4: las lecturas, el README del laboratorio, la documentación de Python y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En las partes 2, 5 y 6, **sin ayuda**: tus notas, esta consigna y los archivos. Todo es gratis y sin cuenta. Solo la parte 1 y la descarga usan internet.

Necesitás Python 3.9 o posterior. **Si un paso falla, no sigas con el siguiente:** anotá el comando y el mensaje, y mirá «Si algo falla» en el README.

**Todos los casos son ficticios.** Las redes son archivos en tu computadora: ningún programa abre una conexión. Las direcciones de internet están reservadas para ejemplos.

## 1. Dos páginas (20 min)

Están en inglés.

1. En [la página de Google sobre reglas de firewall](https://docs.cloud.google.com/firewall/docs/firewalls), leé «Specifications», «Priority» y «Source and target filtering by service account».
   - ¿Una regla puede valer para la entrada y la salida a la vez? ¿Qué pasa con las respuestas de una conexión permitida?
   - Una regla de prioridad 900 permite y otra de 1000 rechaza lo mismo. ¿Cuál vale? ¿Y si las dos tuvieran 1000?
   - ¿Importa cuál es más específica?
   - Una regla nombra una cuenta de servicio, y alguien crea después una máquina con esa cuenta. ¿Vale para ella?
   - ¿Quién puede cambiar una etiqueta de red (*network tag*)? ¿Qué más hace falta para poner una cuenta de servicio?
2. En [la de rutas](https://docs.cloud.google.com/vpc/docs/routes), leé el comienzo y «Routing in Google Cloud».
   - ¿Qué dos cosas forman una ruta? ¿Qué aparato físico las guarda?

Copiá la frase corta en la que te apoyás. Si una página no abre, seguí con la otra y las lecturas, y anotá cuál faltó.

**Para retomar:** guardá las respuestas.

## 2. Doce predicciones (30 min)

**Sin ayuda.** La **Red de Bibliotecas Populares Calafate**, inventada, tiene cinco máquinas en la nube. Es 14 de abril de 2027. Celia Brizuela coordina y Nahuel Ortiz se ocupa de los sistemas. Nahuel te pasa la red en un archivo.

1. Conseguí el laboratorio, si no lo tenés: [descargá el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo. Abrí la terminal y entrá en su carpeta:

   ```sh
   cd ciberseguridad-main/tramos/nube/labs/10-que-puede-llegar-a-que
   python3 redes.py preparar
   python3 redes.py ver calafate
   ```

   En Windows, el comando puede ser `py` en lugar de `python3`; no lo probamos ahí. `ver` muestra subredes, máquinas, rutas, reglas y las doce conexiones. También podés abrir `calafate/red.json`.
2. Estas son las reglas del juego. Las primeras líneas de `ver` dicen qué pasa si ninguna regla aplica.
   - Dentro de la red se usan las direcciones privadas.
   - Se anota **lo primero que falta**, en este orden: dirección pública, ruta, permiso.
   - La ruta hace falta en las dos puntas que sean máquinas de la red.
   - En el permiso, se mira primero la salida de la máquina que empieza y después la entrada de la que recibe.
   - Decide el número más chico; en un empate, la que rechaza.
   - `203.0.113.24` es la dirección con la que la biblioteca sale a internet. `192.0.2.77` es una persona cualquiera. `192.0.2.200` es un servicio de afuera.
3. Dibujá las tres subredes con sus máquinas. Después completá `trabajo/predicciones.csv`:

   | Columna | Qué va |
   | --- | --- |
   | `resultado` | `llega`, `falta dirección pública`, `falta ruta` o `falta permiso` |
   | `regla` | Si llega o falta permiso, la que decide, como `r-3`, o `ninguna` si fue lo de por defecto. Si llega entre dos máquinas, la de entrada. Si falta otra cosa, queda vacía |
   | `explicacion` | Vacía, por ahora |

   **Marcá las tres en las que tenés menos seguridad.**

Todavía no la revises: primero vas a escribir el programa.

**Para retomar:** guardá `trabajo/`.

## 3. La función que contesta (45 min)

Abrí `trabajo/alcance.py`. Tiene cuatro huecos: cada uno dice `raise NotImplementedError`, y ese renglón se reemplaza por tu código.

| Hueco | Función | Qué devuelve |
| --- | --- | --- |
| 1 | `contiene(rango, direccion)` | `True` si la dirección está dentro del rango |
| 2 | `hay_ruta(red, maquina, direccion)` | `True` si alguna ruta que vale para la subred de la máquina contiene la dirección |
| 3 | `decide(reglas)` | De una lista de reglas que ya hablan de esta conexión, la que decide. `None` si la lista está vacía |
| 4 | `contestar(red, desde, hacia, puerto)` | El resultado y la regla. El paso 1 ya está; faltan la ruta y el permiso |

- `ipaddress` viene con Python. `ip_address("10.20.1.10")` es una dirección, `ip_network("10.20.1.0/24")` es un rango, y `in` pregunta si una está en el otro. Ver [Redes como contenedores de direcciones](https://docs.python.org/es/3/library/ipaddress.html#networks-as-containers-of-addresses).
- Una ruta es un diccionario con `destino` y `subredes`, que es una lista. Una máquina tiene `subred`. Una regla tiene `prioridad` y `accion`, que es `permitir` o `rechazar`.
- En `contestar`, `partes` es la lista de las máquinas de la conexión. Cada elemento trae la máquina, el sentido que hay que mirar en ella y la otra punta, y `otra["direccion"]` es su dirección. `permiso` ya está hecha: devuelve si se permite y el id de la regla. Se devuelven dos cosas juntas: `return SIN_RUTA, None`, o `return LLEGA, regla`.

1. Completá los huecos en orden y comprobá:

   ```sh
   python3 revisar.py programa
   ```

   Si una falla te frena más de 15 minutos, escribí en castellano qué hay que mirar y en qué orden, y volvé al código.
2. Corré las doce y compará con tu tabla:

   ```sh
   python3 redes.py correr calafate
   python3 revisar.py predicciones
   ```

   Si una no coincide, **no cambies tu predicción**: escribí en `explicacion` qué no miraste.
3. **Predecí:** ¿qué falta para que `copias` llegue a `192.0.2.200:443` (c-04)? ¿Alcanza con darle una dirección pública? Escribilo y probá, sin tocar ningún archivo:

   ```sh
   python3 redes.py probar calafate copias 192.0.2.200 443 --publica copias=198.51.100.99
   ```

4. Rompelo a propósito: hacé que `decide` elija el número **más grande**. **Predecí** cuáles de las doce cambian y corré `python3 redes.py correr calafate`. Dejala como estaba.
5. `sitio-nuevo` recibió la identidad del sitio. Compará c-06 y c-07: ¿por qué entra a la base y nadie entra a él por el 443? ¿Quién tendría que poder ponerle esa identidad a una máquina, y dónde se escribe eso?

**Para retomar:** guardá `trabajo/`. **Podés cortar acá.**

## 4. Dos reglas que no están bien (20 min)

Nahuel cuenta: «Un día no podía entrar a administrar desde la biblioteca. Puse una regla por un rato, y anduvo». Lo que se decidió es esto:

- Por el puerto 22 se entra **solo** desde la biblioteca, a cualquier máquina a la que se pueda llegar desde ahí. Nadie más, tampoco desde otra máquina de la Red.
- Las demás conexiones siguen como están: lo que llega, llega, y lo que no, no.
- No queda ninguna regla que no decida nunca.

1. Encontrá la regla temporal que abre la administración. ¿A quién deja entrar hoy? Probá por lo menos dos orígenes, uno de internet y uno de adentro, con `python3 redes.py probar calafate ORIGEN DESTINO 22`.
2. Encontrá la regla que no decide ninguna conexión, y la que decide antes. Explicá por qué Nahuel no podía entrar.
3. **Predecí** qué pasa si solo borrás la temporal. Después corregí `trabajo/reglas.json` y comprobá:

   ```sh
   python3 redes.py correr calafate --corregidas
   python3 revisar.py reglas
   ```

   Hay más de una corrección buena. El verificador mira qué llega y qué no, no cómo la escribiste.
4. ¿Cuáles de las doce cambiaron? Escribí también qué habría que hacer con las conexiones de administración que ya estaban abiertas.

**Para retomar:** guardá `trabajo/`.

## 5. Seis casos (20 min)

**Sin ayuda.** Ahora la pregunta es dónde se arregla. En `trabajo/casos.csv`, poné en `resuelve`:

- **`red`**: alcanza con cambiar una dirección, una ruta o una regla de firewall de la red propia.
- **`política`**: alcanza con cambiar quién puede pedirle qué al proveedor, o con qué credencial. Retirar una clave o el acceso de una cuenta también es esto, y las opciones de un depósito.
- **`las dos`**: hay dos cosas fuera de lo decidido, y arreglar una deja la otra.

Cada caso es aparte. Lo que no se nombra ya está como se decidió.

1. Un depósito con planillas de préstamos se abre sin cuenta desde cualquier lado. Nadie de afuera tendría que verlas.
2. Una clave de acceso del programa `copias` quedó en la computadora de alguien que ya no trabaja en la Red. Con ella se leen los depósitos desde cualquier lado.
3. Una máquina de pruebas tiene dirección pública, y una regla deja que cualquiera abra una conexión con su base de datos. Las cuentas de esa base están bien. Nadie de afuera tendría que poder conectarse.
4. A la máquina de un programa se le puede entrar por el puerto 22 desde cualquier lado, y tendría que ser solo desde la biblioteca. Además, su identidad puede leer todos los depósitos, y se decidió que lea uno.
5. Alguien que dejó la Red sigue entrando con su cuenta al panel del proveedor, desde su casa.
6. La máquina del asistente puede abrir conexiones con la de copias, y se decidió que no. Para abrirlas no usa ninguna credencial de la nube.

En `porque`, una frase: por dónde entra hoy quien no tendría que entrar. Después:

```sh
python3 revisar.py casos
```

Si cambiás una respuesta, escribí en `explicacion` qué habías puesto. Para cerrar: en el caso 1, alguien propone cerrar los puertos de las cinco máquinas. ¿Qué le mostrarías?

**Para retomar:** guardá `trabajo/`.

## 6. El astillero (15 min)

**Sin ayuda.** Caso ficticio, y otra red. Un astillero cooperativo usa otro proveedor, y vos no sabés cuál. Leé la primera línea antes que nada:

```sh
python3 redes.py ver astillero
```

Predecí las seis en `trabajo/astillero.csv`, con las mismas columnas y las mismas reglas del juego. Recién entonces:

```sh
python3 redes.py correr astillero
python3 revisar.py astillero
python3 revisar.py
```

El último revisa todo menos tus respuestas en papel y los textos libres: eso lo comparás con la solución. Escribí qué conexión daría otra cosa si esta red tuviera los valores por defecto de la otra, y por qué x-1 no cambia.

**Para retomar:** guardá todo antes de abrir la solución.
