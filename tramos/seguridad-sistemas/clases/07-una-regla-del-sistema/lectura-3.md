# Lo que el perfil no sigue (8 min)

Un perfil en enforce, bien probado, no es una marca pegada al programa. Es una regla que dice: «cuando se ejecute **esta ruta**, aplicá esta lista». De ahí salen sus límites.

## Se decide al ejecutar, por la ruta

El kernel mira la ruta en el momento en que se ejecuta un programa. Si coincide con la de un perfil, el proceso nace confinado y sigue así hasta que termina.

- **Otra ruta, otro caso.** El mismo programa copiado en otro lado no coincide con la regla. Corre sin perfil.
- **Lo que ya corría.** Un proceso que arrancó antes de cargar el perfil sigue sin él. Hay que reiniciarlo. En cambio, uno que ya estaba confinado recibe la versión nueva apenas se carga.
- **Un programa interpretado.** Un script se puede ejecutar por su ruta o dárselo a otro programa, como en `bash respaldo.sh`. En el segundo caso, lo que se ejecuta es `bash`.

En la práctica vas a predecir cuatro formas de arrancar el mismo programa y a comprobar cuáles quedan adentro.

## Entonces, ¿de qué protege?

De lo que haga **ese programa**, por un error o porque alguien lo controla. Desde adentro no puede salir del perfil copiándose: aunque lograra escribir una copia, tendría que poder ejecutarla, y ninguna regla del perfil lo deja.

No protege de quien ya es root **afuera**. Esa persona puede correr una copia, sacar el perfil o cambiarlo. Tampoco reemplaza la cuenta propia: un programa que no necesita ser root no tiene que correr como root, con perfil o sin él.

Si lo arranca systemd, la unidad puede nombrar el perfil con `AppArmorProfile=`. Así no depende de la ruta.

## Root con perfil es menos root

Root lee un archivo ajeno con permisos `rw-------` porque tiene un poder especial, una **capability**: la de saltear los permisos del dueño. Un proceso confinado solo usa las capabilities que su perfil nombra. Sin ellas, root vuelve a depender del dueño:

```text
apparmor="DENIED" operation="capable" class="cap" profile="etiquetas" comm="etiquetas.py"
capability=2  capname="dac_read_search"
```

Es otro ejemplo escrito para la clase. Acá no hay ruta: lo que faltó no es una regla de archivo. Se puede agregar `capability dac_read_search,`, pero vale para todos los archivos que el perfil deja leer. Muchas veces alcanza con corregir los permisos de ese archivo.

## ¿Quién lo frenó?

El programa muestra el mismo `Permission denied` en los dos casos. Para distinguirlos:

1. Buscá el renglón `DENIED` de ese momento. Si está, fue el perfil, y dice qué faltó.
2. Si no está, mirá los permisos del dueño con la cuenta que corre el programa. Al abrir un archivo que ya existe, el kernel los revisa primero: si el dueño negó, AppArmor no llega a opinar. Al crear, borrar o renombrar es al revés: puede haber un `DENIED` y que además falte el permiso del dueño en la carpeta. Por eso, después de corregir el perfil, se prueba otra vez.
3. Antes de cerrar el caso, descartá las otras razones del silencio: una regla `deny` o un registro cortado.

## Para decidir sin ayuda

Caso ficticio. En un teatro, `/opt/teatro/reservas.py` tiene un perfil en enforce y lo arranca `cron`, como root, con esta orden: `python3 /opt/teatro/reservas.py`. `aa-status` muestra el perfil cargado, en enforce. Alguien descubre que el programa leyó un archivo que el perfil no nombra, y que en el registro no hay ningún renglón. Dice: «AppArmor falló». Antes del chequeo escribí qué pasó, qué cambiarías y con qué dos pruebas lo mostrarías.

## Para llevarte

- El dueño decide por cuenta; el perfil, por programa. Hacen falta los dos permisos.
- Lo que el perfil no nombra se niega, también para root.
- Complain muestra lo que el programa hizo. Decidir qué necesita es tarea tuya.
- El perfil se aplica por la ruta que se ejecuta. Cargado no quiere decir aplicado: se prueba.

> **Fuente:** que el perfil se aplica al ejecutar, que no alcanza a lo que ya corría y que limita a root, de [apparmor(7)](https://manpages.debian.org/trixie/apparmor/apparmor.7.en.html); las capabilities de un perfil, de [apparmor.d(5)](https://manpages.debian.org/trixie/apparmor/apparmor.d.5.en.html) y [capabilities(7)](https://man7.org/linux/man-pages/man7/capabilities.7.html); `AppArmorProfile=`, de [systemd.exec(5)](https://manpages.debian.org/trixie/systemd/systemd.exec.5.en.html). Solo se enlazan. Qué se revisa primero, de [`fs/namei.c`](https://github.com/torvalds/linux/blob/v6.12/fs/namei.c), en el código de Linux 6.12; también solo enlace. El resto sale de pruebas propias con las herramientas de Debian 13. Los casos son propios.
