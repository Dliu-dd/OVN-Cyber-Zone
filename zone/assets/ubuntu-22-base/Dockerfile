FROM ubuntu:22.04

ENV DEBIAN_FRONTEND=noninteractive
RUN apt update

# basic tools
RUN apt install -yq fish tini vim vim-gtk3 python3 python3-pip gcc binutils nasm expect

# networking tools
RUN apt install -yq net-tools iputils-ping iproute2 dnsutils lsof wget curl traceroute tcpdump socat iputils-arping iptables

ENTRYPOINT ["/usr/bin/tini", "--"]
CMD ["sleep", "infinity"]
