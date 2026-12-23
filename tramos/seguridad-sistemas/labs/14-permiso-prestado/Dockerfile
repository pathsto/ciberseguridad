# Para probar la clase con los paquetes de Debian 13. Quien estudia no lo necesita.
FROM debian:trixie-slim@sha256:faa19aad47c2bab02ff384beff2e98af8a452d6a089015a639b502e123d48979
RUN apt-get update \
    && apt-get install -y --no-install-recommends python3-jwt python3-cryptography \
    && rm -rf /var/lib/apt/lists/*
ENV PYTHON=/usr/bin/python3
WORKDIR /vivero
COPY *.py *.sh ./
USER 65534:65534
CMD ["bash"]
