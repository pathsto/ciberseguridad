# Las notas del registro

Caso ficticio. Quien armó el registro de la guardería de bonsáis le dejó estas notas a la próxima persona. Hablan de la base del laboratorio: `registro.sql` tal como está, los permisos de `app` y `agente`, y los cambios de `pasos/1-app.sql` y `pasos/2-agente.sql`, corridos una vez cada uno. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: con qué rol entrarías, qué orden correrías, qué esperás y qué dio. Si cambia algo, hacela entre `BEGIN` y `ROLLBACK`. Sin la máquina virtual, buscá la evidencia en `guardado/sesiones.txt` o en `guardado/variantes.txt`. Para las correctas, escribí qué las sostiene.

> **Notas sobre el registro**
>
> 1. Para reconstruir un riego sirve más que el ejemplo 41.4, que en un cambio guarda solo el valor nuevo.
> 2. Los cambios de `app` quedan anotados aunque `app` no tenga ningún permiso sobre `cambios`.
> 3. La función también podría guardar `current_user`: cuando el cambio lo hace `app`, da `app`.
> 4. En `cambios` no está el número 3: alguien borró esa anotación.
> 5. Ni `app` ni `agente` pueden vaciar `arboles` con `TRUNCATE`.
> 6. Si `duena` vacía `arboles` con `TRUNCATE`, queda una anotación por cada árbol que había.
> 7. El cambio del agente sobre el árbol 99 no dejó anotación, porque no había ninguna fila que cambiar.
> 8. Si `app` vuelve a poner en el olmo el mismo riego que ya tenía, igual queda una anotación.
> 9. Que las anotaciones de un árbol encajen de punta a punta no prueba que el registro esté completo.

La próxima persona va a trabajar con estas notas: lo que no corrijas, lo va a creer.
