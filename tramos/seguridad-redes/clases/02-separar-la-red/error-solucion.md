# Solución: la nota para quien siga

Las equivocadas son la **2**, la **5** y la **8**. Las cuentas se corrieron con `alcance.py`: muestran lo que dicen las reglas, no una red.

## Las tres equivocadas

**2. Ya no hay una regla entre los dos, y se alcanzan igual.** `catalogo` y `archivo` están en la misma subred: ese tráfico no pasa por el router. **Evidencia:** el plan no tiene ninguna línea de uno al otro. **Prueba mínima:** `python3 alcance.py recorrer redes/nota.txt catalogo` da `archivo    directo: misma zona`. **Qué hacía falta:** preguntar primero si están en la misma subred. Para frenarlo hay que ponerlos en zonas distintas, aislar sus puertos en el switch o usar el firewall de `archivo`.

**5. `copias` trae lo que encuentra.** Que no se alcance protege las copias que ya están guardadas. La de esta noche sale de `archivo`, y ahí las grabaciones ya no están. **Evidencia:** la regla `reserva -> servidores 22` deja que `copias` lea `archivo` tal como quedó. **Prueba mínima:** en papel, seguí una grabación: a las 15 se borra de `archivo`, a la noche `copias` busca lo que hay. Desde `agente`, `recorrer` muestra que `archivo` se alcanza. **Qué hacía falta:** separar dos preguntas, si alguien puede llegar a las copias y si lo que se copia está sano. Por eso se guardan versiones anteriores.

**8. Le suma dos equipos.** En `escritorio` están `oficina` e `impresora`, y pasarían a ser de su misma subred. **Evidencia y prueba mínima:** en una copia, borrá la línea `zona agente: agente` y cambiá la de `escritorio` por `zona escritorio: oficina, impresora, agente`. La cuenta desde `agente` pasa de 2 a 4. **Qué hacía falta:** mirar con quién comparte subred, además de qué servidor usa.

## Las correctas que se les parecen

- **1** es correcta: `agente -> catalogo -> archivo`. Se parece a la 2 porque en las dos falta una regla, y en las dos se llega igual.
- **3** es correcta: la regla de `reserva` incluye a `copias`.
- **4** es correcta: `copias` abre la conexión, y los datos vuelven por ella. Se parece a la 5, pero habla de quién empieza, no de si lo copiado está sano.
- **6** es correcta: administrar `copias` es una tarea, así que hace falta la regla `admin -> copias 22`. Queda `agente -> admin -> copias`. Para correrlo, cambiale el nombre a la zona: una zona con dos equipos no se puede llamar como uno de ellos.
- **7** es correcta: `cabina` y `archivo` quedan en la misma subred, y desde `agente` se llega a `cabina` pasando por `catalogo`. Es la misma clase de cambio que la 8. Hay que hacer la cuenta en las dos.
- **9** es correcta: el programa lee un archivo.
