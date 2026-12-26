# Para leer, no para correr. Una propuesta ficticia para llevar la web de La Percha a un contenedor.
FROM python:3.13-slim
WORKDIR /srv/percha
COPY . .
ENV PERCHA_SECRETO=botones-de-nacar-41
EXPOSE 8040
CMD ["python3", "web/servir.py"]
