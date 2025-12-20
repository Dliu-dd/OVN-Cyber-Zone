FROM ubuntu:22.04

ENV DEBIAN_FRONTEND=noninteractive
RUN apt update
RUN apt install -yq \
    net-tools iputils-ping iproute2 curl dnsutils expect \
    python3-pip python3-venv tzdata
RUN apt clean && rm -rf /var/lib/apt/lists/*

ENV VIRTUAL_ENV=/opt/venv
RUN python3 -m venv $VIRTUAL_ENV
ENV PATH="$VIRTUAL_ENV/bin:$PATH"

WORKDIR /app
COPY . /app
RUN pip install --upgrade pip && pip install -r requirements.txt

CMD ["sleep", "infinity"]
