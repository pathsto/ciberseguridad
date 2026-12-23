# Para quien mantiene la clase: Debian 13 con systemd. Quien estudia no lo necesita.
FROM debian:trixie-slim@sha256:faa19aad47c2bab02ff384beff2e98af8a452d6a089015a639b502e123d48979
RUN apt-get update \
    && apt-get install -y --no-install-recommends systemd systemd-sysv dbus libnss-systemd python3 curl sudo cron procps \
        util-linux passwd e2fsprogs openssh-server openssh-client strace less \
    && useradd -m -s /bin/bash -G sudo estudiante
WORKDIR /laboratorio
COPY . ./
RUN chmod -R a+rX /laboratorio
USER 65534:65534
CMD ["bash"]
