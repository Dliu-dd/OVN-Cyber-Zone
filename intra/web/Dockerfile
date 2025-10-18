FROM ubuntu:22.04

RUN apt update && apt install -yq net-tools iputils-ping iproute2 curl dnsutils python3-pip python3-venv

RUN DEBIAN_FRONTEND=noninteractive apt install -yq expect tzdata

ENV VIRTUAL_ENV=/opt/venv
RUN python3 -m venv $VIRTUAL_ENV
ENV PATH="$VIRTUAL_ENV/bin:$PATH"

WORKDIR /app
COPY . /app
RUN pip install --upgrade pip && pip install -r requirements.txt

CMD ["sleep", "infinity"]
