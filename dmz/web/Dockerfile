FROM nginx:stable

RUN apt update && apt install -yq net-tools iputils-ping iproute2 curl dnsutils expect

COPY ./src /usr/share/nginx/html
COPY ./nginx.conf /etc/nginx/nginx.conf

CMD ["sleep", "infinity"]
