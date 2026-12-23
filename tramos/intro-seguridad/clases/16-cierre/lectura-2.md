# Lo que se saca antes de mostrarlo

## El modelo también es un dato (10 min)

Tu proyecto se publica. Si describe un sistema que existe, también cuenta por dónde podría fallar. La guía de controles del NIST pide cuidar de quien no corresponde el plan de seguridad de un sistema. Con tu modelo vale la misma idea.

**Lo más simple es que el sistema no exista.** Tenés tres opciones, de la que menos cuidado pide a la que más:

1. **Un sistema ficticio.** Lo inventás entero, o usás el que prepara esta clase.
2. **Uno descartable.** Lo armaste para practicar, no tiene datos de nadie y lo vas a borrar.
3. **Uno real, transformado.** Hace falta permiso de quien es responsable, y sacar o cambiar lo que sigue.

Hacé dos preguntas sobre cada línea, cada dibujo y cada foto:

- **¿Permite saber de qué sistema o de qué persona hablo?** Nombres, teléfonos, dirección, marca del local, foto del frente, un detalle que solo tiene ese lugar.
- **¿Le ahorra trabajo a quien quiera entrar?** Usuarios, contraseñas, direcciones de internet internas, versiones de programas, dónde está la llave, a qué hora no hay nadie, una falla que sigue abierta.

**Ejemplo resuelto · caso ficticio.** El modelo de una heladería que existe dice:

| Línea | Pregunta | Qué hago |
|---|---|---|
| «F4: nombre, teléfono y pedido» | Ninguna: dice clases de datos, no datos | Queda |
| «E2 Rosario, encargada del turno noche» | Señala a una persona | «E2 Encargada» |
| «La única heladería de la peatonal» | Señala el lugar | «Un comercio que toma pedidos» |
| «El programa de caja, versión 4.2» | Ahorra trabajo | «El programa de caja» |
| «Rama 2, posible: el depósito queda abierto los lunes» | Las dos, si alguien reconoce el lugar | Se le avisa a la dueña. No sale mientras siga abierto |

### Cambiar el nombre no alcanza

Un detalle suelto puede no decir nada. Tres juntos, sí: «vende helado», «está en la peatonal» y «abre los lunes a la noche» pueden dejar un solo lugar. Quien lea puede juntarlos además con cosas que ya sabe. Por eso, al final, leé la versión entera preguntando: **¿alguien del barrio la reconocería?** Si dudás, cambiá el rubro o usá un sistema ficticio.

Mirá también **el archivo**. Una foto de tu dibujo puede mostrar lo que había en la mesa, y a veces guarda el lugar donde se sacó. El nombre del archivo o las versiones anteriores de un documento pueden decir lo que borraste. Lo más seguro es pasarlo en limpio a un archivo nuevo.

Y mirá **quién publica**. Tu nombre junto a «el local de mi tía» puede señalar el lugar. No cuentes qué relación tenés con el sistema.

**Guardá dos versiones.** La completa queda con vos y con quien es responsable del sistema. La que se muestra, con su lista de constancias, es también la que le pegás a tu asistente si validás el proyecto con él. Cambiar datos para mostrarla no cambia las conclusiones: si al sacar una línea se corta un hilo, poné en su lugar una equivalente inventada. Avisá que hay datos cambiados, sin decir cuáles eran.

Lo que se publica no siempre se puede deshacer: alguien pudo guardar una copia. La revisión va antes.

**Decidí sin ayuda. Caso ficticio.** Nadia hizo el modelo del local de arreglos de ropa de su tía, que existe. Su tía le dio permiso para publicarlo. Estas son seis partes:

1. «E2 Empleada: entra al programa con usuario y contraseña».
2. «La contraseña está anotada en un papel, debajo de la caja registradora».
3. «El local está frente a la única escuela del pueblo».
4. «F3: nombre, teléfono y prenda».
5. Una foto del diagrama, sacada en el mostrador. Al costado se ve la lista de encargos.
6. «No consta quién puede borrar un encargo».

Para cada una escribí si queda, se cambia o se saca, y por qué. Anotá si hay algo para hacer antes que publicar. Guardá la hoja: el chequeo vuelve sobre este caso.

> **Fuentes:** que el plan de seguridad se protege de quien no corresponde sale de [SP 800-53 Rev. 5](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf), control PL-2, punto e, del NIST, en inglés, sin copyright en EE. UU. Habla de planes de seguridad de organizaciones; llevarlo a un modelo de amenazas es nuestro. Que varios datos que solos no identifican puedan hacerlo juntos, o con otros de afuera, está adaptado de [De-Identification of Personal Information](https://nvlpubs.nist.gov/nistpubs/ir/2015/NIST.IR.8053.pdf), NISTIR 8053 (2015), sección 3.4, de Simson L. Garfinkel, en inglés, obra del NIST, sin copyright en EE. UU. Que el modelo se guarde de modo que lo vea quien lo necesita, de [Threat Modeling Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html), sección «Review and Validation», de OWASP, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Que una foto puede guardar dónde se sacó, de [Por qué los metadatos son importantes](https://ssd.eff.org/es/module/por-qu%C3%A9-los-metadatos-son-importantes), de EFF, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: síntesis, las dos preguntas, las tres opciones, el reparto en dos versiones y los casos, que son propios.
