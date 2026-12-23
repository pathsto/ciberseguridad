# Solución: un perfil para el programa de los informes

## Partes 1 y 2

- **Qué perfil se aplica** depende de la ruta del programa. No depende de la cuenta, aunque los permisos comunes siguen valiendo.
- **Los modos:** enforce aplica las reglas y anota los intentos; complain solo anota.
- **Usarlo de todas las formas:** el registro muestra lo que corrió. Lo que nadie hizo durante la prueba falta en el perfil.
- **Los nidos:** `cat` con tu cuenta falla porque la carpeta es de root y nadie más puede entrar. Con `sudo` anda: root es el dueño, y además saltea esos permisos.

Un primer perfil que sale de la nota tiene dos reglas: `/srv/anillado/planillas/*.csv r,` y `/srv/anillado/informes/resumen.txt w,`. El programa anda, porque en complain nada se frena.

## Parte 3

| Ruta | `denied_mask` | ¿Hace falta? | Regla |
| --- | --- | --- | --- |
| `/srv/anillado/planillas/` | `r` | Sí: el programa pide la lista de archivos | `/srv/anillado/planillas/ r,` |
| `/etc/anillado/especies.csv` | `r` | Sí: los nombres de las especies | `/etc/anillado/especies.csv r,` |
| `/srv/anillado/informes/resumen.txt.nuevo` | `c`, y después `r` | Sí: ahí arma el informe | `… rw,` |
| `/srv/anillado/nidos/ubicaciones.csv` | `r` | No | Ninguna |

- **Diez renglones, tres por cada archivo leído.** No se puede asegurar que estén todos: diez es justo el máximo que el kernel escribe de una vez. Y faltaba uno. En la segunda vuelta aparece `rename_src`, que en la primera se perdió.
- **Los nidos** se leen en `mirar_nidos`. El comentario dice que quedó de una versión anterior, y el informe no usa ese dato: solo se muestra cuántas ubicaciones leyó.
- **Donde escribir no alcanza:** `resumen.txt.nuevo`. Al terminar, `os.replace` le cambia el nombre a `resumen.txt`. Para eso AppArmor pide también leer el archivo de origen.
- **La sonda en complain** da `sí` en las doce. El perfil no protege de nada todavía.

Si agregaste `rw` de una vez, llegaste en dos vueltas. También vale.

## Parte 4

Un perfil que alcanza:

```text
abi <abi/4.0>,
include <tunables/global>

profile anillado-resumen /opt/anillado/resumen.py {
  include <abstractions/base>
  include <abstractions/python>

  /opt/anillado/resumen.py r,
  /srv/anillado/planillas/ r,
  /srv/anillado/planillas/*.csv r,
  /etc/anillado/especies.csv r,
  /srv/anillado/informes/resumen.txt.nuevo rw,
  /srv/anillado/informes/resumen.txt w,
}
```

Hay otras formas válidas. Por ejemplo, `/srv/anillado/informes/resumen.txt* rw,` en lugar de las dos últimas, o sumar `deny /srv/anillado/nidos/** r,`. Con esa última, el intento deja de aparecer en el registro: es más silencioso, y también te enterás menos.

- **El programa no se corta:** `mirar_nidos` atrapa el error. Muestra `nidos: no se pudo leer (Permission denied)` y el informe sale igual.
- **La comparación:** las dos órdenes corren como root y el archivo es el mismo. Cambia el programa. `cat` no tiene este perfil.
- **`/etc/shadow` y la red** fallan porque nadie los permitió. No hubo que pensar en ellos.
- **`leer-usr-lib`** sale de `abstractions/base`, que deja leer las bibliotecas de `/usr/lib`. Una abstracción también es permiso: conviene abrirla y mirar qué trae.
- **Con el `chmod`** el programa sigue sin leer los nidos. El dueño ya deja; el perfil, no. En cambio, ahora los puede leer cualquier cuenta con otro programa: por eso había que volver atrás.

**Qué demuestra `check.sh`:** que el perfil está cargado en enforce, que el informe sale y que esas pruebas fallan. **Qué no:** que el perfil alcance para lo que el programa haga otro día, ni que sea el más chico posible.

## Parte 5

| Comando | ¿Lee los nidos? |
| --- | --- |
| `resumen.py` | No |
| `atajo.py` | No |
| `copia.py` | **Sí** |
| `python3 -I resumen.py` | **Sí** |

- **La copia:** el perfil está atado a `/opt/anillado/resumen.py`, y se ejecutó `/opt/anillado/copia.py`. El contenido es igual, pero el kernel compara la ruta. El enlace, en cambio, lleva al archivo original, y esa es la ruta que cuenta.
- **Lo que tienen en común:** en las dos se ejecutó un archivo que ningún perfil nombra. En la última, `python3`.
- **`/opt/anillado/*.py`** alcanza a las copias de esa carpeta. Habría que cambiar también la regla que deja leer el programa. Una copia en `/tmp` queda afuera igual. Pero quien puede hacerla y correrla como root ya es root sin perfil: no necesita la copia. El programa confinado no puede, porque no tiene permiso para escribirla ni para ejecutarla.
- **En `cron`** tiene que ir la ruta: `/opt/anillado/resumen.py`, no `python3 /opt/anillado/resumen.py`.

## Parte 6

**Quién frenó:** `muelle.png`, el perfil. `prestado.tif`, el dueño. `donantes.csv`, el perfil.

1. **Falso.** `prestado.tif` no tiene renglón, y el perfil lo permite con `*.tif`. En B es `rw-------` de Delia, y el programa corre como `mapoteca`. El mismo mensaje sirve para los dos frenos.
2. **Falso.** No arregla `prestado.tif`, porque el perfil no da permisos. Y abre de más: deja leer `donantes.csv` y saca el freno del perfil para escribir en los originales.
3. **Correcto.** `*` no pasa de una barra, así que `miniaturas/*.png` no alcanza a `siglo-xix/muelle.png`. La carpeta es de `mapoteca`: el dueño ya permite.
4. **No se sostiene.** El registro dice que el programa quiso leerlo, no que le haga falta. Hacer miniaturas de mapas no necesita una lista de donantes. Hay que averiguar para qué lo abre.
5. **Falso, con dos partes ciertas.** Podría leer `prestado.tif`, y el perfil la seguiría limitando, porque va con el programa. Pero `miniaturas` es de la cuenta `mapoteca` y nadie más puede escribir ahí: no saldría ninguna.

**Qué cambiar:** la regla para `siglo-xix`. También sirve `/srv/mapoteca/miniaturas/*/*.png w,` si va a haber más épocas. A Delia le preguntaría si quiere que se digitalice; si dice que sí, que le dé lectura a la cuenta `mapoteca`. No agregaría `donantes.csv`.

**Las pruebas:** correr el programa con un mapa de esa época, y que aparezca `muelle.png`. Después, que siga sin poder leer `donantes.csv`, con su renglón `DENIED`.

**Qué no se sabe:** para qué abre `donantes.csv`; si hubo otras fallas que esa noche no llegaron al registro; si hay más carpetas o tareas que anoche no corrieron.

Corrimos este caso en el laboratorio: con la regla del punto 3 se crea `muelle.png`, y las otras dos fallas siguen. Con la cuenta de Delia no se crea ninguna miniatura y `donantes.csv` deja el mismo renglón.
