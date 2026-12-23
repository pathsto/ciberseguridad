# Resolución de referencia: avisos para la cuadra

Tu trabajo puede estar escrito de otra manera. Compará las decisiones y la evidencia.

## 1. Dos casos con respuesta conocida

El caso 2 queda así, en la lista `CASOS`:

```python
    (b"Jefe", b"what do ya want for nothing?",
     "5bdcc146bf60754e6a042426089575c75a003f089d2739839dec58b964ec3843"),
```

Los dos coinciden. Eso muestra que esta función, con estas dos entradas, da lo que publicó el RFC. No prueba todos los casos posibles ni que las claves estén bien cuidadas. Si no coincidió, lo más común es que falte el espacio entre `want` y `for`, donde el RFC corta el renglón.

Con `Hi there` cambian casi todos los dígitos: `b983359e…` en lugar de `b0344c61…`. Alguno puede quedar igual por casualidad, en el mismo lugar. Un cambio chico en el mensaje no da un MAC parecido.

## 2. La guía de OWASP

1. Volver a escribir el JSON, cambiar el orden de los campos, los espacios, los saltos de línea o la codificación del texto. El aviso «reescrito» es el de los espacios.
2. Que la tengan solo quien manda y quien recibe, y que quien recibe sepa que el aviso no lo hizo él. Si la tiene alguien más, el código no distingue.
3. Al menos diez minutos, el doble del margen. Un aviso con la hora adelantada cinco minutos se acepta ahora, y su copia sigue dentro del margen durante diez más.
4. El campo `X-GitHub-Delivery`. Puede mandar el mismo cuerpo, con el mismo código, y otro identificador. El código pasa, porque no cubre ese campo, y quien reconozca los repetidos solo por ahí lo toma por nuevo. La guía lo dice así: ese campo sirve para reconocer reenvíos comunes, no para protegerse de una repetición a propósito.

## 3. Cuatro avisos

| Aviso | Con el MAC | Con un hash sin clave | ¿Hay que hornear? |
| --- | --- | --- | --- |
| 1 intacto | pasa | pasa | sí |
| 2 alterado | no pasa: quien lo alteró no tiene la clave | **pasa** | no |
| 3 reescrito | no pasa: son otros bytes | no pasa: son otros bytes | no así como llegó |
| 4 repetido | **pasa**: es una copia exacta | pasa | no, ya se horneó |

**Punto 3.** Cambió la fila 2. Para rehacer el hash alcanza con tener el aviso. Para rehacer el MAC hacía falta la clave.

**Punto 4.** La fila 4. Falta algo que distinga un aviso de otro: un número. Por ahora, dos pedidos verdaderos de cuatro bandejas y una copia son idénticos.

En la fila 3, el aviso dice lo mismo y la cuadra no puede saberlo antes de comprobarlo. Lo correcto es rechazarlo y arreglar el programa que lo reescribe.

**Punto 5.** No pasa ninguna. Las filas 1 y 4 dejan de pasar: el programa les agrega espacios y comprueba otros bytes. La 3 queda como llegó, pero su MAC se calculó sobre el aviso sin espacios. Es un error real y confunde, porque la clave está bien.

**Punto 6.** «5 otro orden» no pasa. Para un diccionario el orden no importa; para el MAC, sí.

**Punto 7.** «6 con numero» pasa: es un aviso nuevo, con su MAC. «7 otro numero» no pasa: el número está adentro, así que cambiarlo cambia los bytes. Una copia exacta del 6 seguiría pasando; lo que la delata es que la cuadra ya anotó el 101.

## 4. ¿Cuál de ellos fue?

Con una sola clave pasan el puerto, el centro y la cuadra. Con una por sucursal pasan el puerto y la cuadra. Quien no tiene ninguna no pasa nunca.

**Punto 3.** No. Los tres dan `PASA`, y nada más los distingue.

**Punto 4.** Para sí misma, la cuadra puede afirmar que fue el puerto, si sabe que ella no lo escribió y si la clave no se copió. Al dueño puede mostrarle que lo hizo alguien con esa clave: el puerto, la propia cuadra o quien la haya copiado. No puede demostrarle cuál, porque ella también sabe calcular ese MAC. Si hace falta mostrárselo a un tercero, va una firma digital.

**Punto 5.** Primero, la cuadra deja de aceptar la clave vieja. Después se crea una nueva al azar y se le hace llegar al puerto por un medio que no sea el que se filtró. Mientras tanto, los avisos del puerto van por teléfono. También conviene revisar qué avisos se aceptaron desde la foto: el MAC no dice cuáles son falsos. Si pusiste primero crear la nueva, está bien, siempre que la vieja no siga aceptada mientras tanto.

## 5. El receptor que recuerda

```python
    if abs(ahora - aviso["hora"]) > 300:
        return "fuera de hora"
    if aviso["numero"] in aceptados:
        return "repetido"
    aceptados.append(aviso["numero"])
    return "acepta"
```

También sirve mirar primero el número y después la hora, o hacer la resta con dos comparaciones en lugar de `abs`. Lo que no puede cambiar es que el número se anote al final, cuando todo lo demás dio bien.

**Punto 1.** Porque hasta que el MAC pasa, ese texto lo pudo escribir cualquiera. No conviene que el programa haga nada con él.

**Punto 3.** Al principio hay 6 marcas; después del paso 2 quedan 3; después del paso 3, también 3; después del 4, ninguna. El paso 3 mira una lista en la que nadie anota, así que siempre está vacía.

**Si te quedó una marca:**

- «el 105, demorado 301 segundos»: falta el paso de la hora, o el margen es otro.
- «el 106, demorado 300 segundos justos» o «el 108»: va `>`, no `>=`.
- «el 107, con la hora adelantada»: falta `abs`. Restaste y dio negativo.
- «un reintento del 105»: anotaste el número antes de mirar la hora, y el aviso rechazado quedó como aceptado.
- «el 102 verdadero»: lo mismo, con un aviso cuyo MAC no pasó.
- «un reintento del 102»: comparaste el MAC o el aviso entero. Se compara el número.
- «el 103, que llegó después»: pediste un número mayor que el último. Alcanza con que no esté en la lista.
- «un reintento del 101, una hora después»: la lista se vació o recuerda solo los últimos.

**Punto 4.** Por ejemplo, un aviso nuevo del puerto que pide 40 bandejas porque alguien escribió un cero de más. O uno que fabricó quien copió la clave. Para el primero sirve un tope: más de tantas bandejas, se pregunta. Para el segundo, cambiar la clave.

**Punto 5.** A las 9:03 la acepta: está dentro del margen y la lista está vacía. A las 9:10 la rechaza por la hora. Se arregla guardando los números en un archivo o en una base de datos, que sobreviven al reinicio, y anotando ahí antes de hornear.

**Punto 6.** Copia el aviso y su MAC. Lo manda con otro número, uno que la cuadra no vio. El MAC pasa, porque el cuerpo es el mismo, y el número parece nuevo. Puede hacerlo tantas veces como quiera mientras la hora esté dentro del margen. Y no se ahorra nada: el JSON hay que abrirlo igual para saber qué hornear.

## 6. La balsa de las diez

1. **Sin sustento.** El aviso dice «norte» y el MAC pasó, pero la clave la tienen las dos orillas y la cabina (A). B aclara que no se registró desde qué equipo llegó. Puede ser cierto; estas constancias no lo muestran ni lo contradicen.
2. **Correcto.** Es lo que dice un MAC que pasa (B). Incluye a las dos orillas, a la cabina y a quien haya copiado la clave.
3. **Equivocado.** Son los mismos bytes y el mismo MAC (E), y el registro del programa que reenvía muestra de dónde salió (F). Para mandar una copia no hace falta la clave.
4. **Equivocado.** El aviso llevaba hora 10:19 y llegó a las 10:22 (D y E): tres minutos. Está dentro de los cinco que se permiten (C), así que el control hizo lo suyo.
5. **Equivocado.** El 87 lo mandó la orilla sur, y F muestra que se reenvió sin cambios. Con una clave propia de la orilla sur, su copia también pasaría.

**Por qué quedó en 14:** la cabina olvidó los números al reiniciarse y contó dos veces los mismos 7 autos.

**Dos cambios.** Guardar los números aceptados donde sobrevivan a un reinicio: es el que evita esto. Y dar una clave a cada orilla: no evita la copia, pero un aviso que diga «norte» ya no lo puede hacer la orilla sur. Bajar el margen a un minuto habría frenado esta copia, y dejaría pasar la que llegue antes; además rechazaría avisos demorados.

**Prueba.** Aceptar un aviso, reiniciar el programa y mandar la misma copia dentro de los cinco minutos: se tiene que rechazar. Después, un aviso con otro número: se tiene que aceptar. Sin la segunda, un programa que rechace todo también pasa.

**Qué no se sabe.** Quién mandó el 212, si de verdad esperaban 9 autos, por qué se reinició el programa y si alguien copió la clave.
