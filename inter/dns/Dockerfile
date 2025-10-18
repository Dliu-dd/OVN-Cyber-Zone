FROM ubuntu/bind9:9.18-24.04_beta

RUN apt update && apt install -yq net-tools iputils-ping iproute2 curl dnsutils expect

COPY ./named.conf.local /etc/bind/
COPY ./named.conf.options /etc/bind/
COPY ./empty /var/cache/bind/
COPY ./hackmd.com /var/cache/bind/

CMD ["sleep", "infinity"]
