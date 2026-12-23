# De dónde viene y cómo se vuelve

## La dirección la escribe quien manda

En un paquete, la dirección de origen es un dato que puso quien lo mandó. La interfaz por la que entró, en cambio, la ve el router. Si las dos cosas no concuerdan, algo está mal.

En el criadero, la regla 6 dice: lo que entra por `oficina` hacia `registro`, TCP 8080, pasa. No dice nada del origen. Un paquete que entra por `oficina` con la dirección de `sonda` cumple la regla y pasa, aunque `sonda` está en otra red y **no puede** entrar por ahí. En `registro` va a figurar como si fuera de `sonda`.

Al revés también: una regla que nombra el origen y no la interfaz acepta a cualquiera que escriba esa dirección, entre por donde entre.

El arreglo es una regla por interfaz y por familia:

```text
iifname "oficina" ip saddr != 10.58.10.0/24 counter drop
iifname "oficina" ip6 saddr != 2001:db8:58:10::/64 counter drop
```

`!=` quiere decir «distinto de». La primera se lee: lo que entra por `oficina` y no trae una dirección de la red de `oficina`, se descarta. La segunda hace falta porque `ip saddr` no ve los paquetes de IPv6.

- **Van primero,** antes incluso de la que acepta lo que sigue de una conexión. Así ningún permiso decide antes.
- **El contador es una señal.** Si sube, hay un equipo mal configurado, uno enchufado en la red equivocada o alguien que miente. El número no dice cuál.
- **No ven todo.** Un equipo de `oficina` que usa la dirección de otro de `oficina` pasa: las dos son de la misma red. Tampoco sirven así en la interfaz que da a internet, por donde llega cualquier dirección. Ahí se descarta lo contrario: lo que dice venir de tus propias redes.
- **En `forward` alcanza con esto.** En la cadena `input`, que ve lo dirigido al propio router, IPv6 usa además direcciones `fe80:`, que son válidas en cualquier interfaz. Una regla así, copiada ahí sin exceptuarlas, corta IPv6.

## Preparar la vuelta antes de ir

Un cambio en un filtro puede cortar algo que no estaba en tu lista. Y si administrás el router a través de la red que filtra, puede cortarte a vos. La vuelta se prepara **antes**:

1. **Guardar lo que hay,** con `flush ruleset` en la primera línea:

   ```sh
   sudo sh -c '(echo flush ruleset; nft -s list ruleset) > /root/antes.nft'
   ```

   `list ruleset` muestra todas las reglas cargadas, `-s` deja afuera los contadores y `>` escribe eso en un archivo.

   Comprobá la copia antes de seguir: abrila con `sudo less /root/antes.nft` y mirá que tus reglas estén debajo de la primera línea. Después corré `sudo nft -c -f /root/antes.nft`. Si falta algo, si da un error o si `nft` avisa `managed by iptables-nft`, pará: con esa copia no podés contar para volver.
2. **Entender esa primera línea.** `flush ruleset` vacía lo cargado antes de poner lo guardado. Sin ella, `nft -f` **agrega** las reglas viejas al final de las cadenas que ya están, detrás de las nuevas. Vacía todo, también lo que haya cargado otro programa. Por eso se guarda el juego completo y se comprueba que se pueda cargar: `nft` puede mostrar reglas de iptables-nft que después no acepta.
3. **Revisar el archivo nuevo sin cargarlo.** `sudo nft -c -f nuevo.nft`, donde `nuevo.nft` también empieza con `flush ruleset`. `-c` comprueba que las órdenes sean válidas y no cambia nada. No sabe si cortás algo que hace falta.
4. **Dejar la vuelta programada.** `sudo systemd-run --on-active=5min /usr/sbin/nft -f /root/antes.nft` pide que, dentro de unos cinco minutos, se cargue lo anterior. La orden contesta con el nombre de un temporizador, que termina en `.timer`. Si todo sale bien, se cancela con `sudo systemctl stop` y ese nombre. Si te quedaste afuera, esperás.
5. **Cargar y probar con conexiones nuevas.** Las que ya estaban abiertas pueden seguir andando por la regla de `established`, aunque el filtro nuevo no las dejaría empezar. Probar con una de esas no prueba nada.
6. **Escribir qué te haría volver.** Por ejemplo: «si falla una sola de las necesarias, vuelvo y después busco por qué».

Lo que no se puede probar ese día, como una tarea mensual, se anota con fecha: qué mirar y cuándo. Mientras, una conexión de prueba desde ese mismo equipo ya dice si el filtro la deja pasar.

## Para decidir sin ayuda

Caso ficticio. En un vivero, el router tiene por la interfaz `invernadero` la red `10.66.5.0/24`. Alguien agrega al final de `forward`, después de todos los permisos, `iifname "invernadero" ip saddr != 10.66.5.0/24 counter drop`. La política ya es descartar. Tres semanas después el contador sigue en cero y escribe: «no hubo ningún origen imposible».

Antes del chequeo, escribí dos cosas que pudieron pasar sin que ese contador se moviera y cómo lo cambiarías. La lectura no lo resuelve.

## Para llevarte

- Un contador en cero no dice por qué: la regla puede estar tapada, repetida o esperando algo que pasa poco.
- Lo que hace falta sale de la tabla de permisos. El tráfico observado sirve para hacer preguntas, no para copiarlo.
- Cada regla lleva motivo, dueño y fecha de revisión. La fecha sirve si alguien la mira.
- Al cambiar una regla, las de abajo pueden empezar a decidir. Se prueba lo necesario y lo que no tiene que pasar, por IPv4 y por IPv6, con la vuelta ya preparada.

> **Fuente:** aceptar de cada lado solo los orígenes que pueden venir de ahí, y registrar lo descartado, del §3 de [RFC 2827](https://www.rfc-editor.org/rfc/rfc2827.html), que lo pide a los proveedores de internet; acá se aplica a cada interfaz. Que un origen inválido puede ser un ataque o un equipo mal configurado, del §4.1.1 de [SP 800-41 Rev. 1](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-41r1.pdf), del NIST, de dominio público; que las reglas se respaldan, de su §5.5. `-s`, `-c`, `flush ruleset`, que lo listado se puede volver a cargar y que eso no vale para las expresiones `xt` de iptables-nft, de [nft(8)](https://manpages.debian.org/trixie/nftables/nft.8.en.html). `--on-active`, de [systemd-run(1)](https://manpages.debian.org/trixie/systemd/systemd-run.1.en.html). El RFC y los manuales solo se enlazan. Las órdenes de esta lectura **no se corrieron** para escribir la clase.
