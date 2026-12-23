# Solución: la clave de turnos, de un lugar a otro

Es una resolución de referencia. La tuya puede tener otras palabras y otro orden.

## 1. Las dos lecturas

- El entorno se hereda por los procesos que el programa arranca. Además tiene un límite de tamaño y problemas con datos binarios. Alcanza con dos.
- El servicio recibe la credencial al arrancar, y no cambia mientras corre.
- `SetCredential=` escribe el valor en la unidad: sirve para datos que no son secretos, como un certificado o una clave pública. Para una clave privada, no.
- Las cinco etapas de OWASP: **crear**, quien emite (`emisor.py`); **distribuir**, una persona guarda el archivo y systemd lo entrega; **rotar**, una persona o un script; **retirar**, quien emite; **vencer**, quien acepta la clave. En el vivero la última falta: `k1` y `k2` no vencen nunca.

## 2. Dónde se ve

`turnos.py` toma la clave de `--clave`, si no, de `TURNOS_CLAVE`, y si no, de la credencial. `--detalle` escribe cada pedido en el registro, con la clave.

Con la clave en los argumentos:

| Lugar | ¿La ve `visita`? | ¿La ve `soporte`? | Por qué |
| --- | --- | --- | --- |
| Argumentos del proceso | sí | sí | `ps` los muestra a cualquier cuenta |
| Entorno del proceso | no | no | Acá no estaba, y tampoco lo pueden leer |
| Archivo de la unidad | sí | sí | Lo lee cualquiera |
| Lo que contesta systemd | sí | sí | `ExecStart` es parte de la configuración |
| Registro de `turnos` | no | sí | `soporte` está en `systemd-journal` |
| Historial de Git | sí | sí | El repositorio lo lee cualquiera |

En Git, la clave está en el primer commit. En el segundo se sacó, y `log -p -S viv_` muestra los dos: el que la agregó y el que la quitó. El archivo de hoy está limpio.

**Al entorno.** Cambian dos renglones: `argumentos` pasa a `no` en las cuatro columnas, y `entorno` muestra `k1` a `turnos` y a root. Para `visita` no mejoró: la sigue encontrando en la unidad y en lo que contesta systemd. Se cerró una puerta de tres.

**Con `chmod 600`** cambia `unidad`, que queda solo para root. `systemd` no cambia: ya leyó el archivo y se lo cuenta a cualquiera.

## 3. La entrega

Los permisos van antes porque, si el archivo se creara abierto, habría un momento en que cualquiera lo lee. Y con `echo`, la clave quedaría en el historial de comandos de tu cuenta.

```ini
[Service]
User=turnos
AmbientCapabilities=CAP_NET_BIND_SERVICE
CapabilityBoundingSet=CAP_NET_BIND_SERVICE
NoNewPrivileges=yes
ProtectSystem=strict
PrivateTmp=yes
StateDirectory=turnos
LoadCredential=clave-humedad:/etc/turnos/clave-humedad
ExecStart=/usr/bin/python3 /opt/vivero-quintral/turnos.py
```

`--detalle` se saca: con esa opción, la clave que siga también termina en el registro. `check.sh` acepta otras formas de entregarla, como `LoadCredentialEncrypted=`.

La tabla nueva: en argumentos, entorno, unidad y systemd, `no` para todos. El archivo lo lee root. La copia, `turnos` y root. `visita` no puede abrir ninguno de los dos. En la unidad lee el nombre y la ruta, y con eso no abre nada.

Queda `k1` en el registro, para `soporte`, y en el historial de Git, para cualquiera. Ningún cambio en la unidad puede sacarla de ahí: son copias viejas. La otra copia es `trabajo/turnos.service`, y quizás lo que guarde tu editor.

## 4. La rotación

- Recién emitida `k2`, las dos dan 200: valen las dos.
- Con el archivo cambiado y sin reiniciar, `humedad` anota `k1`. Después de reiniciar, `k2`.
- **Las dos pruebas:** la vieja da 401 y `turnos` contesta 200.
- Si se retira `k1` antes de reiniciar, `turnos` contesta 502 y no muestra la humedad. Poner el archivo nuevo no lo arregla: hay que reiniciarlo.

## 5. Qué arregló cada cosa

| Lugar | Antes: ¿quién la veía sin deber? | Después |
| --- | --- | --- |
| Argumentos | `k1`: `visita` y `soporte` | nadie |
| Entorno | nadie | nadie |
| Unidad | `k1`: `visita` y `soporte` | nadie |
| systemd | `k1`: `visita` y `soporte` | nadie |
| Registro | `k1`: `soporte` | `k1`, retirada |
| Historial | `k1`: `visita` y `soporte` | `k1`, retirada |
| Archivo | no existía | nadie: `k2` la lee root |
| Credencial | no existía | nadie: `k2` la leen `turnos` y root |

**Por qué borrarla no alcanzaba:** quedaban copias que nadie controla, y no hay forma de saber quién las leyó. Al retirarla, todas dejaron de servir a la vez, también las que no se encontraron.

Con `--detalle` puesto, `k2` habría quedado en el registro en el primer pedido y habría que rotar otra vez.

`bash check.sh archivo` lee la unidad. No puede comprobar los permisos del archivo de la clave, si el servicio anda, ni si la vieja se rechaza.

## 6. La boya

1. **Quién puede tenerla:** root, `tablero` y `alarma`; `emitir-radio`, que la hereda del entorno; las tres personas del correo y quien lo mandó; quien pueda leer esas casillas o sus copias. Si `alarma` anota su entorno, también quien lea el registro.
2. El registro anota el nombre de la clave, y los dos servicios usan `k7`. Un pedido ajeno se vería igual que uno de `tablero` o de `alarma`. No demuestra que nadie la usó.
3. **Superponer, y poco.** Con `k7` solo se lee el viento: un mal uso hace poco daño. Un corte de `alarma` hoy, con veleros en el agua, puede lastimar a alguien. Orden:
   - emitir `k8` para `tablero` y `k9` para `alarma`, guardadas en archivos distintos, de root;
   - pasar `tablero`, que importa menos, reiniciar y ver `k8` en el registro de la boya;
   - pasar `alarma`: cambiar su archivo, reiniciar, ver `k9` y probar que avisa por radio;
   - cuando ninguno de los dos use `k7`, retirarla. Hoy mismo, no el lunes.
4. **Pruebas:** un pedido con `k7` se rechaza; `tablero` muestra el viento con `k8`; `alarma` lo recibe con `k9` y el aviso sale. Son tres, porque hay dos servicios.
5. **Con calma:** pasar `alarma` a `LoadCredential=`, así `emitir-radio` deja de recibir la clave; borrar el correo de las casillas; acordar que una clave no se manda por correo. Una clave por servicio ya quedó hecha.
6. Si con `k7` se pudiera cambiar lo que dice la boya, o si no hubiera nadie en el agua, convendría retirarla ya.

También vale empezar con una sola clave nueva para los dos, si después se separan: es más corto hoy. Lo que no vale es retirar `k7` con `alarma` todavía usándola, ni dejarla vigente «por las dudas». También vale esperar a que vuelvan los veleros para reiniciar `alarma`, si queda una hora fijada para hoy. Si lo hacés antes, que alguien mire el viento y tenga la radio a mano mientras reinicia. Si después de pasar los dos el registro todavía muestra `k7`, la está usando alguien más: retirala ya.

## Los casos de las lecturas

**El terrario.** La clave se ve por la unidad y por lo que contesta systemd. Cambia la línea `SetCredential=`, y queda `LoadCredential=clave-sensor:/etc/terrario/clave-sensor`. El archivo es de root, con permisos `-rw-------`. Hay que mirar qué hace `--registrar-todo`, porque puede anotar la clave. Como ya estuvo a la vista, además hay que rotarla.

**La boletería.** No se espera al lunes: con esa clave se cobra, y el repositorio es público. El plan, además, se olvida del segundo servicio. Hoy mismo: emitir otra, pasar la página y el resumen, comprobar los dos y retirar la vieja. Si hay cobros raros o el cambio se demora, retirarla ya y vender de otra forma. Pruebas: la vieja se rechaza, la página cobra y el resumen sale. También se revisan los cobros hechos. Vale otro orden si explicás qué daño evita.
