FROM ubuntu:20.04

ENV DEBIAN_FRONTEND=noninteractive
RUN apt update
RUN apt install -yq \
    net-tools iputils-ping iproute2 curl dnsutils expect \
    nmap patator hping3 git python3 python3-pip
RUN apt clean && rm -rf /var/lib/apt/lists/*

RUN git clone https://github.com/R3DHULK/HULK.git ~/HULK && \
    cd ~/HULK && \
    python3 -m pip install -r requirements.txt

COPY ./wordlist.txt /root

CMD ["sleep", "infinity"]
