# Otra base, otro día

**Sin ayuda**, salvo tus propias notas y los manuales para la forma de un comando. Dejá pasar por lo menos dos días desde la práctica. El programa es el mismo y cambian los datos, las fallas, el permiso y la copia. Las reglas de Renata y lo que necesita cada rol son iguales: están en la práctica.

1. **Guardá la base anterior y armá la nueva:**

   ```sh
   cd ciberseguridad/tramos/datos/labs/16-repaso-integrador
   bash servidor.sh parar
   mv trabajo trabajo-1
   bash preparar.sh 2
   ```

   Si no usaste el servidor, salteá la segunda línea. La base **2** tiene solución escrita y salidas guardadas. Para otras vueltas usá el número que quieras; `check.sh` las revisa a todas.

2. **Los datos (25 min).** Corré tus consultas de la otra vez. Antes, escribí qué renglones esperás que cambien. Diagnosticá, repará y comprobá, con lo esperado escrito antes de cada cambio. Cuidado con copiar la reparación anterior: puede faltar otra cosa.

3. **Los permisos y la copia (25 min).** Con la máquina virtual, `bash servidor.sh iniciar`, `. trabajo/entorno` y las partes 4 y 5 de la práctica. Sin ella, `guardado/2/1-permisos.txt`, `2-intentos.txt` y `3-copia.txt`; el `REVOKE` va en papel. Esta copia no se comporta como la otra: antes de repetir un comando, leé el mensaje completo.

4. **Cerrá (10 min).** `bash check.sh` y, con la máquina virtual, `bash check.sh postgres`. Escribí qué no se puede saber esta vez y qué hiciste distinto.

**Si algo falla:** si `mv` dice que `trabajo-1` ya existe, usá otro nombre. Si `psql` no se conecta, cargá de nuevo `. trabajo/entorno`: cada base tiene el suyo.

**Para retomar:** guardá el dictamen y la comparación con la primera vez.

> **Fuente:** el caso, los datos y los programas son propios.
