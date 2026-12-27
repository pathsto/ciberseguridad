# Para quien mantiene la clase: Debian 13 con systemd. Quien estudia no lo necesita.
FROM debian:trixie-slim@sha256:faa19aad47c2bab02ff384beff2e98af8a452d6a089015a639b502e123d48979
RUN apt-get update \
    && apt-get install -y --no-install-recommends systemd systemd-sysv dbus libnss-systemd python3 procps iproute2 util-linux \
    && useradd -m -s /bin/bash estudiante
COPY escena.py /escena.py
RUN chmod 644 /escena.py
STOPSIGNAL SIGRTMIN+3
