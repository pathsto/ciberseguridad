# Para quien mantiene la clase: hace la práctica en Debian 13. Quien estudia no lo necesita.
FROM debian:trixie-slim@sha256:faa19aad47c2bab02ff384beff2e98af8a452d6a089015a639b502e123d48979
RUN apt-get update \
    && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
        krb5-kdc krb5-admin-server krb5-user python3-gssapi iproute2 \
    && rm -rf /var/lib/apt/lists/*
WORKDIR /mareas
COPY . ./
RUN chmod -R a+rX /mareas
USER 65534:65534
CMD ["bash"]
