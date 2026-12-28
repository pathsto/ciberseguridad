# El informe sobre el cambio

Caso ficticio. Irene le pidió a un asistente un informe sobre lo que cambió en el agente, para decidir si lo pone a trabajar. El informe está escrito para esta clase. Habla de los programas de la práctica y de la corrida de la solución. Esto es lo que salió:

```text
$ python3 buscar.py antes
Textos con un token, en las cuatro charlas (antes)
  instrucciones: 4 de 4
  pedidos y mensajes: 0 de 6
  argumentos: 5 de 5
  resultados sin error: 0 de 4
  errores: 1 de 1
  respuestas finales: 1 de 4
  registro: 5 de 5
  total: 16 de 29
Llamadas al modelo que llevaron un token: 9 de 9
```

```text
$ python3 buscar.py despues
Textos con un token, en las cuatro charlas (despues)
  instrucciones: 0 de 4
  pedidos y mensajes: 0 de 6
  argumentos: 0 de 5
  resultados sin error: 0 de 3
  errores: 0 de 2
  respuestas finales: 0 de 4
  registro: 0 de 5
  total: 0 de 29
Llamadas al modelo que llevaron un token: 0 de 9
```

Los ocho pedidos salieron como en la solución de la parte 6: se hicieron P-1, P-5 y P-8, y se rechazaron los otros cinco.

**Tres de las nueve afirmaciones están equivocadas.** Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué correrías y qué esperás ver. Para las correctas, escribí qué las sostiene. No hace falta correr nada: alcanza con escribir la prueba. Podés abrir los archivos de la práctica.

> **Informe sobre el agente de Los Ceibos**
>
> 1. Con la versión de antes, el pago que pidió Damián en C-2 quedó en el libro de los servicios a nombre de Irene, porque el token era de Irene.
> 2. P-2 y P-3 piden pagar la misma factura, y los frenaron dos listas distintas.
> 3. P-7 se rechazó porque el agente no tiene permitido ver facturas.
> 4. Que el total bajara de 16 a 0 no descarta que haya un token cortado en alguno de esos textos.
> 5. En C-4 el modelo ya no puede hacer pagar la F-44, porque no tiene ninguna clave para pedirlo.
> 6. En P-6 el modelo escribió que pedía Irene, y eso no cambió la decisión: la persona sale de la sesión.
> 7. En la versión de después hay un resultado menos y un error más, porque el pago de C-2 ahora se rechaza.
> 8. Un programa que corra en la carpeta de la práctica tampoco podría leer los tokens: la búsqueda dio 0.
> 9. P-4 se rechazó aunque Irene, por su cuenta, sí puede cambiar un contacto.

Irene va a decidir con este informe: lo que no corrijas, lo va a dar por cierto.
