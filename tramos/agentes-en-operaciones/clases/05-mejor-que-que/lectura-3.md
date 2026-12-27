# Cuánto cuesta cada alerta, y contra qué

Para comparar con tus notas de la lectura 2: con el agente acierta 7 más. No cumple por dos motivos: perdió 2, y eran de pagos. Sola tampoco cumple, porque escaló 11 de más. En accesos, el agente evitó escaladas de más y encontró un problema que la persona sola había cerrado: ahí se puede usar, y seguir contando.

## Qué se paga

Una alerta atendida con un agente se paga en dos lugares: lo que cobra el modelo y los minutos de la persona que lee la propuesta y decide. Si solo se mira la factura, el agente parece casi gratis.

**Costo de una alerta = minutos × precio del minuto + lo que cobra el modelo**

A eso se suman los minutos de cada escalada de más, que son trabajo que no hacía falta. Los precios van en **créditos**, una moneda inventada.

## Contra qué

El costo del agente solo tampoco dice nada. Se compara con **lo que cuesta hoy la misma alerta**, hecha como se hace ahora. En el astillero el minuto vale 4 créditos:

| Tipo | Persona sola | Con el agente | Diferencia |
| --- | --- | --- | --- |
| Accesos | 5 min × 4 = 20 | 2 min × 4 + 7 del modelo = 15 | 5 menos |
| Cámaras | 1 min × 4 = 4 | 1 min × 4 + 7 del modelo = 11 | 7 más |

En cámaras las dos formas decidieron siempre igual, y el agente no conviene: mirar la foto lleva un minuto, y revisar lo que dijo el agente lleva lo mismo. **Se le paga a un modelo y no se ahorra nada.** Pasa con las tareas que ya eran cortas. El promedio de todas las alertas lo esconde; la cuenta por tipo lo muestra.

También se puede buscar dónde empatan. En accesos quedan 20 − 7 = 13 créditos para la revisión: 13 ÷ 4 = 3,25 minutos. Si revisar pasa de ahí, sale más barato sin el agente.

Gastar más tampoco asegura mejores decisiones. En el estudio de la lectura 2, la manera que más texto procesó por alerta quedó última o anteúltima en todas las combinaciones.

## Primero el criterio, después el costo

Cerrar todo cuesta cero. Si se empieza por el costo, gana. El orden es:

1. Se saca lo que no cumple el criterio escrito.
2. Entre lo que queda, se compara el costo.

Un problema perdido no aparece en esa cuenta. Si con el agente los pagos salen a mitad de precio y se pierden dos, el ahorro **no descuenta** esos dos. Los frena el criterio, no el costo.

La cuenta también deja afuera instalar el agente, mantenerlo y vigilarlo. Ese olvido lo favorece: anotalo al lado del resultado.

## Repartir por algo que se sabe antes

La decisión puede ser distinta para cada tipo: con el agente, a mano, o a mano mientras se juntan más casos. El reparto tiene que hacerse con un dato que se conoce **cuando llega la alerta**, como el tipo de aviso. «Usarlo solo en las que no son un problema» no se puede cumplir: eso se sabe después.

## Qué haría quitarle la tarea

La decisión se escribe con el resultado que la daría vuelta. «Accesos con el agente. Se la quito si pierde más de 1 en un mes, o si revisar pasa de 3 minutos en promedio.» Falta decir cómo te enterarías: un problema cerrado no avisa. Hace falta volver a investigar algunas de las cerradas, elegidas por sorteo. En una muestra se ve solo una parte: si aparece aunque sea uno, puede haber varios más, y hay que revisar más cerradas antes de seguir. Si no aparece ninguno, tampoco prueba que no haya.

## Para decidir sin ayuda

Caso ficticio. En el astillero, los avisos de proveedores llevan 3 minutos a mano. Con el agente, 2 de revisión más 6 créditos del modelo. El minuto vale 4. En 30 alertas, las dos formas decidieron siempre igual. Anotá:

- **a)** ¿Cuánto cuesta cada alerta de cada forma?
- **b)** ¿Qué elegís?
- **c)** El modelo pasa a cobrar 2 créditos. ¿Cambia tu elección? ¿Qué deja afuera esa cuenta?

## Para llevarte

- Un porcentaje de aciertos solo no dice nada. Compará con cerrar todo, con una regla y con lo que hacés hoy.
- Contá aparte los perdidos y los de más, por tipo, con el criterio escrito antes.
- La diferencia entre dos formas está en las alertas que decidieron distinto.
- El costo de cada alerta suma modelo y minutos, y se compara con hacerla como hoy.
- La decisión lleva escrito qué resultado la cambiaría.

> **Fuentes:** que más gasto no se correspondió con mejores decisiones, del §5.2 de [Benchmarking LLM Agents for SOC Alert Triage](https://arxiv.org/abs/2612.08243), de Tsegai y Gao, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción y resumen. Que un agente suele cambiar costo y demora por un mejor resultado, y que hay que ver si ese cambio conviene, en [Building effective agents](https://www.anthropic.com/research/building-effective-agents), de Anthropic, sin licencia abierta: solo enlace y paráfrasis. Los precios, las cuentas y el caso son propios.
