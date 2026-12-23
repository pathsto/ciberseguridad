# La nota de traspaso

Caso ficticio. En una emisora de radio, el programa `/opt/emisora/grilla.py` corre como root y tiene un perfil de AppArmor en enforce. Quien lo armó dejó esta nota. Suena segura. **Tres de las nueve afirmaciones están equivocadas.**

Para cada una que marques, escribí **qué la refuta** y **la prueba mínima** que lo muestra: un perfil, un comando y lo que esperás ver. Para las correctas, qué regla las sostiene. Si no borraste el caso, podés probar con el programa de la práctica.

> **AppArmor en este equipo**
>
> 1. Aunque corra como root, `grilla.py` no puede abrir un archivo que no nombran ni su perfil ni las abstracciones que incluye.
> 2. Si algún día le falta leer un archivo, alcanza con que su dueño lo abra a todas las cuentas con `chmod`.
> 3. Que el perfil nombre un archivo tampoco asegura que se pueda leer: el dueño también tiene que permitirlo.
> 4. Para agregarle algo, lo pasamos un rato a complain. En ese rato, lo que está con `deny` sigue frenado.
> 5. Cuando una corrida en complain no deja renglones nuevos, el perfil ya tiene todo lo que el programa va a necesitar.
> 6. Si alguien lo arranca con `python3 /opt/emisora/grilla.py`, corre sin este perfil.
> 7. Un enlace simbólico es otra ruta: arrancado desde un enlace, el programa también queda sin perfil.
> 8. Cargar un perfil por primera vez no alcanza a un programa que ya estaba corriendo: hay que reiniciarlo.
> 9. Quien entra como root desde una terminal puede sacar el perfil. Limita al programa, no a esa persona.

La nota va a quedar al lado del equipo: lo que no corrijas, alguien lo va a usar para decidir.
