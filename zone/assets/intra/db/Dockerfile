FROM ubuntu/mysql:8.0-22.04_beta

ENV DEBIAN_FRONTEND=noninteractive
RUN apt update
RUN apt install -yq net-tools iputils-ping iproute2 curl dnsutils expect
RUN apt clean && rm -rf /var/lib/apt/lists/*

CMD ["sleep", "infinity"]
