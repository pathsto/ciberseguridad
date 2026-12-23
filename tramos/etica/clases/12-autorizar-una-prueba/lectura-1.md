# De quién es cada parte

Una firma dice que alguien está de acuerdo. Para que además **autorice**, esa persona tiene que poder decidir sobre lo que se va a tocar.

En una prueba de seguridad se buscan fallas a propósito, para arreglarlas. Casi nunca se toca un solo sistema: el negocio usa computadoras alquiladas, programas ajenos y teléfonos de su gente. Por eso no alcanza con preguntar «¿tenemos permiso?». Hay que preguntarlo **parte por parte**:

1. **¿Quién decide sobre esta parte?** Es el dueño del sistema. Si es una empresa, hace falta una persona que pueda decidir por ella.
2. **¿Ya dijo algo por escrito?** Puede ser un permiso para esta prueba, o una regla publicada para toda su clientela.
3. **¿A quién más alcanza?** Quizás en la misma máquina hay cosas de otros, o adentro hay datos de personas que no saben de la prueba.

## Un caso resuelto

Caso ficticio. Un museo quiere probar su audioguía, un programa que cuenta cada sala. La directora puede firmar por el museo y firma: «Autorizo a probar la audioguía y todo lo que la hace funcionar».

| Parte | ¿Quién decide? | ¿Ya dijo algo? | ¿A quién más alcanza? |
|---|---|---|---|
| El programa, hecho por el museo | El museo | Sí: la firma de la directora | A quienes lo están usando |
| La red wifi del edificio | La fundación dueña del edificio, que la presta | No | A las oficinas del mismo edificio |
| El mapa que muestra el programa | La empresa de mapas | Sí, publicado: «Podés probar tu cuenta en nuestro entorno de ensayo. Nuestro sistema real, no» | A todos los que usan esos mapas |

Con esa firma se puede probar el programa. Para la red falta el permiso de la fundación. Del mapa se puede usar el entorno de ensayo, porque su dueño ya lo permitió, y nada más.

La directora no quiso engañar a nadie. Escribió «todo lo que la hace funcionar» sobre cosas que no son del museo. **La frase incluye la red, y aun así no la autoriza.**

## Cuatro cosas que se confunden con ser dueño

- **Pagar.** Alquilar un servidor, una computadora que atiende pedidos por la red, da derecho a usarlo como dice el contrato. Sobre pruebas, manda lo que el dueño haya escrito.
- **Tener la clave.** Quien administra un sistema puede entrar a trabajar. Eso no quiere decir que pueda permitirle a otra persona que lo ponga a prueba.
- **Ser jefe.** Una dueña decide sobre su negocio, no sobre el teléfono personal de quien trabaja ahí.
- **Que esté a la vista.** Una página que cualquiera puede abrir no invita a buscarle fallas. El código de ética de ACM, una asociación profesional de computación, lo dice en su principio 2.8: que un sistema sea público no alcanza por sí solo.

## El permiso que ya está publicado

A veces el dueño contesta antes de que le pregunten. Amazon, por ejemplo, publica una política para quienes alquilan sus servidores: pueden probar lo propio en los servicios de una lista, sin pedir permiso cada vez. La misma página deja afuera la infraestructura de Amazon y varias acciones, como saturar un sistema.

Un permiso así vale **solo para lo que dice y mientras siga publicado**. Hay que leerlo entero el día de la prueba y guardar copia. En la práctica vas a leer una guía que todavía cuenta que Amazon exige un formulario: la guía quedó vieja en ese ejemplo, y la política pudo cambiar otra vez cuando leas esto.

> **Fuente:** que quien contrata no habla por sus proveedores, y que en la nube conviven datos de varias organizaciones, sale de «Dealing with Third Parties», en [Pre-engagement](https://web.archive.org/web/20250103002608/http://www.pentest-standard.org/index.php/Pre-engagement) de PTES, en inglés, GFDL 1.2: solo enlace. Lo que está a la vista: principio 2.8 del [Código de ACM](https://web.archive.org/web/20250917084747/https://www.acm.org/about-acm/code-of-ethics-in-spanish), solo enlace. Política publicada: [Pruebas de intrusión](https://aws.amazon.com/es/security/penetration-testing/) de AWS, leída el 23 de diciembre de 2026, solo enlace. Cambios: resumen, tabla y caso propios. No es asesoramiento legal.
