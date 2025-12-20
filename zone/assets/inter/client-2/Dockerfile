FROM ubuntu:22.04


ENV DEBIAN_FRONTEND=noninteractive
RUN apt update
RUN apt install -yq net-tools iputils-ping iproute2 curl dnsutils expect sudo wget python3-pip
RUN apt clean && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY ./src /app
RUN pip3 install -r requirements.txt

CMD ["sleep", "infinity"]
