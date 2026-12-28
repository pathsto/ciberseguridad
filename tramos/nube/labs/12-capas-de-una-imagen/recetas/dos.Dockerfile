FROM base-catalogo:1
ARG CLAVE
COPY servidor.py config.ini leeme.txt /srv/app/
RUN bajar-catalogo --clave "$CLAVE"
CMD ["python3", "/srv/app/servidor.py"]
