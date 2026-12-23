# Solución: la guía para la revisión de todos los meses

Las equivocadas son la **2**, la **5** y la **8**.

## Las tres equivocadas

**2. Que no haya un `DISTINTO` no quiere decir que esté igual.** Sin `sudo`, el script no puede entrar en la carpeta de nadie más, y en claves dice `NO PUDE`. **Evidencia y prueba mínima:** antes de reparar la clave vieja de Dardo, `python3 mirar.py --foto foto/equipo.json --sin-sudo` no muestra ningún `DISTINTO` en claves; el mismo comando sin `--sin-sudo` muestra esa clave. **Qué hacía falta:** leer también las áreas sin comprobar. Son una respuesta, no un hueco del informe.

**5. El informe da todo igual y `agenda` sigue como root.** `daemon-reload` hace que systemd lea de nuevo la unidad; no toca el proceso que ya arrancó. **Evidencia y prueba mínima:** las salidas D de la práctica. `systemctl show agenda.service -p User` dice `agenda`, y `ps -o user= -p "$(systemctl show agenda.service -p MainPID --value)"` dice `root` hasta que se corre `systemctl restart agenda.service`. **Qué hacía falta:** distinguir lo escrito de lo que corre. La primera mitad de la frase es cierta, y por eso convence.

**8. Muestra que las filas miradas están como se decidió, en ese momento.** No habla de lo que el script no mira ni de lo que cambió y volvió atrás en el medio. **Evidencia y prueba mínima:** tu parte 5. Con todo lo visible reparado, el informe dio cero y cero, y la respuesta mostró un cambio que seguía puesto y rompía una decisión. Para armarla a propósito, en la máquina virtual: `sudo chmod 666 /opt/tornavira/agenda.py` y `sudo python3 mirar.py` da todo igual. Volvé atrás con `sudo chmod 644` y la misma ruta. **Qué hacía falta:** decir qué se miró antes de decir qué no pasó.

## Las correctas que se les parecen

- **1** es correcta: si salieran del equipo, la clave vieja de Dardo habría quedado como esperada.
- **3** es correcta: la decisión 11 deja libre la hora entre la 1:00 y las 4:59. El informe va a decir `DISTINTO`, y eso no es una decisión rota.
- **4** es correcta: la decisión 13 pide la última versión que ofrece Debian y deja libre el número. La fila dice «al día», no un número.
- **6** es correcta, y es un límite del script: mira los `.service` propios, que están en `/etc/systemd/system`. Los de los paquetes están en otra carpeta, y al encenderlos queda un enlace en una subcarpeta, que `e.listar` no cuenta.
- **7** es correcta: habla del temporizador, no del archivo. Que la copia sirva se comprueba abriéndola.
- **9** es correcta. No alcanza para todo, porque también pudieron cambiar los comandos del equipo, pero la frase no promete eso.

Las equivocadas no son las más largas de la lista: la más larga, la 9, es correcta.
