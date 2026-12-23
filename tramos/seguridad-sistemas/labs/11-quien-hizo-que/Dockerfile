# Para quien mantiene la clase: hace la práctica en una máquina virtual con Debian 13.
# Quien estudia no lo necesita. auditd necesita su propio kernel: un contenedor no alcanza.
FROM debian:trixie-slim@sha256:faa19aad47c2bab02ff384beff2e98af8a452d6a089015a639b502e123d48979 AS maquina
RUN apt-get update \
    && apt-get install -y --no-install-recommends systemd-sysv libpam-systemd dbus auditd sudo \
        openssh-server openssh-client python3 procps zstd linux-image-cloud-amd64 initramfs-tools \
    && rm -rf /var/lib/apt/lists/* /var/cache/apt/*
COPY . /laboratorio/
RUN EQUIPO_DESCARTABLE=si bash /laboratorio/maquina.sh preparar

FROM debian:trixie-slim@sha256:faa19aad47c2bab02ff384beff2e98af8a452d6a089015a639b502e123d48979 AS corrida
RUN apt-get update \
    && apt-get install -y --no-install-recommends qemu-system-x86 e2fsprogs
COPY --from=maquina / /raiz/
COPY maquina.sh ./
RUN bash maquina.sh correr

FROM debian:trixie-slim@sha256:faa19aad47c2bab02ff384beff2e98af8a452d6a089015a639b502e123d48979
RUN apt-get update && apt-get install -y --no-install-recommends python3 && rm -rf /var/lib/apt/lists/*
WORKDIR /laboratorio
COPY . ./
COPY --from=corrida /evidencia /evidencia
RUN chmod -R a+rX /laboratorio /evidencia
USER 65534:65534
CMD ["bash"]
