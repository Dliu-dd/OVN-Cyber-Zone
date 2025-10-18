FROM ubuntu:24.04

ENV DEBIAN_FRONTEND=noninteractive

RUN apt-get update && apt-get install -yq net-tools iputils-ping iproute2 curl dnsutils expect
RUN apt-get install -yq python3-pip
RUN apt-get clean && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY ./src /app
RUN pip3 install --break-system-packages -r requirements.txt

CMD ["sleep", "infinity"]
