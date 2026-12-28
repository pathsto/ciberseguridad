FROM base-catalogo:1
COPY servidor.py config.ini leeme.txt catalogo.clave /srv/app/
RUN bajar-catalogo --clave-en /srv/app/catalogo.clave
RUN rm /srv/app/catalogo.clave
CMD ["python3", "/srv/app/servidor.py"]
