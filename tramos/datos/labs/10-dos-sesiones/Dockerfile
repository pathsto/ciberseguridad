# Para probar el laboratorio con el PostgreSQL de Debian 13. Quien estudia no lo necesita.
FROM debian:trixie-slim@sha256:faa19aad47c2bab02ff384beff2e98af8a452d6a089015a639b502e123d48979
RUN apt-get update \
    && apt-get install -y --no-install-recommends postgresql python3 \
    && rm -rf /var/lib/apt/lists/* \
    && useradd --uid 1000 estudiante \
    && useradd --uid 1001 mantenimiento
WORKDIR /laboratorio
COPY *.py *.sh *.sql ./
COPY guardado ./guardado
USER 1000:1000
CMD ["bash"]
