# Tres copias, cinco cuentas y seis archivos

La práctica suma 185 minutos en ocho partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos días, el mejor corte es al final de la parte 4.

**Ayuda permitida: documentación** en las partes 1 a 7: los textos de la clase, el README del laboratorio y las páginas enlazadas. En la parte 8, **sin ayuda**: solo tus notas. Es gratis, y no hace falta un clúster, Docker ni una cuenta de nube. Internet se usa para descargar el laboratorio y para la parte 2.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia.

**Todas las organizaciones son ficticias.** Los archivos tienen la forma de los de Kubernetes, y ningún programa lanza nada: las copias son renglones en un archivo.

**El caso.** La **Red de Bibliotecas Populares Calafate** pasó su catálogo a Kubernetes. Celia Brizuela coordina. Nahuel Ortiz se ocupa de los sistemas: administra el clúster, y su cuenta no está en los archivos.

## 1. Mirar lo que hay (10 min)

Necesitás Python 3.9 o posterior.

1. Descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo.
2. Copiá la carpeta `tramos/nube/labs/11-el-orquestador-cumple/inicial` a un lugar tuyo y llamala `orquestador`.
3. Abrí la terminal, la ventana donde se escriben comandos, y entrá con `cd`, un espacio y la ruta de `orquestador`. Si la ruta tiene espacios, va entre comillas.
4. Fijate la versión:

   ```sh
   python3 --version
   ```

   En Windows, escribí `py` donde dice `python3`. No probamos la práctica en Windows: si algo da distinto, anotalo.

| Archivo | Qué es | Parte |
| --- | --- | --- |
| `pedido.json` | El ReplicaSet del catálogo | 3 y 4 |
| `bucle.py` | El controlador, a medio hacer. Lo completás vos | 3 |
| `simular.py` | Lo corre y lleva la cuenta de las copias | 3 y 4 |
| `quien-puede.json` | Espacios, cuentas, secretos, roles y ataduras | 5 |
| `respuestas.json` | Para tus diez respuestas | 5 |
| `puede.py` | Contesta si la API acepta un pedido, mirando los roles | 5 y 6 |
| `separado.json` | Empieza igual que `quien-puede.json`. Lo cambiás vos | 6 |
| `filtro.py` | El filtro de entrada, a medio hacer. Lo completás vos | 7 |
| `seis/` y `aparte/` | Pods para pasar por el filtro con `mirar.py`, que usa `leer.py` | 7 |

`bucle.en.py` y `filtro.en.py` son iguales, con los comentarios en inglés.

5. Abrí `pedido.json` y anotá tres datos: cuántas copias pide, en qué espacio y con qué imagen.

**Para retomar:** la carpeta `orquestador` y tus tres datos.

## 2. Tres lecturas cortas (20 min)

**[Controladores](https://kubernetes.io/es/docs/concepts/architecture/controller/)**, en español. Leé desde el comienzo hasta «Control directo».

1. El controlador de Job, ¿ejecuta él los Pods? ¿Qué hace?

**[Using RBAC Authorization](https://kubernetes.io/docs/reference/access-authn-authz/rbac/)**, en inglés. Leé «Role and ClusterRole», hasta los ejemplos. Si no leés inglés, podés usar un traductor.

2. ¿Cómo se combinan los permisos, y qué clase de reglas no existe?

**[Role Based Access Control Good Practices](https://kubernetes.io/docs/concepts/security/rbac-good-practices/)**, en inglés. Leé «Listing secrets» y «Workload creation».

3. ¿Qué dos cosas da, sin decirlo, el permiso de crear Pods en un espacio?
4. ¿Cómo califica los límites adentro de un mismo espacio?

**Si una no abre**, seguí con las lecturas de la clase, que explican lo mismo, y anotá cuál faltó.

**Para retomar:** tus cuatro respuestas.

## 3. El bucle (25 min)

Completá `bucle.py`. La función `decidir` recibe el pedido y la lista de copias que corren, y devuelve una lista de órdenes. Son textos, de dos formas:

- `"crear"`, una vez por cada copia que falta;
- `"borrar NOMBRE"`, una vez por cada copia que sobra.

Si no falta ni sobra ninguna, la lista queda vacía. **Solo cuenta copias**: no mira qué imagen tiene cada una.

Tres ayudas. Para repetir algo dos veces:

```python
for _ in range(2):
    ordenes.append("hola")
```

`copias[3:]` es la lista sin las tres primeras. Y el nombre de una copia es `copia["nombre"]`.

1. Completá los dos lugares marcados. Respetá la sangría, los espacios del comienzo.
2. Cuál se borra cuando sobran es una elección tuya: escribila en un renglón. Kubernetes sigue varios criterios, y uno es que las más nuevas se van antes.
3. **El verificador.** Desde tu carpeta `orquestador`, con la ruta del repositorio que descomprimiste:

   ```sh
   sh RUTA/tramos/nube/labs/11-el-orquestador-cumple/check.sh . bucle
   ```

   El punto es la carpeta donde estás. Sin `sh`, por ejemplo en Windows: `py RUTA\tramos\nube\labs\11-el-orquestador-cumple\comprobar.py . bucle`. El renglón que falla muestra el caso.

   Si no te sale, el README del laboratorio tiene «Si algo falla». Si seguís sin poder, abrí la solución de esta parte, copiá el programa y explicá con tus palabras cada línea.

**Para retomar:** `bucle.py` y la salida.

## 4. Las corridas (25 min)

`python3 simular.py vuelta` da **una** vuelta del bucle y muestra qué quedó. En un clúster esas vueltas siguen solas. Acá las das vos, para ver cada una.

Antes de cada `vuelta`, anotá qué copias van a quedar y con qué imagen. Los nombres llevan un número que nunca se repite.

1. Empezá de cero y da dos vueltas. ¿Qué hace la segunda?

   ```sh
   python3 simular.py empezar
   python3 simular.py vuelta
   python3 simular.py vuelta
   ```

2. Apagá una. Predecí, y da una vuelta:

   ```sh
   python3 simular.py apagar catalogo-2
   python3 simular.py vuelta
   ```

3. Hay un error en la página, y alguien lo arregla a mano en una copia. Predecí, y da una vuelta:

   ```sh
   python3 simular.py cambiar catalogo-1 calafate/catalogo:7-arreglo
   python3 simular.py vuelta
   ```

4. Esa copia se cae. ¿Con qué imagen vuelve?

   ```sh
   python3 simular.py apagar catalogo-1
   python3 simular.py vuelta
   ```

5. Ahora hacelo bien: en `pedido.json`, cambiá la imagen por `calafate/catalogo:8`. Predecí, y da una vuelta. Después apagá `catalogo-3` y da otra.
6. Contestá en papel:
   - ¿En qué momento se perdió el arreglo del punto 3? ¿Alguien lo borró?
   - Después del punto 5 corren dos imágenes distintas. ¿Qué falta para que las tres copias tengan la 8?
   - Alguien entra a una copia y le cambia el programa. Nahuel la borra. ¿Qué arregla eso, y qué no se sabe todavía?

Si querés repetir, `python3 simular.py empezar` vuelve al comienzo. El pedido lo volvés vos a la imagen 7.

**Para retomar:** tus predicciones, las salidas y las tres respuestas. **Es el mejor lugar para cortar.**

## 5. Diez preguntas (30 min)

`quien-puede.json` tiene tres espacios y **cinco cuentas**. Los secretos están sin su contenido. Esto es lo que hace cada una:

| Cuenta | Qué es | Su tarea |
| --- | --- | --- |
| `celia` | Una persona | Mira qué Pods corren en todos los espacios |
| `guardia` | Una persona | Controla cada mañana que no falte ningún secreto en `biblioteca` |
| `publicador` | Cuenta de servicio | Publica el catálogo: crea y borra Pods en `biblioteca`, y lee su registro |
| `asistente` | Cuenta de servicio | El agente que contesta preguntas. Lee y cambia los avisos de la página |
| `copias` | Cuenta de servicio | Hace las copias de seguridad. Lee dos claves |

Los avisos son ConfigMaps, objetos con textos que la página muestra y nadie ejecuta. Todavía **no hay** ningún filtro de entrada.

En papel, y **sin correr nada**, contestá «sí» o «no», con los roles y las ataduras que lo deciden. Las preguntas son de dos clases:

**¿La API acepta este pedido?** Cuenta solo lo que dan los roles.

1. `celia` pide la lista de Pods de `prestamos`.
2. `celia` pide leer `clave-copias`, en `biblioteca`.
3. `copias` pide leer `clave-inscripciones`, en `talleres`.
4. `asistente` pide cambiar un ConfigMap de `biblioteca`.
5. `publicador` pide leer `clave-copias`, en `biblioteca`.

**¿Puede terminar conociendo el contenido?** Cuenta cualquier camino que abran sus permisos.

6. `publicador`, el de `clave-copias`.
7. `publicador`, el de `clave-prestamos`, que está en el espacio `prestamos`.
8. `guardia`, el de `clave-copias`.

**Y dos más.**

9. ¿La API acepta que `publicador` cree un Pod en `prestamos`?
10. ¿Puede `asistente` terminar conociendo el contenido de `clave-copias`?

Después:

1. Escribilas en `respuestas.json`, entre comillas: `"sí"` o `"no"`.
2. Comprobá las de la API con `puede.py`. Lleva el archivo, la cuenta, el verbo, el recurso y el espacio. Leer es `get`, pedir la lista es `list` y cambiar es `update`:

   ```sh
   python3 puede.py quien-puede.json celia list pods prestamos
   ```

3. Pasá las diez por el verificador, con `respuestas` en lugar de `bucle`.
4. `puede.py` contesta «no» a la 5, y es cierto. Escribí en dos renglones por qué esa respuesta no alcanza para decir que la clave está a salvo.
5. Para la 6 y la 7, escribí los pasos, uno por renglón.

**Para retomar:** las respuestas con su motivo, y los pasos.

## 6. Separar (30 min)

Hay que cortar los caminos de la 6 y la 7, y que las cinco cuentas sigan haciendo su tarea. **No le saques permisos a nadie**: el arreglo es de lugar.

1. En papel, antes de tocar el archivo: ¿qué cosas de `biblioteca` no tienen que estar al lado de quien crea Pods? ¿A qué espacio van?
2. Cambiá `separado.json`. Una cuenta de servicio, un secreto y una atadura viven en el espacio que dice su `namespace`. Mudar es cambiar ese valor. Dos cosas para mirar:
   - Un espacio nuevo tiene que estar creado: copiá un renglón `Namespace`.
   - Una atadura nombra a la cuenta **con su espacio**. Si la cuenta se muda, cambian todas las ataduras que la nombran.
3. Pasá el verificador con `separado`. Si dice que `copias` perdió una clave, buscá una atadura que siga nombrando el lugar viejo.
4. Contestá con `puede.py` y tu archivo: ¿`copias` sigue leyendo sus dos claves?
5. Contestá en papel:
   - ¿A qué secreto sigue llegando `publicador`? ¿Lo aceptarías? ¿Qué harías si no?
   - En un clúster de verdad, mudar el secreto no alcanza para estar tranquilos con esa clave. ¿Por qué, y qué más harías?

**Para retomar:** `separado.json` y tus respuestas.

## 7. El filtro (30 min)

1. Abrí los seis archivos de `seis/` y completá una tabla **antes** de programar: cuál entra, cuál no, y qué campo decidió. **Dos entran.** Las reglas están en la lectura 3.
2. Completá los tres controles que faltan en `filtro.py`. El de `runAsNonRoot` ya está: copiá su forma. Cada comentario dice qué función usar:

   | Función | Qué devuelve |
   | --- | --- |
   | `propio(contenedor, campo)` | Lo que dice el contenedor, o `None` si no dice nada |
   | `heredado(pod, contenedor, campo)` | Lo del contenedor y, si no dice nada, lo del Pod |
   | `sacadas(contenedor)` | La lista de capabilities que saca. Puede estar vacía |
   | `tipo_de_filtro(pod, contenedor)` | El tipo del filtro de llamadas, o `None` |

   En Python, los `true` y `false` del archivo son `True` y `False`. Para saber si algo falta en una lista se escribe `"algo" not in lista`.
3. Corré, compará con tu tabla y decidí **cuál está mal** si difieren:

   ```sh
   python3 mirar.py seis
   ```

4. Pasá el verificador con `filtro`.
5. Abrí los dos de `aparte/`. Predecí qué va a decir tu filtro, y corré `python3 mirar.py aparte`. Para cada uno, contestá: ¿está bien que entre? ¿Lo frenaría el perfil Restricted completo? Fijate en la lectura 3, o en la lista de volúmenes permitidos de [Pod Security Standards](https://kubernetes.io/docs/concepts/security/pod-security-standards/), en inglés.
6. Corré el verificador sin segunda palabra. Tiene que terminar en «Todo bien.».

**Para retomar:** la tabla, `filtro.py` y las respuestas sobre `aparte/`.

## 8. La compañía de títeres (15 min)

En papel y **sin ayuda**. Caso ficticio.

Una compañía de títeres vende entradas con Kubernetes. Esto es lo que se sabe:

> - **T1.** El ReplicaSet `entradas`, en el espacio `funciones`, pide 2 copias con la imagen `titeres/entradas:4`. Esa versión tiene un error: la página muestra el teléfono de quien compró.
> - **T2.** Ayer alguien cambió a mano la imagen de las dos copias que corren por `titeres/entradas:5`, que lo arregla. La página ya no muestra teléfonos. Nadie tocó el archivo.
> - **T3.** La cuenta `prensa` prueba carteles: puede crear Pods en `funciones` y leer su registro. No puede leer secretos.
> - **T4.** En `funciones` está el secreto `clave-cobros`, que usa «entradas» para cobrar.
> - **T5.** Un filtro de entrada exige los cuatro campos de la clase, en todos los espacios.

Quien coordina escribe: «Tema cerrado. La página está arreglada, `prensa` no puede leer secretos y el filtro frena cualquier Pod peligroso».

Entregá, en menos de una página: qué parte de cada una de las tres frases se sostiene y cuál no, con el dato que lo muestra; qué cambiás mañana y en qué orden, con el motivo; y qué no se puede saber con estos cinco datos.

**Para retomar:** guardá tu respuesta antes de abrir la solución.

> **Fuentes:** las tres lecturas de la parte 2 y los cuatro controles son de [la documentación de Kubernetes](https://kubernetes.io/docs/home/), de The Kubernetes Authors, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). El criterio de borrar antes las más nuevas, uno de varios, es de [ReplicaSet](https://kubernetes.io/docs/concepts/workloads/controllers/replicaset/). El laboratorio y los casos son propios e inventados.
