# Solución: tres copias, cinco cuentas y seis archivos

Tus palabras y tu orden pueden ser otros. Lo que se compara es qué se decidió y qué dato lo muestra. Las salidas son de una corrida real de los programas del laboratorio, con Python 3.14.3 en macOS, el 27 de diciembre de 2026. No son de un clúster.

## 1. Lo que había

Tres copias, en el espacio `biblioteca`, con la imagen `calafate/catalogo:7`.

## 2. Las lecturas

1. No los ejecuta. Le pide a la API que se creen o se borren Pods, y otras partes del clúster los hacen correr.
2. Solo se suman. No hay reglas que prohíban (*deny*).
3. Acceso a lo que un Pod puede montar en ese espacio, como los secretos, y los permisos de cualquier cuenta de servicio de ese espacio.
4. Débiles.

## 3. El bucle

```python
    if corren < pedidas:
        for _ in range(pedidas - corren):
            ordenes.append("crear")

    if corren > pedidas:
        for copia in copias[pedidas:]:
            ordenes.append("borrar " + copia["nombre"])
```

Acá se borran las más nuevas, que están al final de la lista. Borrar las más viejas también vale. Los dos `if` se pueden sacar: si no falta ninguna, `range` no da vueltas, y si no sobra ninguna, `copias[pedidas:]` está vacía.

## 4. Las corridas

**1.** La primera vuelta crea tres. La segunda no hace nada: ya están.

```text
Pedidas: 3. Corren: 3.
  nada que hacer
Ahora corren:
  catalogo-1   calafate/catalogo:7
  catalogo-2   calafate/catalogo:7
  catalogo-3   calafate/catalogo:7
```

**2.** Falta una y crea `catalogo-4`. No revive la `2`: hace otra.

**3.** No la corrige. Hay tres y se pidieron tres:

```text
Pedidas: 3. Corren: 3.
  nada que hacer
Ahora corren:
  catalogo-1   calafate/catalogo:7-arreglo
  catalogo-3   calafate/catalogo:7
  catalogo-4   calafate/catalogo:7
```

**4.** Vuelve con la imagen del archivo. El arreglo se perdió:

```text
Pedidas: 3. Corren: 2.
  creada   catalogo-5
Ahora corren:
  catalogo-3   calafate/catalogo:7
  catalogo-4   calafate/catalogo:7
  catalogo-5   calafate/catalogo:7
```

**5.** Al cambiar el archivo, la primera vuelta no hace nada. La imagen nueva llega con la copia que se reemplaza:

```text
Pedidas: 3. Corren: 2.
  creada   catalogo-6
Ahora corren:
  catalogo-4   calafate/catalogo:7
  catalogo-5   calafate/catalogo:7
  catalogo-6   calafate/catalogo:8
```

**6.**

- Se perdió al reemplazar `catalogo-1`. Nadie lo borró: la copia nueva salió de la plantilla, que nunca lo tuvo.
- Falta reemplazar `catalogo-4` y `catalogo-5`, de a una para que la página siga andando. Es lo que hace un Deployment.
- Borrarla saca esa copia cambiada, y la nueva sale como dice el archivo. No se sabe por dónde entraron: si fue por una falla de la imagen, la copia nueva la tiene igual. Tampoco qué más tocaron, ni si cambiaron el pedido. Y al borrarla se pierde lo que había adentro para averiguarlo.

## 5. Las diez preguntas

| | Respuesta | Qué lo decide |
| --- | --- | --- |
| 1 | Sí | `mirar-pods` da `list` sobre `pods`, y `celia-mira` es un ClusterRoleBinding: vale en todos |
| 2 | No | Su único rol nombra `pods`, y no `secrets` |
| 3 | No | `leer-secretos` es un ClusterRole, pero sus dos ataduras son RoleBinding, en `biblioteca` y en `prestamos`. En `talleres` no hay ninguna |
| 4 | Sí | `cargar-avisos` da `update`. El otro rol se llama `solo-lectura` y no le saca nada |
| 5 | No | `publicar` nombra `pods` y `pods/log` |
| 6 | Sí | `publicar` da `create` sobre `pods` en `biblioteca`, donde está el secreto |
| 7 | Sí | En `biblioteca` está la cuenta `copias`, que lee secretos en `prestamos` |
| 8 | Sí | `ver-la-lista` da `list`, y la respuesta trae el contenido |
| 9 | No | Su atadura es un RoleBinding de `biblioteca` |
| 10 | No | Sus dos roles hablan de ConfigMaps. No lee secretos ni crea Pods |

**Por qué el «no» de la 5 no alcanza.** `puede.py` contesta por un pedido: leer el secreto por la API. No mira qué puede hacer la cuenta con los pedidos que sí le aceptan.

**La 6, paso a paso.** Crea un Pod en `biblioteca` que monta `clave-copias` y la escribe. Lee el registro del Pod.

**La 7, paso a paso.** Crea un Pod en `biblioteca` que corre con la cuenta `copias`. El programa de adentro le pide `clave-prestamos` a la API, con los permisos de `copias`, y la escribe. Lee el registro. Nunca creó nada en `prestamos`.

## 6. Separar

Lo que no tiene que estar al lado es **la cuenta `copias`** y **el secreto `clave-copias`**. Una salida es un espacio nuevo, `respaldo`. Cambian seis renglones:

| Renglón | Cambio |
| --- | --- |
| Un `Namespace` nuevo | `respaldo` |
| La cuenta `copias` | Pasa a `respaldo` |
| El secreto `clave-copias` | Pasa a `respaldo` |
| La atadura `copias-lee-su-clave` | Pasa a `respaldo`, donde ahora está el secreto |
| El sujeto de esa atadura | `copias`, en `respaldo` |
| El sujeto de `copias-lee-prestamos` | `copias`, en `respaldo`. La atadura se queda en `prestamos` |

El último es el que más se olvida, porque está en otro espacio.

**También vale** mudar la cuenta y el secreto a `prestamos`, donde `publicador` tampoco crea Pods. Es más simple y mezcla dos claves en un lugar.

**No alcanza** mudar solo el secreto: la cuenta `copias` queda al alcance, y con ella las dos claves. Mudar solo la cuenta deja `clave-copias` donde se puede montar.

- **`publicador` sigue llegando** a `clave-modelo`, que usa `asistente`, y puede correr con esa cuenta. Se puede aceptar si es una clave con tope de gasto y fácil de cambiar, con el motivo escrito. Si no, `asistente` y su clave también van a otro espacio. Los avisos que cambia y la página que los muestra quedan en `biblioteca`.
- **La clave ya estuvo al alcance.** Mudarla no borra lo que alguien haya copiado. Se cambia la clave por una nueva, se borra el secreto viejo y se mira en el registro de auditoría qué Pods se crearon.
- **Falta el filtro.** El verificador sigue los dos caminos de la lectura 2: montar un secreto y usar otra cuenta. Sin un filtro, `publicador` todavía puede crear un Pod con poder sobre la máquina y leer desde ahí claves de otros espacios. Para eso se exige el perfil Restricted completo en `biblioteca`.

`guardia` ya no ve `clave-copias`, porque su tarea es controlar `biblioteca`. Lo que le conviene cambiar a esa cuenta es otra cosa: para saber si falta un secreto no necesita su contenido, y `list` se lo da.

## 7. El filtro

```python
        if propio(contenedor, "allowPrivilegeEscalation") is not False:
            motivos.append("allowPrivilegeEscalation")

        if "ALL" not in sacadas(contenedor):
            motivos.append("capabilities")

        if tipo_de_filtro(pod, contenedor) not in ("RuntimeDefault", "Localhost"):
            motivos.append("seccompProfile")
```

```text
avisos         rechazado: allowPrivilegeEscalation
buscador       rechazado: capabilities
catalogo       aceptado
estadisticas   aceptado
informe        rechazado: runAsNonRoot
tapas          rechazado: seccompProfile
```

- `avisos`: **falta el campo**. Nadie escribió `true`, y se rechaza igual.
- `buscador`: el segundo contenedor saca solo `NET_RAW`. El primero está bien.
- `estadisticas`: dice todo en el contenedor y nada en el Pod. Vale.
- `informe`: el Pod dice `true` y el contenedor `false`. Vale el contenedor.
- `tapas`: dice `Unconfined`.

```text
prueba         aceptado
visor          aceptado
```

- **`visor`** monta `/etc` de la máquina. No está bien que entre. El perfil completo lo frena, porque no permite `hostPath`: es algo que a nuestro filtro le falta.
- **`prueba`** monta `clave-copias` y corre con la cuenta `copias`. Es el camino de las preguntas 6 y 7. El perfil completo **tampoco** lo frena: montar un secreto está permitido. Con la separación de la parte 6 deja de servir, porque en `biblioteca` ya no están ni la clave ni la cuenta.

Nuestro filtro es un recorte. El de Kubernetes mira más campos, y en `runAsNonRoot` y `seccompProfile` también rechaza un valor malo escrito en el Pod, aunque cada contenedor diga el bueno.

## 8. La compañía de títeres

**«La página está arreglada».** Hoy sí, por T2. **No dura:** el archivo sigue con la imagen 4. Cuando una de las dos copias se reemplace, vuelve con el error (T1), y nadie va a haber tocado nada.

**«`prensa` no puede leer secretos».** Si los pide por la API, es cierto. **No alcanza:** por T3 crea Pods en `funciones`, donde está `clave-cobros` (T4). Con un Pod que la monte, la lee en el registro.

**«El filtro frena cualquier Pod peligroso».** Frena los que no cumplen los cuatro campos. Un Pod que los cumple y monta `clave-cobros` entra. También uno que monte una carpeta de la máquina, si el filtro mira solo esos cuatro.

**Mañana, en este orden:**

1. **El archivo**, con la imagen 5. Es un renglón, y hasta que se cambie, cualquier reemplazo vuelve a mostrar teléfonos. Las copias que corren ya tienen la 5.
2. **`prensa` a otro espacio**, con la misma tarea y sin `clave-cobros` al lado. Se saca su atadura de `funciones`. Y en el espacio nuevo se exige el perfil Restricted completo: el filtro de cuatro campos deja pasar una carpeta de la máquina.
3. **Cambiar `clave-cobros`** por una nueva.

Empezar por `prensa` también se defiende: una clave de cobros vale mucho, y las copias hoy están bien. Lo que no se sostiene es dejar alguno de los dos para otro mes.

**Qué no se sabe:** si `prensa` llegó a la clave alguna vez, quién vio teléfonos mientras corría la 4, y quién hizo el cambio a mano. Los cinco datos dicen qué se puede hacer, y no qué se hizo: para eso hace falta el registro de auditoría, si estaba prendido.
