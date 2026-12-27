# Solución: doce credenciales

Tu plan y tus frases pueden ser otros. Las salidas de esta página son reales: salieron de `simular.py` y `revisar.py` con los archivos de `solucion/` y de `planes/`. El caso y sus números son inventados.

## 1. Dos textos en inglés

- **Lo que no impide que se use:** sacar el secreto del código, subir un commit nuevo, o borrar el repositorio y crearlo otra vez: «Simply removing the secret from the codebase, pushing a new commit, or deleting and recreating the repository do not prevent the secret from being exploited».
- **Con riesgo alto:** anularlo enseguida: «Prioritize revoking the secret immediately». **Si preocupa el corte:** crear uno nuevo, hacer que la aplicación lo use, «and then revoke the old secret».
- **Después de poner el nuevo:** probar los servicios: «Test affected services to ensure they are functioning correctly with the new secret».
- **Cómo estaba guardada no importa:** «they should be considered compromised regardless of how they were stored».
- **La cuenta del ataque fue `estudio`,** que existe solo en `edicion`. No hay otro sistema donde cambiarla. Si la misma contraseña se usara en otro lado, ese lado se sumaría a la lista.

## 2. Hasta dónde se llega

```text
credencial,expuesta,camino
ssh-ivan,si,edicion
contrasena-lucia,si,edicion
sesion-lucia,si,edicion
clave-copias,si,edicion
token-servicio,si,edicion > ssh-ivan > servidor/ivan
token-agente,si,edicion > ssh-ivan > servidor/ivan
```

**Son seis.** Cuatro se leían en `edicion`. Con `ssh-ivan` se entra a `servidor` como `ivan`, y ahí se leen los dos tokens. Que ningún registro muestre un uso no las saca de la lista.

Las otras seis, y por qué no:

- **`clave-socios`** está en `servidor`, igual que los tokens, pero la lee solo `root`. La cuenta `ivan` no puede usar `sudo`.
- **`contrasena-ivan`, `sesion-ivan` y `token-pruebas`** están en `notebook-ivan`. Ahí también hay una copia de `ssh-ivan`, y eso no cambia nada: esa clave abre `servidor`, no la notebook.
- **`contrasena-marta`** está en papel, y **`ssh-marta`**, solo en `notebook-marta`.

## 3. Los tres planes

**1. Cambiar todo desde el equipo comprometido.** Quien entró sigue ahí y lee cada credencial nueva al crearla:

```text
p01  14:00  crear ssh-ivan
    quien entró lee la nueva: ssh-ivan
p02  14:05  entregar ssh-ivan
p03  14:10  anular ssh-ivan
```

Al final siguen abriendo las seis. Aislar `edicion` en el último paso no ayudó: lo que ya se había copiado, copiado está. **Arreglo:** hacer los cambios desde `notebook-ivan`.

**2. Cambiar la contraseña y nada más.** La sesión de Lucía ya estaba abierta y sigue sirviendo:

```text
  contrasena-lucia  no abre nada
  sesion-lucia      ABRE panel/lucia
```

**Arreglo:** cerrar las sesiones de Lucía, después de cambiar la contraseña. Si se cierran antes, quien entró abre otra con la vieja.

**3. Anular primero y armar lo nuevo después.** Quien entró se queda sin nada a las 14:25. Y sin embargo:

```text
  el servicio publicar-grilla: trabaja con la nueva. Cortado: 55 min
  el agente asistente-programacion: trabaja con la nueva. Cortado: 60 min
```

**Este es el que deja a quien entró sin nada, y falla por otra cosa:** paró el servicio casi una hora, sin un daño en curso que lo pidiera y sin que nadie lo decidiera. **Arreglo:** crear y entregar antes de anular. El mismo plan, con el corte autorizado y su motivo en la bitácora, pasa el verificador. Con un daño que sigue y no se repara, anular primero sería lo correcto, y convendría entregar los tokens nuevos mucho antes.

## 4. Un plan posible

```text
anular ssh-ivan
cambiar contrasena-lucia
cerrar sesion-lucia
crear token-servicio
entregar token-servicio
anular token-servicio
crear token-agente
entregar token-agente
anular token-agente
crear clave-copias
entregar clave-copias
anular clave-copias
crear ssh-ivan
entregar ssh-ivan
```

**Por qué así.** `ssh-ivan` va primera porque es la que lee otras. Se anula sin crear la nueva: Iván tiene el teclado de `servidor`, y a nadie más le hace falta. Se queda 65 minutos sin su clave y ningún trabajo para. Después van las cuentas que cambian la página, el correo y las copias.

```text
Prueba de acceso, 15:10: lo que abre quien entró
  ssh-ivan          no abre nada
  contrasena-lucia  no abre nada
  sesion-lucia      no abre nada
  clave-copias      no abre nada
  token-servicio    no abre nada
  token-agente      no abre nada
Quiénes las usan
  el servicio publicar-grilla: trabaja con la nueva. Cortado: 0 min
  el agente asistente-programacion: trabaja con la nueva. Cortado: 0 min
  la copia nocturna: trabaja con la nueva. Cortado: 0 min
  Iván, en servidor: trabaja con la nueva. Cortado: 65 min
  Lucía, en el panel: trabaja con la nueva. Cortado: 0 min
Las otras seis: siguen iguales
```

**Otros órdenes también valen.** Hay solo dos cosas que tienen que ir antes que otra:

- anular `ssh-ivan`, antes de entregar cualquiera de los dos tokens nuevos;
- cambiar la contraseña de Lucía, antes de cerrar sus sesiones por última vez.

Si hacés los seis cambios enteros, uno después de otro, hay 720 órdenes posibles, y 120 cumplen las dos. Mezclar los pasos también se puede: por ejemplo, crear los dos tokens nuevos al principio y entregarlos cuando `ssh-ivan` ya no sirva.

**Si algo salió leído,** el plan se puede arreglar sin empezar de nuevo: se crea otra más, se entrega y se anula la que se leyó. El verificador lo acepta y te pregunta con un `mirá`.

**Un paso que rompe todo,** para la prueba del final: mover `anular ssh-ivan` al último lugar. Los dos tokens nuevos se entregan con esa clave viva, y quien entró los lee.

## 5. La bitácora y el informe

Con estas entradas, el verificador no marca ninguna `FALLA`:

```text
numero,hora_hecho,hora_anotado,quien,tipo,que,motivo,evidencia,corrige
1,2027-07-08T13:55:00Z,2027-07-08T13:56:00Z,marta,decision,"Cambiar seis credenciales, desde notebook-ivan. Primero ssh-ivan. Revisar a las 15:10","Cuatro estaban en edicion y con ssh-ivan se leen los dos tokens. No consta que se hayan usado, y se tratan igual como expuestas",inventario.csv,
2,2027-07-08T14:00:00Z,2027-07-08T14:01:00Z,ivan,accion,Anular ssh-ivan,Con ella se podían leer los tokens nuevos. Mientras tanto uso el teclado de servidor,p01,
3,2027-07-08T14:10:00Z,2027-07-08T14:11:00Z,ivan,accion,Cambiar contrasena-lucia y cerrar sesion-lucia,"En ese orden, para que nadie abra otra sesión con la vieja",p02 a p03,
4,2027-07-08T14:25:00Z,2027-07-08T14:26:00Z,ivan,accion,"Cambiar token-servicio: crear, entregar y anular",El servicio no paró,p04 a p06,
5,2027-07-08T14:40:00Z,2027-07-08T14:41:00Z,ivan,accion,"Cambiar token-agente: crear, entregar y anular",El agente no paró,p07 a p09,
6,2027-07-08T14:55:00Z,2027-07-08T14:56:00Z,ivan,accion,"Cambiar clave-copias: crear, entregar y anular",Antes de la copia de esta noche,p10 a p12,
7,2027-07-08T15:10:00Z,2027-07-08T15:11:00Z,ivan,hecho,Ninguna de las seis abre nada para quien entró,,prueba de acceso de las 15:10,
8,2027-07-08T15:11:00Z,2027-07-08T15:12:00Z,ivan,pregunta,¿Alguien usó alguna de las seis antes de las 14:55?,,,
```

En el informe:

- **Minutos:** 0 el servicio y 0 el agente, con este plan. Con el tuyo, los que diga tu corrida.
- **Por qué esas:** cuatro estaban en el equipo, y una de ellas lleva a un lugar donde se leen otras dos.
- **Borrar no alcanza:** borrar la clave del archivo no cambia lo que la puerta acepta. Quien la copió la sigue teniendo, y una versión vieja del archivo o una copia también puede tenerla. Se la anula donde se usa.
- **Qué no se sabe:** si alguien llegó a usarlas, y para qué. No encontrar un registro no lo descarta. La prueba de acceso dice cómo quedó todo, no qué pasó antes.

## 6. El club de remo

1. **Tres expuestas.** `ssh-carga` y `contrasena-tesoreria`, por `boleteria`. `token-avisos`, por `boleteria > ssh-carga > sede/carga`. `clave-web` no: la lee solo `root`. `sesion-tesoreria`, tal como está en `notebook-nelida`, tampoco; mirá el punto 4.
2. **Anular `token-avisos`, ya,** antes de tener el nuevo. En la radio no había un daño a la vista y convenía no cortar. Acá salen doce mensajes falsos cada cinco minutos, y quien paga no recupera la plata con un cambio de clave. Que `avisador` no los tenga anotados cierra con lo demás: los manda otro, con una copia del token. Aislar `boleteria` no los frenó, porque la copia ya estaba afuera.
   - **Anular `ssh-carga` primero** es ordenado, y cuesta unos doce mensajes más.
   - **Crear y entregar primero** cuesta más todavía: unos veinticuatro, y además quien entró puede leer el nuevo.
3. Un orden posible:

   | Hora | Paso |
   | --- | --- |
   | 10:25 | Anular `token-avisos` |
   | 10:30 | Anular `ssh-carga` |
   | 10:35 | Crear `token-avisos` |
   | 10:40 | Entregar `token-avisos` |
   | 10:45 | Cambiar `contrasena-tesoreria` |
   | 10:50 | Cerrar las sesiones de Nélida |
   | 10:55 | Crear y, a las 11:00, entregar `ssh-carga` |

   `avisador` está cortado **15 minutos**, de 10:25 a 10:40. Vuelve justo a tiempo; por las dudas, alguien avisa de la salida por otro lado, como la página o un cartel. Cambiar la contraseña de tesorería antes del token también vale, y suma cinco minutos de corte por cada paso que se adelante. Lo que no puede pasar es entregar el token nuevo antes de anular `ssh-carga`.
4. **Sí: cerrar todas, después de cambiar la contraseña.** La sesión de su notebook no se leyó. Pero con `contrasena-tesoreria` quien entró pudo abrir otra, y esa no figura en la tabla.
5. Una entrada posible, que se anota un minuto después:

   ```text
   numero,hora_hecho,hora_anotado,quien,tipo,que,motivo,evidencia,corrige
   1,2027-08-02T10:25:00Z,2027-08-02T10:26:00Z,bruno,decision,Anular token-avisos y dejar parado a avisador hasta entregarle otro. Revisar a las 10:40,"Salen doce mensajes falsos cada cinco minutos y hay gente que puede pagar. Nélida lo autorizó por escrito",mensajes recibidos desde las 9:40,
   ```

6. **Que no alcanza.** Quien la copió la tiene, y `sede` la sigue aceptando hasta que se la anule ahí. Además, borrar un archivo cambia el equipo que después hay que revisar.

## El motivo que faltaba en la segunda lectura

**La contraseña nueva no cierra las sesiones que ya estaban abiertas.** Y va en ese orden porque, si se cierran antes, con la contraseña vieja se abre otra.

## El taller de la tercera lectura

**Primero, anular `token-tienda`:** hay gente pagando ahora, y eso no se deshace con una clave nueva. **Antes de entregar el token nuevo, anular `ssh-horno`:** si no, quien entró lo lee en el servidor. **En la bitácora,** una entrada `decision` que diga que la publicación queda parada, desde qué hora, quién lo autorizó, por qué y cuándo se revisa; y al final, cuántos minutos estuvo cortada. Anular `ssh-horno` primero también cierra todo, y cuesta los minutos que el token siga sirviendo.
