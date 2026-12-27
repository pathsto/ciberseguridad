# Solución: un día de registro

Tus palabras y tu programa pueden ser otros. Lo que se compara es el evento, el campo y hasta dónde llega cada frase. Las salidas son de este laboratorio, con el programa de abajo.

## 1. Las tres páginas

1. **Google.** Los de actividad administrativa no se pueden apagar: «you can't configure, exclude, or disable them». Los de acceso a datos vienen apagados, salvo en BigQuery, porque «can generate large volumes of data». Lo que se abre sin cuenta no genera registros: «don't generate audit logs». Y si una lectura falla por falta de permiso, el correo de quien pidió puede venir tapado, salvo que sea una cuenta de servicio.
2. **AWS, los campos.** `errorCode` aparece si el pedido devuelve un error. La nota avisa que algunos servicios ponen el error adentro de `responseElements`: una búsqueda que mira solo `errorCode` los daría por cumplidos. Con la consola, la dirección es la de quien la usa, no la del servidor de la página.
3. **AWS, el almacenamiento.** Figuran los pedidos rechazados por falta de permiso y también los de gente sin cuenta: «requests that are made by anonymous users». No figuran los que traen una credencial inválida.

## 2. La línea de tiempo

| Evento | Hora | Quién | Desde | Qué | Resultado | Campo |
| --- | --- | --- | --- | --- | --- | --- |
| r-01 | 12:38:20 | sesión `nahuel` | 203.0.113.24 | Deja el registro sin lecturas de archivos | hecho | `dataResources`, vacío |
| r-05 | 14:02:11 | `role/asistente-consultas` | 198.51.100.40 | Toma el rol `mantenimiento` | hecho | `roleArn` y `roleSessionName` |
| r-10 | 14:06:33 | sesión `asistente-consultas` | 198.51.100.40 | Pide abrir `prestamos/` a cualquiera | **rechazado** | `errorCode` |
| r-02 | 14:09:47 | sesión `asistente-consultas` | 198.51.100.40 | Apaga el bloqueo general | hecho | `PublicAccessBlockConfiguration` |
| r-06 | 14:11:20 | sesión `asistente-consultas` | 198.51.100.40 | Pone la misma política. **Queda público** | hecho | `bucketPolicy`, línea `ConsultaDePrestamos` |
| r-04 | 17:02:10 | sesión `nahuel` | 203.0.113.24 | Prende el bloqueo general. **Deja de ser público** | hecho | `PublicAccessBlockConfiguration` |
| r-14 | 17:06:45 | sesión `nahuel` | 203.0.113.24 | Saca la línea que sobraba | hecho | `bucketPolicy` |

Esas siete no pueden faltar. También sirven r-07 y r-17, donde Nahuel toma el rol, y r-08, a las 17:20:15, donde las lecturas se vuelven a anotar.

Estuvo público de las 14:11:20 a las 17:02:10. Son 2 horas, 50 minutos y 50 segundos. Hicieron falta **dos** cambios: apagar el bloqueo y poner la política. Si contaste también tomar el rol, son tres pedidos. A las 14:06:33 se probó con la política sola, y el `errorMessage` dice por qué no pasó: el bloqueo no deja poner políticas públicas.

El error más común es anotar las 14:06:33 como la hora en que se abrió: el `eventName` y la política son los mismos que a las 14:11:20. Cambia un campo. El otro es cerrar a las 17:06:45. Ahí se sacó la línea, y ya la tapaba el bloqueo.

## 3. La sesión

1 y 2. Sin el nombre de la sesión, el `arn` de r-06 termina en `mantenimiento/???`. Quedan **dos**: `copias` tomó el rol a las 13:58:40 y `asistente-consultas`, a las 14:02:11. Las dos sesiones seguían abiertas y salen por la misma dirección. A Nahuel lo descarta `eventTime`: su sesión de las 12:31:05 duraba una hora. `sourceIPAddress` apunta para el mismo lado: r-06 salió del servidor y no de la biblioteca. Sola no alcanza, porque Nahuel podría haber entrado al servidor. A `catalogo-web` lo descarta el `errorCode` de r-12: pidió el rol y no se lo dieron.

3. No. Con la sesión a la vista se sabe que fue el agente, porque r-05 muestra que él la tomó. Ningún campo dice quién le escribió, ni si alguien le escribió.

4. Hay más de una respuesta buena. Por ejemplo:

| Qué | Quién lo pone | Dónde se ve | Cómo se cuida |
| --- | --- | --- | --- |
| `sourceIdentity`, con la persona que hizo la consulta | El programa del agente, al tomar el rol | En `sessionContext`, en cada pedido de esa sesión | Limitar qué valores acepta el rol. El dato lo toma el programa de quien inició sesión en el chat, no de lo que la persona escribe |
| Una sesión por tarea, con el número de la consulta como nombre | El programa del agente | Al final del `arn` | Guardar aparte qué persona hizo cada consulta. Sin ese otro registro, el número no dice nada |

Un rol propio para el agente separa al agente de `copias`, y no dice quién le pidió algo. Es una buena medida para otra pregunta. **Nada de esto sirve para el 16 de marzo:** ese día no se anotó. Para eso habría que buscar en otro lado, como el historial de consultas del agente, si existe.

Y una pregunta que el registro deja abierta sin contestarla: si un agente que contesta consultas necesita poder tomar un rol que apaga el bloqueo general.

## 4. Las ocho afirmaciones

| | Veredicto | Evento y campo, o qué falta |
| --- | --- | --- |
| 1 | La muestra | r-06: `userIdentity.arn`, `eventName`, `requestParameters`, y no trae `errorCode` |
| 2 | La contradice | r-06: `sourceIPAddress` es `198.51.100.40`, la del servidor |
| 3 | **No se puede saber** | Las lecturas entre las 14:11:20 y las 17:02:10. No se anotaban desde las 12:38:20 |
| 4 | **No se puede saber** | Las consultas que recibió el asistente, y de quién |
| 5 | La contradice | r-10: `errorCode` dice `AccessDenied` |
| 6 | La muestra | r-01: `dataResources` vacío, el `arn`, y un `eventTime` anterior al de r-06 |
| 7 | **No se puede saber** | El motivo. Lo puede decir quien lo hizo, una nota o un pedido escrito |
| 8 | La muestra | r-11: `accountId` es `anonymous` y `errorCode`, `AccessDenied` |

- **La 3** es la que más cuesta. No es falsa: puede que nadie los haya bajado. Tampoco es probable ni improbable: no hay con qué decirlo. **Se puede escribir:** «El depósito estuvo público 2 horas y 50 minutos. En ese rato las lecturas no se anotaban, así que no sabemos si alguien bajó algo». Con datos de personas, esa frase obliga a seguir como si hubiera pasado.
- **La 4** puede sonar razonable. **Se puede escribir:** «Lo cambió la sesión del asistente; el registro no dice quién se lo pidió».
- **La 6 y la 7** hablan del mismo pedido. Que se hizo se ve; para qué, no. Tampoco se puede escribir que fue para ocultar algo.

**La comparación.** El pedido de las 09:15:40 figura porque a esa hora se anotaban las lecturas de ese depósito, y AWS anota también las de alguien sin cuenta. Desde las 12:38:20 ya no se anotaban, y volvieron a las 17:20:15. Si no se hubieran apagado, el registro mostraría si hubo descargas. Con un proveedor que hace lo que dice la página de Google, encenderlas no alcanza: lo que se abre sin cuenta no genera registro de auditoría.

## 5. Las dos búsquedas

El hueco 1:

```python
    return "errorCode" not in evento
```

El hueco 2:

```python
    nombres = ("PutBucketPolicy", "DeleteBucketPolicy")
    return [e for e in eventos if e["eventName"] in nombres and salio_bien(e)]
```

El hueco 3:

```python
    encontrados = []
    for e in eventos:
        if not salio_bien(e):
            continue
        if e["eventName"] in ("StopLogging", "DeleteTrail"):
            encontrados.append(e)
        elif e["eventName"] == "PutEventSelectors" and not archivos_elegidos(e):
            encontrados.append(e)
    return encontrados
```

Con eso, `python3 registro.py buscar red` da:

```text
cambios_de_politica: 3
  r-16  13:20:10  PutBucketPolicy             assumed-role/mantenimiento/nahuel
  r-06  14:11:20  PutBucketPolicy             assumed-role/mantenimiento/asistente-consultas
  r-14  17:06:45  PutBucketPolicy             assumed-role/mantenimiento/nahuel
registros_apagados: 1
  r-01  12:38:20  PutEventSelectors           assumed-role/mantenimiento/nahuel
```

```text
Las dos búsquedas (huecos 1 a 3)
bien   los 20 casos dan lo que tienen que dar
```

**Los casos.** Los que más sirven son los parecidos:

| Búsqueda | Aparece | No aparece |
| --- | --- | --- |
| `politica` | r-06 | r-10, el mismo pedido rechazado; r-15, que solo lee la política |
| `apagado` | r-01 | r-08, el mismo `eventName`, que enciende las lecturas; r-13, que solo mira |

Un `GetObject` también es un caso que no tiene que aparecer, y vale. Enseña menos, porque lo dejaría afuera casi cualquier búsqueda.

**Con `salio_bien` rota** se suma r-10, y el informe diría que la política cambió cuatro veces.

**Lo que las búsquedas no dicen.** De los tres cambios, el que abrió el depósito es r-06, y para saberlo hay que mirar adentro: una línea con `"Principal": "*"` y `Allow`. r-16 es de otro depósito y prohíbe borrar. Y falta r-02, que apagó el bloqueo: no es un cambio de política y también hizo falta. Quien vigile solo políticas ve la mitad. Tampoco buscan cambios en las listas de acceso, ni las otras maneras de recortar un registro, como dejar de anotar solo las lecturas o elegir menos depósitos.

## 6. Qué anotar y dónde

**El costo por mes:**

| Depósito | Lecturas en 30 días | Créditos |
| --- | --- | --- |
| `red-calafate-planillas` | 36.000 | 7,20 |
| `red-calafate-copias` | 9.000 | 1,80 |
| `red-calafate-catalogo` | 5.400.000 | 1.080 |

**Una elección que se sostiene:** planillas y copias, por 9 créditos. Las planillas tienen datos de personas, y las copias los tienen también. Con eso se contesta «¿quién abrió esto?». El catálogo solo ya pasa el tope, y son fichas de libros; queda sin respuesta quién leyó una ficha. Encender solo planillas entra en el tope, y deja sin mirar una copia de los mismos datos: vale si lo decís.

**Dónde guardarlo.** **B** y **D** impiden que Nahuel lo borre solo. **A** no: administra los dos depósitos. **C** tampoco: tiene el permiso de saltear la retención. Entre B y D se puede elegir cualquiera:

- **B:** Celia sí puede borrarlo. Si pierde el acceso, nadie lo lee. Hay que comprobar que los registros llegan.
- **D:** a los 90 días se puede borrar. Hasta entonces nadie puede, tampoco si se guardó algo por error, y se paga igual. La salida que AWS nombra es cerrar la cuenta entera.

Se pueden usar las dos juntas.

**El costo.** Los 9 créditos, una cuenta más para cuidar o 90 días sin poder borrar, y otra lista con nombres: la de quién abrió cada planilla. Hay que decidir quién la puede leer.

**Mañana** Nahuel puede apagar el registro con cualquiera de las cuatro. Lo guardado queda; lo que sigue, no se anota. El pedido de apagarlo sí puede figurar: por eso hace falta un aviso, con la búsqueda del hueco 3, que le llegue a Celia.

## 7. El museo

| | Veredicto | Evento y campo, o qué falta |
| --- | --- | --- |
| 1 | **No se puede saber** | Los dos programas tomaron el rol con el nombre de sesión `web` (m-04 y m-02), y salen por la misma dirección. Falta algo que los separe |
| 2 | La muestra | m-05: `sessionIssuer.userName` es `web`, y también está en el `arn` |
| 3 | La contradice | m-01: `errorCode` dice `AccessDenied` |
| 4 | **No se puede saber** | A las 11:05:00, `StopLogging` detuvo el registro (m-03). Falta lo que se pidió después |
| 5 | **No se puede saber** | La política que había antes. El registro muestra el cambio, no el estado anterior |

- **La 1** no se arregla mirando la sesión, como en la parte 3: el nombre está, y es el mismo para los dos. Que `entradas` haya tomado el rol último no la hace más cierta.
- **La 4** se parece a la 3 de las planillas: el silencio empieza justo cuando se deja de anotar.
- **La 5** es la más tentadora, porque hay un evento que lo abre. Pudo estar abierto desde antes con otra política. En el caso de la Red se sabía que estaba cerrado porque lo decía el caso, no el registro.
