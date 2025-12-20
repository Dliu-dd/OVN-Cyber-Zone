FROM nginx:stable

ENV DEBIAN_FRONTEND=noninteractive
RUN apt update
RUN apt install -yq net-tools iputils-ping iproute2 curl dnsutils expect
RUN apt clean && rm -rf /var/lib/apt/lists/*

COPY ./src /usr/share/nginx/html
COPY ./nginx.conf /etc/nginx/nginx.conf

CMD ["sleep", "infinity"]
