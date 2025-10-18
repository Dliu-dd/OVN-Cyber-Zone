FROM ubuntu:24.04

ENV DEBIAN_FRONTEND=noninteractive

RUN apt update && apt install -yq net-tools iputils-ping iproute2 curl dnsutils expect

RUN apt update && apt-get install -yq \
    sudo wget xfce4 xfce4-goodies xrdp dbus-x11 x11-xserver-utils

RUN apt install -yq x11-utils libgtk-3-0 libxt6

RUN wget -O /tmp/firefox.tar.xz "https://download.mozilla.org/?product=firefox-latest-ssl&os=linux64-aarch64&lang=en-US" && \
    tar -xf tmp/firefox.tar.xz -C /opt/ && \
    ln -s /opt/firefox/firefox /usr/bin/firefox

RUN apt-get clean && rm -rf /var/lib/apt/lists/*

COPY ./mail.crt /usr/local/share/ca-certificates/
RUN update-ca-certificates

RUN useradd -m -s /bin/bash user && \
    echo "user:user" | chpasswd && \
    adduser user sudo

RUN echo "#!/bin/bash" > /etc/xrdp/startwm.sh && \
    echo "startxfce4" >> /etc/xrdp/startwm.sh && \
    chmod +x /etc/xrdp/startwm.sh

RUN sed -i 's/3389/3389/g' /etc/xrdp/xrdp.ini

EXPOSE 3389

CMD ["sleep", "infinity"]
# /etc/init.d/dbus start && /usr/sbin/xrdp-sesman && /usr/sbin/xrdp -nodaemon
