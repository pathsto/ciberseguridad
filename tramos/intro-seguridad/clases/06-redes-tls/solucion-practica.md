# Contraste de referencia

En la ronda impresa, las seis líneas son:

```text
1 51346 26 no TLSv1.3 RAMA
2 51882 4 si directo LUNA
3 53300 4 no inverso RAMA
4 52817 26 no TLSv1.3 LUNA
5 52684 4 no inverso LUNA
6 53777 4 si directo RAMA
```

Las filas 1 y 4 quedan con el filtro. Las dos tienen 26 bytes de payload pero entregan palabras distintas. En 2 y 6 la coincidencia empieza en la primera posición. La 3 entrega lo mismo que la 6: invertir los cuatro grupos de la 3 basta para obtener RAMA. En la 5 ocurre lo mismo con LUNA. Una búsqueda literal negativa no certifica cifrado. El puerto 55000 tampoco distingue modalidades: se repite en las seis.

Elegiría TLS para el trayecto dado el requisito de la mesa. El dato decisivo es la negociación informada por los extremos y el contraste con los controles, no el aspecto del volcado. Sin la segunda hoja conservaría los conteos y las coincidencias; ni el modo negociado ni la entrega quedarían acreditados por esos datos. En una ronda nueva compará por función y no por número.

Pediría por separado una prueba de quién puede leer las copias guardadas. Ni la coincidencia de las seis líneas ni una negociación correcta responden eso. Si tu predicción acertó, intentá derribarla con el control inverso antes de darla por buena.
