# Solución: las notas de la revisión

Las equivocadas son la **2**, la **4** y la **8**. Las respuestas las calculó `revisar.py` con los archivos de `criadero/`: muestran lo que las reglas dicen, no una red.

## Las tres equivocadas

**2. La prueba salió de otro equipo.** La regla 6 permite a `comedero`, por `estanques`. `gerencia` entra por `oficina`, y ninguna fila de la tabla le da `alarmas`: que no pase es lo correcto. **Evidencia:** la condición `ip saddr 10.58.20.12` de la regla 6. **Prueba mínima:** dos conexiones al puerto 9000 de `10.58.30.25`. Desde `gerencia`: `no pasa (forward, política drop)`. Desde `comedero`: `pasa (forward, regla 6)`. **Qué hacía falta:** preguntar qué regla decide esa conexión antes de culpar a una.

**4. La regla 3 no ve IPv6.** `ip saddr` lo cumple solo un paquete de IPv4. **Prueba mínima:** entrando por `oficina` con la dirección de `sonda`, hacia `registro`, 8080. Por IPv4: `no pasa (forward, regla 3)`. Por IPv6, de `2001:db8:58:20::11` a `2001:db8:58:30::20`: `pasa (forward, regla 8)`. **Qué hacía falta:** probar las dos familias. Falta una regla igual con `ip6 saddr != 2001:db8:58:10::/64`, y otra para `estanques`.

**8. Se puede cargar, pero no queda el filtro de antes.** Sin `flush ruleset` en la primera línea, `nft -f` agrega las reglas viejas al final de la misma cadena, detrás de las nuevas. **Evidencia:** en nft(8), una regla que se agrega sin decir dónde va al final de la cadena. **Prueba mínima:** juntar los dos archivos, que es lo que quedaría cargado, y probar algo que las dos versiones decidían distinto:

```sh
cat criadero/nuevo.nft criadero/actual.nft > junto.nft
python3 revisar.py decide criadero junto.nft oficina 10.58.20.11 10.58.30.20 8080
python3 revisar.py decide criadero criadero/actual.nft oficina 10.58.20.11 10.58.30.20 8080
```

La primera da `no pasa (forward, regla 3)`: sigue mandando una regla nueva. La segunda, el filtro de antes solo, da `pasa (forward, regla 6)`. No son el mismo filtro. **Qué hacía falta:** separar «se puede cargar» de «reemplaza lo que hay».

## Las correctas que se les parecen

- **1** es correcta: de `10.58.20.12` a `10.58.30.20:8080` no la cumple ninguna, y decide la política. Descartarla aparte no cambiaría el resultado.
- **3** es correcta y se parece a la 4: las dos hablan de direcciones falsas. En la 3, las dos direcciones son de `estanques`, y ninguna regla de origen distingue eso.
- **5** y **6** son correctas las dos, y no se deducen una de la otra: depende de si los permisos de esa interfaz nombran el origen. Sin la 2, un paquete por `estanques` con la dirección de `gerencia` lo descarta la política. Sin la 3, uno por `oficina` con la de `sonda` pasa por la regla de `registro`.
- **7** es correcta: la regla 1 acepta lo que sigue de una conexión sin mirar si hoy se la dejaría empezar.
- **9** es correcta: `nft` ignora lo que sigue a `#`, y el `comment` es parte de la regla. Al listar lo cargado, aparece solo el segundo.
