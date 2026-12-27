# Solución: las notas del observatorio

Las equivocadas son la **3**, la **5** y la **8**.

## Las tres equivocadas

**3. Con otro nombre, «publicar» queda afuera.** **La refuta K3:** la condición pide un texto exacto, y ese texto tiene el nombre de la organización. Que el repositorio sea el mismo no cuenta, porque la condición no mira ningún identificador. **Prueba mínima:** escribir el `sub` que llegaría con el nombre nuevo y compararlo con el de K3. No son iguales, así que no entra. Con el formato nuevo, tampoco. **Qué hacía falta:** separar qué es el repositorio de qué compara la condición.

**5. La clave A ya no servía.** **La refutan K5 y el renglón de las 9:30 del 4 de mayo:** desde ahí estaba desactivada, y una clave desactivada no sirve para entrar. **Prueba mínima:** un pedido con la clave A el 8 de mayo. Se tiene que rechazar. **Qué hacía falta:** distinguir desactivar de borrar. Se borró el 11, y dejó de servir el 4.

**8. Con ambiente, `sub` no dice la rama.** **La refutan K4 y K3:** el token trae `repo:club-ejemplo/sitio:environment:prueba`, y la condición pide que termine en `ref:refs/heads/main`. **Prueba mínima:** comparar esos dos textos. Son distintos, así que no recibe el rol. **Qué hacía falta:** leer qué trae `sub`, y no dónde corre el trabajo.

## Las que se sostienen

- **1:** K1 dice que cada credencial vale seis horas desde que se emite. La máquina pide otra, pero la copia no se renueva con ella. Habla de una credencial copiada, no de alguien que siga adentro de la máquina.
- **2:** `sub` termina en `pull_request`, y la condición pide la rama. Se parece a la 8, y acá la conclusión es la correcta.
- **4:** «fotos» usa un rol y «publicar», un token. K2 dice que el equipo del techo solo acepta una clave.
- **6** habla de los mismos días que la 5. Estaba desactivada y sin borrar, y K5 dice que se puede volver a activar.
- **7:** hay mediciones a las 9:15, 9:25 y 9:35, una cada diez minutos. La clave nueva ya andaba antes de desactivar la vieja.
- **9:** el caso dice quién entra y por cuánto tiempo. No dice qué sube.
