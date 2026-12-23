# El informe de los comedores

**Ayuda permitida: sin ayuda.** Papel, tus notas y las lecturas.

**Caso ficticio.** Ulises encontró una falla en el programa que muchos comedores escolares usan para publicar el menú: sin contraseña, alguien puede cambiar el de la semana siguiente. Esto es todo lo que se sabe:

- **Día 0.** Ulises avisa en privado al fabricante. La vio en la versión 2.5, en su copia, con menús inventados. No probó otras versiones ni el sistema de ningún comedor.
- **Día 4.** El fabricante contesta. Acuerdan no publicar hasta el día 60.
- **Día 45.** El fabricante pide llegar al día 80. Explica qué falta y muestra lo que ya hizo. Ulises acepta.
- **Día 52.** Primera señal de uso: un comedor encuentra un menú cambiado, y su registro muestra que nadie había iniciado sesión.
- **Día 53.** Ulises publica en el foro de los comedores: la versión, qué puede pasar y que apaguen «Editar desde afuera». En su copia, con eso apagado, la falla no se repite. No cuenta los pasos.
- **Día 78.** Sale la versión 2.6. En la copia de Ulises la falla ya no se repite.

Un asistente escribió este informe. Tiene **cuatro errores**. Es un error lo que el caso o las fuentes contradicen, y también dar por hecho algo que el caso no dice:

1. Cuando Ulises aceptó esperar hasta el día 80, el fabricante le había dado una razón y mostrado avances.
2. La advertencia del día 53 le daba a un comedor algo concreto para hacer, aunque todavía no hubiera arreglo.
3. Según la guía de CERT/CC, la fecha acordada valía hasta el día 80 aunque alguien ya usara la falla.
4. Con la advertencia del día 53, los comedores quedaron protegidos hasta que salió la 2.6.
5. Con una regla de 90 días, o 7 desde la primera señal de uso, los detalles se habrían publicado el día 59.
6. El primer aviso podía pedir una respuesta y una fecha sin que eso fuera exigir algo a cambio.
7. Antes de avisar, Ulises tenía que comprobar la falla en un comedor real, para que el aviso fuera completo.
8. Que la 2.6 haya salido el día 78 no dice cuántos comedores la tenían instalada ese día.
9. La advertencia también le dio una pista a quien quisiera buscar la falla, aunque no contara los pasos.
10. Si se siguiera la política de INCIBE-CERT, Ulises podría contarles la falla a otros comedores antes que a nadie.

Antes de ver la solución, elegí los cuatro números. Para cada uno escribí:

- el dato del caso o la frase de la lectura que lo refuta;
- la afirmación corregida;
- la comprobación más corta que lo muestra: una fecha, una cuenta o una frase para buscar.

Después defendé dos afirmaciones correctas que podrían parecer equivocadas.
