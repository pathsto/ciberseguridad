# Solución: la hoja para leer los registros

Las equivocadas son la **3**, la **6** y la **7**.

## Las tres equivocadas

**3. `success=yes` dice que se abrió, no que cambió.** **Qué la refuta:** el hecho `abrio` de la práctica. Tiene la misma clave y `success=yes`, y la última modificación es anterior. **Prueba mínima:** anotar `stat -c '%y'` de la planilla, correr como maia `sudo tee -a /srv/fundicion/aleaciones.txt < /dev/null`, y volver a mirar: hay un evento nuevo y la hora es la misma. **Qué hacía falta:** leer qué mira `perm`. Un cambio de permisos con `chmod` también da `success=yes` y tampoco toca el contenido.

**6. Sin auid quiere decir sin sesión.** **Qué la refuta:** el servicio de la primera lectura abrió la planilla con `auid=unset` y `ppid=1`, y nadie había tocado nada. **Prueba mínima:** `cat /proc/1/loginuid` muestra 4294967295, que es `unset`, y todo lo que systemd arranca por su cuenta parte de ahí. **Qué hacía falta:** preguntar de dónde nació el proceso antes de sospechar. Puede haber un engaño detrás de un servicio, y el lugar para buscarlo es su configuración.

**7. El auid nombra una cuenta.** **Qué la refuta:** tu propia práctica. Entraste con la contraseña de maia, los registros dicen `auid=maia` y vos no sos Maia. **Prueba mínima:** el `LOGIN` de esa sesión. Muestra que alguien pasó la comprobación de la contraseña, nada más. **Qué hacía falta:** separar la cuenta de la persona. Para acercarse a la persona hacen falta otras fuentes: desde qué equipo, quién lo usaba, qué dice ella.

## Las correctas que se les parecen

- **1** es correcta: el evento 42 trae `auid=maia uid=root`.
- **2** es correcta y se parece a la 6: tampoco hay auid, y tampoco es sospechoso.
- **4** es correcta: `_COMM` lo pone el journal según el proceso. Un programa propio llamado `sudo` sí pasaría ese filtro, y la afirmación habla de `logger`.
- **5** es correcta y se parece a la 7: el auid sigue a la sesión. Por eso mismo habla de cómo se entró, no de quién está sentado.
- **8** es correcta y contradice a la 3: si no dice qué se agregó, tampoco puede asegurar que se agregó algo.
- **9** es correcta, con sus dos condiciones: que hayan llegado antes y que ese permiso no sirva en el otro equipo. Que sigan valiendo no los hace más ciertos de lo que eran.
