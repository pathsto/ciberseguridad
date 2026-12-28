FROM base-catalogo:1
COPY servidor.py config.ini catalogo.clave /srv/app/
RUN bajar-catalogo --clave-en /srv/app/catalogo.clave && rm /srv/app/catalogo.clave /srv/app/leeme.txt && rm -r /srv/app/ejemplos
COPY leeme.txt /srv/app/
CMD ["python3", "/srv/app/servidor.py"]
