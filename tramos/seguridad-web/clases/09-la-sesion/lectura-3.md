# Cuándo termina, y qué se le pide al navegador

## Qué sesiones se borran

Terminar una sesión es borrar su fila. Falta decidir cuáles, según lo que pasó:

| Qué pasó | Qué se borra | Por qué |
| --- | --- | --- |
| Venció | Esa sesión | Ya no se acepta, tenga o no la fila todavía |
| La persona salió | La de ese navegador | Es lo que pidió. Otra aplicación puede ofrecer además «salir de todos» |
| Cambió la contraseña | Todas las de la cuenta | Quizás la cambió porque alguien más estaba adentro. OWASP pide al menos ofrecerlo; el taller lo hace siempre |
| Se cerró la cuenta | Todas las de la cuenta | Ya no hay a quién dejar entrar |

La tercera fila tiene una trampa. Sería molesto echar a la persona que acaba de cambiar su contraseña, y por eso se suele escribir «borrar todas menos esta». Pero «esta» es una fila de la tabla, y la puede estar usando también quien copió la cookie de ese mismo navegador.

La salida es la misma que al entrar: borrar todas y darle a ese navegador una sesión nueva, con otro identificador. La recibe solo quien mandó el pedido.

## Lo que hace la cookie

Hasta acá, todo pasa en el servidor y limita **cuánto dura** una copia. Los atributos de la cookie buscan otra cosa: que sea más difícil **conseguirla o usarla sin permiso**. Son instrucciones para el navegador:

```text
Set-Cookie: __Host-sesion=<identificador>; Secure; HttpOnly; Path=/; SameSite=Lax
```

| Atributo | Qué le pide al navegador | Qué deja sin cubrir |
| --- | --- | --- |
| `HttpOnly` | No mostrarle la cookie a los scripts de la página | Un script ajeno que corre en la página puede mandar pedidos, y la cookie viaja igual |
| `Secure` | Mandarla solo por HTTPS | No la protege en el disco de esa computadora |
| `SameSite=Lax` | No mandarla en pedidos que salen de otro sitio, salvo al seguir un enlace | Un pedido que sale de otra página del mismo sitio |
| `__Host-` | Aceptar ese nombre solo si vino por HTTPS, con `Secure`, con `Path=/` y sin `Domain` | Que alguien use una copia |

`__Host-` es un **prefijo** del nombre. Sin `Domain`, la cookie vuelve solo al host que la puso. Y como otro subdominio no puede poner una con ese nombre para el tuyo, el servidor sabe algo más cuando la recibe.

Dos aclaraciones. `SameSite` ayuda contra los pedidos que arma otra página, y no reemplaza a la defensa completa, que es otro tema. Existe también `Strict`, el que OWASP prefiere: no manda la cookie ni al seguir un enlace de otro sitio. El taller usa `Lax`, para que quien abre un enlace desde su correo no tenga que ingresar de nuevo. Y ninguno de los cuatro corta una sesión: son límites, y el corte sigue estando en la tabla.

## Una configuración para producción y otra, a la vista, para tu máquina

En `http://127.0.0.1` no hay HTTPS. Los navegadores no hacen todos lo mismo ahí: según MDN, para `localhost` se deja de lado el requisito de HTTPS de `Secure`, y Safari no hace esa excepción. Para no depender de eso, la aplicación tiene dos configuraciones:

- **La que sale sola** es la de producción: con prefijo y con `Secure`.
- **La local** se escribe aparte y a propósito, en el archivo que abre el taller en tu máquina. Cambia el nombre y saca `Secure`. Lo demás queda.

El orden importa. Si lo que sale solo fuera lo flojo, un olvido llegaría a producción sin que nadie lo notara.

## Lo que la prueba ve

El cliente de prueba de Flask manda pedidos a la aplicación sin abrir un puerto. Con él podés leer la cabecera `Set-Cookie` y comprobar que dice lo que tiene que decir. **No es un navegador:** devuelve la cookie aunque no haya HTTPS y no tiene scripts. Prueba lo que el servidor pide, no lo que el navegador cumple.

## Decidí vos

El taller le saca el rol de coordinación a una persona que tiene la página abierta en dos computadoras. Antes del chequeo, pensá qué harías con esas dos sesiones, y qué probarías.

## Para llevarte

- Quien presenta la cookie es, para el servidor, esa persona. Una firma dice que no se cambió, no quién la trae.
- Para cortar una sesión, el servidor tiene que recordar algo que pueda borrar.
- El identificador cambia al entrar y al cambiar la contraseña, y el anterior deja de existir, también en ese navegador.
- Los plazos se cumplen en el servidor. El de falta de uso no frena a quien usa la copia; el total, sí.
- Los atributos le piden cosas al navegador. Hacen más difícil copiar la cookie y no terminan nada.

> **Fuente:** qué limita cada atributo, los prefijos y la excepción de `localhost`, de [Set-Cookie](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie) y [Using HTTP cookies](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Cookies), de colaboradores de MDN, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es). Que un script puede mandar pedidos aunque la cookie sea `HttpOnly`, que `SameSite` es una defensa más y que la salida se hace en el servidor, de [Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Terminar las sesiones al cerrar la cuenta, y ofrecerlo al cambiar la contraseña, de los requisitos 7.4.2 y 7.4.3 de [ASVS 5.0](https://github.com/OWASP/ASVS/blob/master/5.0/en/0x16-V7-Session-Management.md), de OWASP, CC BY-SA 4.0. Cambios: resumen, traducción y ejemplos propios.
