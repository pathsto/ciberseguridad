# Una prueba que separe, un cambio por vez

## Reiniciar no es una prueba

El servidor no contesta y alguien dice «reinicialo». A veces vuelve. ¿Qué aprendiste? Casi nada: el reinicio cambió muchas cosas juntas y se llevó lo que había para mirar, como qué procesos corrían y qué configuración tenían cargada. También puede empeorarlo: si el archivo de configuración está roto y el servicio seguía con la versión anterior, después de reiniciar no arranca.

Una **prueba que separa** cumple tres cosas:

1. Sale de **dos causas posibles**, escritas antes.
2. Da un resultado distinto según cuál sea la verdadera.
3. Mira sin cambiar, o cambia **una sola cosa** que sabés deshacer.

Cuando hay gente esperando, a veces hay que hacer que ande primero y entender después. En ese caso, copiá antes lo que se ve: mensajes, códigos, permisos, procesos. Cuesta un minuto y no se recupera.

## Lo que miraste antes puede no valer ahora

Una observación habla del momento en que se hizo. Si a las 10 los permisos estaban bien y a las 11 alguien «acomodó la carpeta», el listado de las 10 no descarta nada del error de las 12. Mirá de nuevo, y poné juntas las dos salidas que vas a comparar: la de antes y la de después de **tu** cambio, sin nada en el medio.

## Los tres pasos del oral

El oral es la parte hablada de la evaluación final, y te lo tomás vos. Pide tres cosas sobre una decisión: explicarla, predecir qué pasa si algo cambia y comprobarlo. Son los mismos pasos de una reparación. Un ejemplo con el servidor de precios de la ferretería, que contesta en `127.0.0.1:8080`:

| Paso | Respuesta que no alcanza | Respuesta que alcanza |
| --- | --- | --- |
| **Explicar** | «Puse `127.0.0.1` porque así estaba en la clase» | «Con `127.0.0.1` solo contesta a la misma máquina. Con `0.0.0.0` contestaría por cualquiera de sus direcciones, y nadie lo pidió» |
| **Predecir** | «Si lo cambio, puede fallar» | «Si en el archivo cambio 8080 por 8081 y no recargo, el 8080 sigue contestando. Después de recargar, el 8080 se niega y el 8081 contesta» |
| **Comprobar** | «Ahora anda» | «Pido los dos puertos antes y después de recargar, y anoto los cuatro resultados» |

La columna de la derecha tiene algo en común: **se puede equivocar**. «Puede fallar» no se equivoca nunca, y por eso no muestra que entendés.

Si la predicción falla, no es un desastre. Decilo, buscá qué suposición estaba mal y hacé otra. En un oral vale más eso que una respuesta que se acomoda al resultado.

## Para completar

Caso ficticio. En una quinta, `cosecha.sh` guarda el informe del día. Hoy muestra esto:

```text
./cosecha.sh: line 7: /srv/quinta/informe.txt: Permission denied
```

Hay dos causas posibles:

- **A.** El archivo ya existe, es de otra cuenta y no te deja escribirlo.
- **B.** El archivo no existe y la carpeta no te deja crearlo.

Alguien propone correrlo con `sudo`. Completá en papel, antes de seguir:

1. `ls -l /srv/quinta` separa A de B porque…
2. Correrlo con `sudo` no las separa porque…
3. Y además deja algo nuevo, que puede romper la corrida de mañana: …

El chequeo no lo pregunta. Vas a encontrar la respuesta trabajando en la práctica.

> **Fuente:** que una prueba ideal descarte un grupo de hipótesis y sostenga otro, que las pruebas activas pueden cambiar los resultados siguientes, que lo primero es que el sistema funcione lo mejor posible y que eso no impide guardar evidencia, de [Effective Troubleshooting](https://sre.google/sre-book/effective-troubleshooting/), de Chris Jones, en *Site Reliability Engineering* (Google, 2017), [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es): solo se enlaza. Los tres pasos del oral son los de la evaluación del tramo. Los casos y la tabla son propios.
