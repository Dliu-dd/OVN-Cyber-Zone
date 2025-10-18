FROM ubuntu:20.04

ENV DEBIAN_FRONTEND=noninteractive

RUN apt update && apt install -yq net-tools iputils-ping iproute2 curl dnsutils expect

RUN apt-get update && apt install -yq nmap patator hping3 git python3 python3-pip


RUN git clone https://github.com/R3DHULK/HULK.git ~/HULK && \
    cd ~/HULK && \
    python3 -m pip install -r requirements.txt

RUN apt-get clean && rm -rf /var/lib/apt/lists/*

COPY ./wordlist.txt /root

CMD ["sleep", "infinity"]
