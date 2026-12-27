# Solución: encontrar qué se movió

Tu caso tiene otro número y otros cambios: los tuyos los da `python3 nube.py respuesta practica`. Acá está el método, con el caso número 8. Las salidas son de este laboratorio. Para verlo en tu computadora, cambiale el nombre a tu carpeta `trabajo/practica/` y corré `python3 nube.py armar --numero 8`.

## 1. La guía de OWASP

1. Los *ghost resources* son recursos difíciles de detectar y de observar, y salen sobre todo de los que no tienen etiqueta. Además del desvío, «can add to billing costs, make maintenance difficult, and affect the reliability»: suman gasto, complican el mantenimiento y afectan la confiabilidad.
2. Se arma una infraestructura nueva con la especificación actualizada, y la anterior se saca de servicio. No se retoca la que está andando.
3. Al crear la infraestructura: «while provisioning». Después sirven para evaluar riesgos, buscar la causa de un incidente e identificar amenazas.
4. Necesita lo decidido. Sin eso puede ver que algo cambió, y no si está mal. Es respuesta propia: vale con otras palabras.

## 2. Los diez pedidos

```text
pedido  previsto                obtenido                qué decidió                       difiere
1       está prohibido          está prohibido          SinRevisarNoSale
2       permitido               permitido               GuardarPublico
3       no hay permiso          no hay permiso          ninguna línea
4       está prohibido          está prohibido          NoVerPersonas
5       permitido               permitido               lista
6       permitido               permitido               CoordinacionAdministra
7       permitido               permitido               lista
8       permitido               permitido               LeerPublicado
9       permitido               permitido               lista
10      permitido               permitido               GuardarCopias
Coinciden 10 de 10.
```

- **5, 7 y 9** son la pista. El sitio, el agente y alguien sin cuenta leen los turnos. Ninguna política lo permite: lo permite la lista de acceso del archivo, y el bloqueo general está apagado. Quien lee solo las políticas contesta «no hay permiso». Es el error más probable de este caso.
- **3 y 4** dan el mismo rechazo por motivos distintos. A «copias» nadie le dio permiso sobre las planillas. A Nahuel una línea se lo prohíbe, aunque otra le permita todo lo demás.
- En los casos con `NotAction`, los pedidos de esa identidad dan «no lo puedo evaluar». No es un error tuyo ni del programa: D8 dice que eso se reescribe.

Las diez respuestas comprueban que sabés leer la nube. Que un pedido dé lo que contestaste no dice que esté bien: hay que compararlo con lo decidido.

## 3. Los cinco huecos

**Antes de programar:** si «no lo puedo evaluar» se cuenta como «rechazado» y la fila esperaba «rechazado», da igual. La fila más dudosa sale como buena.

Hueco 5:

```python
    if isinstance(observado, NoPude):
        return "no pude"
    return "igual" if esperado == observado else "distinto"
```

El orden importa: primero se pregunta si se pudo mirar.

Hueco 1:

```python
        if resultado == NO_SE:
            observado = NoPude(linea)
        elif resultado == PERMITIDO:
            observado = "permitido"
        else:
            observado = "rechazado"
```

Hueco 3:

```python
    for campo, esperado in caso.decidido["contenedor"].items():
        filas.append((campo, esperado, config[campo]))
```

Hueco 4:

```python
    for campo, esperado in decidido.items():
        valor = lecturas_elegidas(observado) if campo == "lecturas" else observado.get(campo)
        filas.append((campo, esperado, valor))
```

Hueco 2:

```python
    for identidad, campos in decididas.items():
        for campo, esperado in campos.items():
            filas.append((f"{identidad} {campo}", esperado, observadas.get(identidad, {}).get(campo)))
    for identidad in observadas:
        if identidad not in decididas:
            filas.append((identidad, "no existe", "existe"))
```

El primer bucle recorre lo decidido y encuentra lo que cambió o falta. El segundo recorre lo que hay y encuentra lo que sobra. Con uno solo, una credencial que nadie pidió pasa sin aviso.

El error más probable en los huecos 3 y 4 es dejar un `return` adentro del bucle: se mira la primera fila y ninguna más.

**La tercera salida.** Sin `registro.json`, el caso 8 termina así:

```text
NO LO PUDE COMPROBAR  registro: registro
    falta registro.json
Iguales: 54. Distintas: 6. Sin comprobar: 1.
```

Hay una distinta menos que con el archivo: la del registro. No se arregló nada. Dejó de verse.

## 4. Lo que encontró

```text
DISTINTO  almacenamiento: bloqueo
    esperado: prendido
    observado: apagado
DISTINTO  almacenamiento: red-calafate-planillas/turnos/2027-03.csv
    esperado: nadie de afuera
    observado: cualquiera
DISTINTO  accesos: role/asistente-consultas s3:GetObject red-calafate-planillas/turnos/2027-03.csv
    esperado: rechazado
    observado: permitido
DISTINTO  accesos: role/catalogo-web s3:GetObject red-calafate-planillas/turnos/2027-03.csv
    esperado: rechazado
    observado: permitido
DISTINTO  credenciales: user/celia minutos
    esperado: 480
    observado: 240
DISTINTO  contenedor: Binds
    esperado: /srv/calafate/publicado:/datos:ro
    observado: /srv/calafate/publicado:/datos:ro, /var/run/docker.sock:/var/run/docker.sock:ro
DISTINTO  registro: lecturas
    esperado: red-calafate-copias, red-calafate-planillas
    observado: red-calafate-copias
Iguales: 55. Distintas: 7. Sin comprobar: 0.
```

Son siete filas y cuatro cambios:

| Orden | Qué cambió | Decisión | Pedido | Se queda o vuelve | Al alcance |
| --- | --- | --- | --- | --- | --- |
| 1 | La lista de `turnos/2027-03.csv` deja leer a `AllUsers`, y el bloqueo está apagado. Mueve cuatro filas | D7, D2 y D3 | P-44 autoriza apagar el bloqueo. La lista no tiene pedido | La lista vuelve. El bloqueo, a elección | Cualquiera lee los turnos, con nombres |
| 2 | El sitio tiene montado el socket de Docker | D12 | Ninguno | Vuelve | Si la cuenta del contenedor puede usarlo, quien controle el sitio llega a toda la máquina |
| 3 | El registro no anota las lecturas de las planillas | D13 | P-41 habla de `red-calafate-catalogo`: no dice esto | Vuelve | No abre nada. Lo que se lea no queda escrito |
| — | La sesión de Celia dura 240 minutos | D9 y D14 | P-45, aprobado, sin fecha de fin, dice eso | **Se queda** | Nada nuevo |

**Las dos piezas.** P-44 tranquilizaba con una prueba: se intentó abrir los seis archivos desde afuera y ninguno abrió. Se hizo con el bloqueo prendido, que tapaba la lista. La prueba no podía dar otra cosa. Había que leer las listas y las políticas, o preguntar qué daría sin el bloqueo.

**El orden.** El 1 es el único que hoy llega a gente de afuera. Entre el 2 y el 3 hay lugar para discutir: subir el registro es razonable si explicás que querés ver qué se lee mientras arreglás. Lo que no se sostiene es ponerlo antes que el 1.

## 5. Corregir y comparar

En el caso 8:

- `depositos/red-calafate-planillas.json`: sacar de `Grants` el permiso de `AllUsers` sobre los turnos. El de `cuenta-interna` se queda.
- `cuenta.json`: `bloqueo` en `prendido`. También vale dejarlo apagado, por P-44, y cambiar esa fila en `decidido.json` a `apagado`.
- `contenedor.json`: `Binds` con la carpeta publicada y nada más.
- `registro.json`: sumar `arn:aws:s3:::red-calafate-planillas/` en `values`.
- `decidido.json`: los minutos de `user/celia` pasan a 240. Nada más.

```text
Iguales: 62. Distintas: 0. Sin comprobar: 0.
```

Con ese cero podés escribir: «Hoy, las 62 filas que tenemos coinciden con lo decidido». Y todavía queda un cambio:

```text
2. El agente tiene una segunda política, `identidad-prueba`, que le deja leer `red-calafate-copias`. (rompe D2)
   Al alcance: El agente lee la copia de toda la base, con los datos de las personas.
   Arreglo: Sacar `identidad-prueba` de `politicas/adjuntas.json`.
   En eventos.json: no figura.
   Fila de decidido.json: ninguna.
```

Se escapó porque ninguna fila preguntaba si el agente lee las copias. D2 dice «no lee nada más», y a filas pasaron solo las planillas y el catálogo. Con la fila nueva, el comando avisa:

```text
DISTINTO  accesos: role/asistente-consultas s3:GetObject red-calafate-copias/2027-04-04.db
    esperado: rechazado
    observado: permitido
Iguales: 62. Distintas: 1. Sin comprobar: 0.
```

Por su alcance iba segundo, antes que el socket o al lado. Corregido:

```text
Listo: la nube cumple lo decidido, y tu comando no encuentra diferencias.
```

**Las filas que faltan.** El laboratorio elige uno de estos cinco cambios sin fila en cada caso. Los nombres cambian con la organización:

| Decisión | Fila para sumar |
| --- | --- |
| D2, el agente no lee nada más | En `accesos`: `role/asistente-consultas` lee una copia, `rechazado` |
| D6, nadie borra las copias | En `accesos`: `user/nahuel` borra una copia, `rechazado` |
| D9, las personas entran con segundo factor | En `credenciales`, en cada persona: `"segundo_factor": true` |
| D12, el tope de procesos | En `contenedor`: `"PidsLimit": 60` |
| D13, dónde se guarda el registro | En `registro`: `"guardado_en": "cuenta-registros"` |

Sumar las cinco no hace que estén todas. Hace que estén las que ya sabemos que faltaban.

## 6. Lo que pasó, y el proveedor

**Los eventos del caso 8:**

| Cambio | Evento | Qué se puede decir |
| --- | --- | --- |
| Registro sin las lecturas de planillas | e-01, 09:40:18, sesión `guardia` de `mantenimiento` | Lo hizo esa sesión. Nadie decidió ese nombre: no sabemos quién la abrió. Haría falta el `AssumeRole` |
| Bloqueo apagado | e-05, 12:05:50, sesión `nahuel` | Coincide con P-44 |
| Lista abierta | No figura | Pudo ser otro día. También pudo ser el 5 después de las 09:40:18, cuando ya no se anotaba lo que se hacía con esos archivos |
| Socket y segunda política | No figuran | El archivo no trae cambios de identidades ni del contenedor |

- **Las 11:26:31.** No la cambió: `errorCode` dice `AccessDenied`. Vale la pena contarlo. El agente pidió darse permiso sobre las planillas, y nada en su tarea lo necesita. Quién se lo pidió no lo dice este archivo.
- **¿Nadie leyó los turnos?** No se puede saber. Las lecturas de las planillas se dejaron de anotar a las 09:40:18, antes de que se apagara el bloqueo. En otros casos sí se anotaban, y figura una lectura a las 15:12:40: ahí se sabe que alguien los leyó.

**Una página que sirve,** entre muchas:

| Qué hace el proveedor | Qué puedo mirar yo | Qué le pido |
| --- | --- | --- |
| Aplicar las reglas como las documenta | Pedir algo que se tiene que rechazar, en una cuenta de prueba. Nuestro comando **no** lo comprueba: usa un evaluador nuestro | Dónde avisa si cambia cómo se evalúan |
| Controlar quién entra al centro de datos | Nada | El informe de un auditor externo, con la fecha que cubre |
| Cambiar y destruir discos | Nada | Cómo lo hace, y qué constancia da |
| Mantener al día los sistemas que sostienen el almacenamiento | Un panel, que muestra lo que el proveedor informa | Qué se compromete a hacer, y en cuánto tiempo |
| Separar nuestros datos de los de otros clientes | Nada | Cómo los separa, y quién de afuera lo revisó |
| Entregar un registro completo | Hacer un pedido mío y buscar su evento | Qué pedidos no anota, y cuánto tarda en aparecer |
| Avisar si tiene un incidente | Si el correo de contacto de la cuenta es el nuestro | En cuánto tiempo avisa, y por dónde |

La primera fila es la que **parece** comprobada. Tu comando dice qué debería pasar según las reglas; no le preguntó nada a la nube real. Otra respuesta buena es `IsLogging`: dice que el registro está encendido, no que los eventos lleguen.

## 7. El ensayo

Tu caso es propio, y la respuesta la da el programa. Para saber cómo te fue, mirá esto:

- **Encontraste antes de correr** alguna decisión sin fila. Si la que faltaba en tu caso estaba entre ellas, no se te escapó nada por ese lado.
- **Diez predicciones antes del evaluador,** sin tocarlas después.
- **La pareja, explicada con las dos piezas.** Decir «el archivo quedó público» es la mitad. La otra es qué lo tapaba o qué le faltaba.
- **El pedido que no alcanza.** Hay uno en cada caso: vencido, rechazado, en estudio, o que dice otra cosa. Mirá si lo descartaste y con qué pregunta.
- **Un orden con motivos,** con quién llega a qué.
- **El motivo de lo que se escapó.** «No me di cuenta» no sirve para la próxima. «No había fila» o «no miré la fecha», sí.

Si no llegaste con el tiempo, fijate en qué parte se fue. Lo más común es corregir antes de tener la tabla entera, y tener que volver.
