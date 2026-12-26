# Elegir qué defender primero

El laboratorio de la etapa 2 del Proyecto final integrador. Trae la ficha con las 40 horas, el costo de doce medidas y lo que contó el equipo; las plantillas de la entrega, y dos programas. Necesitás Python 3.10 o posterior, la copia de La Percha Andariega y tu entrega de la etapa 1. No abre la web, no usa la red y no cambia tu copia. Todo es ficticio.

1. Leé `ficha.md`. Los mismos costos están en `medidas.csv`.
2. `plantillas/es` tiene los archivos de la entrega, vacíos.
3. `python3 ordenar.py ETAPA_2` pasa tus rangos a horas por año y los ordena. Con `--cambiar E3 veces 3 12` muestra el orden si ese rango fuera otro, sin tocar tus archivos.
4. `sh check.sh TU_COPIA ETAPA_1 ETAPA_2` revisa la entrega. Sin `sh`, por ejemplo en Windows: `py comprobar.py TU_COPIA ETAPA_1 ETAPA_2`.

El verificador mira que las piezas encajen:

- hay seis escenarios o más, con las cuatro condiciones, y cada evidencia empieza con un archivo de tu copia o de la etapa 1, o con la ficha de esta etapa;
- cada rango tiene un mínimo que no pasa al máximo;
- el plan suma 40 horas o menos, tiene seis defensas de cuatro grupos y los límites del agente, y cada medida responde a un escenario que existe;
- cada escenario tiene una decisión, y lo que se posterga o se acepta dice quién y hasta cuándo;
- `plan.md` tiene sus cuatro partes escritas.

Un renglón que empieza con `AVISO` no frena la entrega: pide que vuelvas a mirar algo. Acepta tablas separadas con coma, punto y coma o tabulador, columnas en cualquier orden y números con coma o con punto. No sabe si un rango es razonable ni si la decisión es buena: eso se valida con la lista de la práctica.

Mantenimiento: `sh probar.sh` arma una copia del caso, corre lo que publica la clase, compara las salidas y comprueba que haya más de un plan posible y que `check.sh` acepte entregas correctas y rechace las que no cumplen. Tiene respuestas de esta etapa: no lo uses como referencia del ejercicio.
