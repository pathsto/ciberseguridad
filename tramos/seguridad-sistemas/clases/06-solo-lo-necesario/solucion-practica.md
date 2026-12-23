# Solución de referencia: el servicio de turnos, línea por línea

Compará criterios, no palabras. Las salidas son de una corrida en Debian 13; en tu máquina pueden cambiar los números de proceso, las fechas y los servicios del sistema.

## 1. Leer y preparar

- **`DynamicUser=`** trae `ProtectSystem=strict`, `ProtectHome=read-only`, `PrivateTmp=`, `NoNewPrivileges=`, `RestrictSUIDSGID=` y `RemoveIPC=`. No todas se pueden apagar.
- **`ProtectSystem=strict`** deja afuera `/dev`, `/proc` y `/sys`. Se exceptúan otras carpetas con `ReadWritePaths=`, y quedan exceptuadas las de `StateDirectory=`, `LogsDirectory=` y parecidas.
- **El guion** hace que la ruta se ignore si no existe.
- **Se combinan** con un techo sin `CAP_SYS_ADMIN` o con un filtro que impida montar, porque un proceso con ese poder puede deshacerlas desde adentro.

## 2. ¿Hace falta?

- La unidad dice qué es, y el registro no muestra ningún pedido. Nada lo pide, salvo el arranque del equipo. Decide `servicios.csv`: la impresora se devolvió y nadie responde por él. Los otros tres datos no contradicen eso, y solos no alcanzaban.

| Después de | `is-active` | `is-enabled` |
| --- | --- | --- |
| `stop` | `inactive`: no | `enabled`: sí |
| `start` y `disable` | `active`: sí | `disabled`: no |
| `disable --now` | `inactive`: no | `disabled`: no |

- Deja de aparecer el 8631. Se deshace con `sudo systemctl enable --now etiquetas`.
- **Qué no demuestra:** que nadie lo vaya a reclamar, ni que otra unidad no lo pueda arrancar.

## 3. Qué puede hoy `turnos`

- **Necesita** leer `/srv/vivero-quintral/planillas`, escribir en `/var/lib/turnos` y abrir el puerto 80 de `127.0.0.1`.
- **Puede las seis** que no necesita. `turnos.py` no hace ninguna: la sonda muestra hasta dónde llegaría otro programa corrido con la misma unidad. Es lo que alcanzaría una falla que dejara manejarlo.

## 4 y 5. Un cambio por vez

| Paso | Línea | ¿Contesta? | Qué cambió en la sonda |
| --- | --- | --- | --- |
| 1 | `User=turnos` | No corre | La cuenta; ninguna capability en uso; `leer-shadow` y `escribir-etc` pasan a `no`. También `escribir-estado` y `puerto-bajo`, que sí necesita |
| 2 | `AmbientCapabilities=` | Con un 500 | `puerto-bajo` vuelve a `sí`, con una sola capability en uso |
| 3 | `StateDirectory=turnos` | Sí | `escribir-estado` vuelve a `sí` |
| 4 | `CapabilityBoundingSet=` | Sí | El techo baja a una |
| 5 | `NoNewPrivileges=yes` | Sí | `subir-a-root` pasa a `no` |
| 6 | `ProtectSystem=strict` | Sí | `escribir-comun` pasa a `no`; `escribir-etc` cambia de motivo |
| 7 | `PrivateTmp=yes` | Sí | `ver-tmp-ajeno` pasa a `no` |
| 8 | `InaccessiblePaths=` | Sí | `leer-pagos` pasa a `no` |
| 9 | `ProtectHome=yes` | Sí | `ver-home` pasa a `no` |

- **Pasos 1 y 2.** `restart` no avisó. El registro dice que no pudo abrir el puerto 80. El otro motivo, la carpeta, aparece recién en el paso 2: antes el programa no llegaba hasta ahí. Un 500 es una respuesta: el servicio corre y no puede hacer su trabajo.
- **Paso 3.** `consultas.txt`, que era de root, pasó a `turnos`: systemd entregó la carpeta con lo que tenía adentro.
- **Paso 4.** El techo solo no frena `subir-a-root`: un programa con setuid todavía cambia la cuenta a root, aunque con una sola capability. Y ser root alcanza para los archivos que son de root. Por eso hace falta el paso 5.
- **Paso 6.** `leer-pagos` y `leer-passwd` siguen en `sí`: el solo lectura no frena leer. `escribir-etc` ya daba `no` por los permisos y ahora lo frena antes el solo lectura.
- **Lo que todavía lee.** `/etc/passwd`, y cualquier archivo de `/etc` con `r` en el último grupo de permisos: por ejemplo `/etc/hostname` y `/etc/debian_version`. También puede escribir en `/dev/shm`, que el solo lectura deja afuera.
- **La trampa del guion.** Sin guion, el servicio no arranca: `status=226/NAMESPACE`. Con guion, arranca, contesta y `pagos` sigue a la vista.
- **`pagos`.** Corregir los permisos la cierra para todas las cuentas que no la usan. Tu línea la cierra para un servicio, aunque mañana alguien la vuelva a abrir. No se reemplazan.

## 6. Qué falta

- **Una razonable:** `ProtectHome=yes`. Vale otra si `turnos` puede trabajar con ella y dijiste cómo la probarías. `PrivateNetwork=yes`, por ejemplo, no: lo dejaría sin quien le haga pedidos.
- **El mismo puntaje:** una de las dos unidades escribe en `comun` y la otra no. El puntaje no vio la diferencia. Tampoco se movió en el paso 8: 6.2 antes y después de tapar `pagos`. Sirve para encontrar qué falta y no para dar por terminado.
- **La unidad final:**

```ini
[Unit]
Description=Turnos de riego de Vivero Quintral

[Service]
User=turnos
AmbientCapabilities=CAP_NET_BIND_SERVICE
StateDirectory=turnos
CapabilityBoundingSet=CAP_NET_BIND_SERVICE
NoNewPrivileges=yes
ProtectSystem=strict
PrivateTmp=yes
InaccessiblePaths=/srv/vivero-quintral/pagos
ProtectHome=yes
ExecStart=/usr/bin/python3 /opt/vivero-quintral/turnos.py

[Install]
WantedBy=multi-user.target
```

Otra unidad vale si pasa las mismas pruebas. Con `DynamicUser=yes`, por ejemplo, varias de estas líneas ya vienen puestas.

## 7. La estación de mareas

1. **Dejan de andar tres cosas.** Leer las lecturas, por `ProtectHome=yes`: están en `/home`. Leer el viento, por `PrivateTmp=yes`: el otro programa lo deja en el `/tmp` de todos. Escribir los informes, por `ProtectSystem=strict`: nadie exceptuó `/srv/mareas/informes`.
2. **Un permiso que no hace falta:** `AmbientCapabilities=`, porque 8080 no es menor que 1024. El techo puede quedar vacío. **Una línea que no protege:** `InaccessiblePaths=-/srv/mareas/contrato`. La carpeta se llama `contratos`, y el guion escondió el error.
3. Una unidad posible:

```ini
[Service]
User=mareas
CapabilityBoundingSet=
NoNewPrivileges=yes
ProtectSystem=strict
ReadWritePaths=/srv/mareas/informes
ProtectHome=tmpfs
BindReadOnlyPaths=/home/estacion/lecturas
InaccessiblePaths=/srv/mareas/contratos
ExecStart=/usr/bin/python3 /opt/mareas.py
```

   `ProtectHome=tmpfs` tapa `/home` con una carpeta vacía, y `BindReadOnlyPaths=` deja ver una sola adentro. También vale `ProtectHome=read-only`, que deja a la vista lo demás de `/home` que se pueda leer, o mudar las lecturas a `/srv`. Para el viento, esta unidad saca `PrivateTmp=` y deja abierto el `/tmp` de todos. Es mejor que el otro programa lo entregue en una carpeta propia para eso: ahí `PrivateTmp=yes` puede volver.
4. De un lado: contesta en el 8080, usa las lecturas y el viento de hoy, y aparece el informe. Del otro, con una sonda: no lee `contratos`, no escribe en las lecturas ni en `/etc`, y no llega a root.
5. Cada servicio necesita otra cosa. Lo que a `turnos` le sobraba, `mareas` lo usa, y se rompió. Lo que a `turnos` le hacía falta, a `mareas` le sobra, y nadie lo nota porque no rompe nada. La unidad sale de la lista de lo que necesita, no de otra unidad.

La unidad copiada y la corregida se probaron en Debian 13 con un programa que intenta las cinco cosas: la copiada pudo abrir el puerto y leer `contratos`, y falló en las otras tres; la corregida pudo las cuatro que necesita y no leyó `contratos`.
