# Una resolución de referencia

Las salidas son del laboratorio, corrido por su `probar.sh` en Debian 13 el 23 de diciembre de 2026. Si la tuya dice otra cosa, vale la tuya: anotala y buscá la causa. Las versiones y las fechas cambian con cada actualización.

## 1. Las lecturas

- El archivo firmado es `InRelease`. Trae los hashes de las listas `Packages`.
- El manual dice que los paquetes binarios no suelen ir firmados: su integridad se comprueba con hashes que salen de una fuente de confianza.
- En Debian 13 las claves están en `/usr/share/keyrings/`, y ahí está el archivo que usa la parte 2. El paquete `debian-archive-keyring` también deja copias en `/etc/apt/trusted.gpg.d/`, la carpeta que muestra el manual.
- Debian toca la versión vieja para cambiar lo menos posible. Las dos maneras de saber si la tuya es segura son mirar su registro de cambios (*changelog*) y comparar su número exacto con el del aviso de Debian.

## 2. De dónde viene

| Archivo | ¿Verifica? | Por qué |
| --- | --- | --- |
| `InRelease` | Sí, salida 0 | El texto firmado es el que firmó Debian |
| `alterado` | No, salida 1 | Cambió una letra adentro de lo firmado |
| `agregado` | Sí, salida 0 | La línea nueva quedó afuera: la firma no habla de ella |

**La sorpresa del punto 7.** `firmado-2` existe y dice `Label: Debiam…`: `sqv` lo escribió igual, aunque la firma falló. No alcanza con que el archivo exista: primero se mira el código de salida. `firmado-3` dice solo el `Label` verdadero, porque lo de afuera no pasa a la salida.

**La cadena.** El hash de `Packages` tiene que estar en `firmado`, y el del `.deb`, en la lista. El `grep` usa `firmado`, que ya pasó la comprobación. El `apt-cache show` lee la lista `Packages`, y se puede confiar en ella después de que su hash coincide. Es la cadena de la versión candidata: si no actualizaste, puede no ser la que tenés instalada.

**Lo que esto no demuestra:** que `sudo` no tenga fallos, ni que los archivos instalados sigan iguales a los del paquete. `apt-cache policy` dice quién ofrece esa versión, no de dónde salió cada archivo de tu disco.

## 3. Si trae el arreglo

**Paquete y fuente.** En `login` no sirve: el paquete dice `1:4.16.0-2+really2.41.5…` y la fuente es `util-linux 2.41.5…`. En `sqv` se diferencian en un `+b2`, que Debian agrega cuando vuelve a compilar sin cambiar la fuente, y además la fuente tiene otro nombre. En `sudo` son iguales.

| Equipo | CVE-2025-32463 | CVE-2026-155918 | CVE-2026-96512 |
| --- | --- | --- | --- |
| A | No: `(unstable)`, `1.9.16p2-3` | **Sí**: `trixie`, u5 es anterior a u8 | No: `trixie`, es la misma u5 |
| B | No: `(unstable)`, `1.9.16p2-3` | No: `trixie`, u9 es posterior a u8 | No: `trixie`, u9 es posterior a u5 |
| C | No: `(unstable)`, `1.9.17p2-13` es posterior | **Sí**: `(unstable)`, sin arreglo | No: `(unstable)`, 13 es posterior a 9 |
| D | No: `bookworm`, no le toca | **Sí**: `(unstable)`, sin arreglo | **Sí**: `(unstable)`, la 1.9.13 es anterior |

- La descripción de CVE-2025-32463 dice «antes de la 1.9.17p1». Mirando solo eso, A, B y D parecerían afectados.
- C tiene el número más alto y uno de los fallos sin arreglo. B tiene un número más bajo y no tiene ninguno de los tres.
- El equipo A con CVE-2026-155918: «¿la u5 es menor que la u8?». Salida 0: sí, le falta.

**Tu máquina.** Una conclusión completa dice versión, fila y fecha: «Mi `sudo` es `1.9.16p2-3+deb13u9`. La fila de `trixie`, mirada el 23 de diciembre, dice `…u8`. La mía es posterior: ese fallo no la alcanza». «Está actualizado» no alcanza.

**`xz-utils`.** Ninguno de los dos la alcanza. Con CVE-2026-34743 vale la fila de `trixie`: `deb13u2` es posterior a `deb13u1`, aunque el proyecto lo haya corregido en la 5.8.3. Con CVE-2024-3094 vale `(unstable)`, y `5.8.1` es posterior a `5.6.1`. `5.6.1+really5.4.5` es la versión 5.4.5 con un número más alto: Debian volvió atrás, y el número tenía que subir para que las máquinas la tomaran como una actualización.

**Lo que esto no demuestra:** que no haya otros fallos. Miraste los que elegiste, ese día.

## 4. Los ocho casos

Para los de la ronda 8, que son las salidas F:

| Caso | Fila | Comparación | ¿Lo alcanza? |
| --- | --- | --- | --- |
| 1 `zumbido` | `(unstable)` | `13.4-1` es anterior a `1:4.0-2`: pesa más la época | Sí |
| 2 `melario` | `trixie` | u9 es anterior a u10 | Sí |
| 3 `propoleo` | `(unstable)`, porque el equipo es `forky` | Sin arreglo | Sí |
| 4 `colmenar` | `trixie` | Es la misma versión | No |
| 5 `ahumador` | `trixie` | Es la misma versión. Con la fila de `(unstable)` daría al revés, por la virgulilla | No |
| 6 `panalsync` | `trixie` | Es la misma versión, aunque el aviso hable de la 2.5.0 | No |
| 7 `piquera` | `bookworm` | `(not affected)`: no hay nada que comparar | No |
| 8 `trashumar` | `(unstable)` | Se compara la fuente: `2.14.5-1` es anterior a `2.14.5-2` | Sí |

Si tu ronda es otra, el orden y los números cambian. Las reglas son estas mismas.

## 5. Si es lo que corre

- **Antes:** `exe` muestra la ruta y los dos hashes son iguales.
- **Después del `mv`:** `exe` termina en `(deleted)` y los hashes son distintos. El de `/proc/$pid/exe` es el de la versión que está atendiendo: la vieja.
- **Después de reiniciar:** los hashes vuelven a ser iguales, `(deleted)` no está y el PID es otro.
- **Con la biblioteca:** `exe` no dice `(deleted)`, y `maps` sí. Mirar solo el programa habría dado «todo bien».

**Las salidas E.** Siguen en uso `/usr/bin/sleep` y `libc.so.6`, los dos de antes. `apt` terminó sin errores y no tenía cómo cambiar un proceso que ya corría. Si fuera un servicio, habría que reiniciarlo con `sudo systemctl restart` y volver a mirar.

**Lo que esto no demuestra:** que la versión nueva tenga el arreglo. Eso lo contesta la parte 3.

**Las tres respuestas,** con lo que se vio en Debian 13:

| Pregunta | Respuesta | Evidencia |
| --- | --- | --- |
| ¿De dónde viene `sudo`? | De la rama de seguridad de Debian | La firma del índice da salida 0 y coinciden los hashes de `Packages` y del `.deb` |
| ¿Trae el arreglo de CVE-2026-155918? | Sí | La fuente es `…deb13u9` y la fila de `trixie` dice `…deb13u8` |
| ¿Lo que corre es lo nuevo? | En la `balanza`, solo después de reiniciarla | `exe` y `maps` sin `(deleted)`, y el mismo hash que el archivo |

La tercera se contesta por proceso. `sudo` no queda andando: cada vez que lo usás arranca el instalado.

## 6. Las reservas del aeroclub

| Punto | Dictamen | Constancia |
| --- | --- | --- |
| 1 | **Equivocado** | A y B: vale la fila de `trixie`, y la instalada es esa misma versión |
| 2 | **Equivocado** | C y D: carga la biblioteca al arrancar, y arrancó dos días antes de que cambiara. `exe` habla del programa, y el que cambió es otro archivo |
| 3 | **Correcto** | B, C y E: arrancó después de que terminó la actualización y no tiene archivos reemplazados en uso |
| 4 | **Sin sustento** | Ninguna constancia mira pedidos ni accesos |
| 5 | **Equivocado** | E y F: `meteo` ya usa la nueva y la máquina no se reinició |

**Las tres respuestas para `reservas`.** De dónde viene: falta evidencia. Ninguna constancia dice qué repositorio ofreció esa versión; lo diría `apt-cache policy` con el nombre del paquete. Si trae el arreglo: sí, la versión instalada. Si es lo que corre: no.

**Qué hacer.** `sudo systemctl restart reservas`, avisando antes, porque se corta un momento. Después espero un PID nuevo, y que `sudo grep '(deleted)' /proc/PID/maps` no muestre `libplaneo`.

**Qué no se puede saber.** Si alguien aprovechó el fallo entre que salió y ahora. Tampoco qué mostraba el `maps` de `reservas`: que use la vieja sale de los horarios. Conviene guardar esa salida **antes** de reiniciar, porque después se pierde.

**Dónde es fácil equivocarse.** En el punto 2, por buscar solo la palabra `(deleted)` en `exe`. Y en el 5, porque reiniciar la máquina también lo arreglaría: funciona, y no hace falta.
