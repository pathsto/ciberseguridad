# Para el CI: prueba el laboratorio con el PostgreSQL de Debian 13. Quien estudia no lo necesita.
FROM debian:trixie-slim@sha256:faa19aad47c2bab02ff384beff2e98af8a452d6a089015a639b502e123d48979
ENV LANG=C.UTF-8
RUN apt-get update \
    && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends postgresql sudo libnss-wrapper \
    && rm -rf /var/lib/apt/lists/*
WORKDIR /mapoteca
COPY . ./
RUN bash mantenimiento/probar-debian.sh
USER 65534:65534
CMD ["bash"]
