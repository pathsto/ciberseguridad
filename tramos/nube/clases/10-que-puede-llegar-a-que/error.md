# El informe del club

Caso ficticio. Un club de bochas le pidió a un asistente que explicara su red de la nube a partir del archivo. El informe está escrito para esta clase: es ordenado y suena seguro. **Tres de las ocho afirmaciones están equivocadas.** Acá «equivocada» quiere decir una de dos cosas: el archivo la contradice, o da por comprobado algo que el archivo no muestra.

| Máquina | Dirección | Pública | Subred | Identidad |
| --- | --- | --- | --- | --- |
| `turnos` | 10.40.1.10 | 198.51.100.70 | `frente` | `turnos` |
| `camaras` | 10.40.1.20 | 198.51.100.71 | `frente` | `camaras` |
| `socios` | 10.40.2.10 | no tiene | `fondo` | `socios` |

**Rutas:** las dos subredes llegan a `10.40.0.0/16`. Solo `frente` tiene ruta a `0.0.0.0/0`, que es internet.

| Regla | Sentido | Prioridad | Acción | Se aplica a | Otra punta | Puertos |
| --- | --- | --- | --- | --- | --- | --- |
| k-1 | entrada | 1000 | permitir | identidad `turnos` | `0.0.0.0/0` | 443 |
| k-2 | entrada | 1000 | permitir | identidad `socios` | identidad `turnos` | 5432 |
| k-3 | entrada | 600 | rechazar | todas | `192.0.2.0/24` | todos |
| k-4 | entrada | 800 | rechazar | identidad `camaras` | `0.0.0.0/0` | 8000 |
| k-5 | entrada | 1000 | permitir | identidad `camaras` | `203.0.113.90/32`, la sede | 8000 |
| k-6 | salida | 900 | rechazar | identidad `camaras` | `0.0.0.0/0` | todos |

Decide el número más chico, y en un empate, la que rechaza. Por defecto se rechaza la entrada y se permite la salida. Cada noche, `turnos` guarda una copia de la lista de socios en un depósito del proveedor. Es todo lo que recibió el asistente.

> **Informe**
>
> 1. Hoy, desde la sede no se llega a `camaras:8000`, aunque k-5 la nombre.
> 2. Alguien en `203.0.113.50` puede abrir `turnos:443`.
> 3. Alguien en `192.0.2.15` no puede abrir `turnos:443`, aunque k-1 permita a cualquiera.
> 4. A `socios:5432` lo separa de internet solo la dirección: con una pública, llegaría cualquiera.
> 5. Si k-5 pasa a prioridad 700, la sede sigue sin ver las cámaras: k-6 no las deja contestar.
> 6. La copia de la lista está fuera del alcance de internet, igual que `socios`.
> 7. Hoy, desde internet no se abre una conexión con `socios:5432`.
> 8. Una máquina nueva en `frente`, con la identidad `turnos`, llegaría a `socios:5432` sin tocar ninguna regla.

Para cada afirmación que marques, escribí **el dato que la refuta, o el que falta**, **por qué**, y **cómo la escribirías bien**. Para las otras, qué dato las sostiene.

Decidí primero en papel. Después buscá **la prueba mínima** de cada error. Cuando el archivo alcanza, es una sola conexión de tu programa. Por ejemplo, para la 2:

```sh
python3 redes.py probar club 203.0.113.50 turnos 443
```

Al final podés agregar `--prioridad REGLA=NUMERO` o `--publica MAQUINA=DIRECCION`, para ver qué pasaría con ese cambio. Uno de los tres errores no se puede probar con el programa: escribí por qué.
