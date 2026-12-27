FROM base-catalogo:1
COPY servidor.py config.ini leeme.txt /srv/app/
RUN --mount=type=secret,id=clave bajar-catalogo --clave-en /run/secrets/clave && rm -r /srv/app/ejemplos
CMD ["python3", "/srv/app/servidor.py"]
