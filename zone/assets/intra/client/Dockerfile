FROM ubuntu:22.04

ENV DEBIAN_FRONTEND=noninteractive
RUN apt update
RUN apt install -yq \
    net-tools iputils-ping iproute2 curl dnsutils expect sudo wget \
    xfce4 xfce4-goodies xfce4-terminal xrdp dbus-x11 x11-xserver-utils x11-utils libgtk-3-0 libxt6
RUN apt clean && rm -rf /var/lib/apt/lists/*

# RUN wget -O /tmp/firefox.tar.xz "https://download.mozilla.org/?product=firefox-latest-ssl&os=linux64-aarch64&lang=en-US" && \
RUN wget -O /tmp/firefox.tar.xz "https://download.mozilla.org/?product=firefox-latest-ssl&os=linux64&lang=en-US" && \
    tar -xf /tmp/firefox.tar.xz -C /opt/ && \
    ln -s /opt/firefox/firefox /usr/bin/firefox

COPY ./mail.crt /usr/local/share/ca-certificates/
RUN update-ca-certificates

RUN useradd -m -s /bin/bash user && \
    echo "user:user" | chpasswd && \
    adduser user sudo

RUN echo "#!/bin/bash" > /etc/xrdp/startwm.sh && \
    echo "unset DBUS_SESSION_BUS_ADDRESS" >> /etc/xrdp/startwm.sh && \
    echo "unset XDG_RUNTIME_DIR" >> /etc/xrdp/startwm.sh && \
    echo "startxfce4" >> /etc/xrdp/startwm.sh && \
    chmod +x /etc/xrdp/startwm.sh

RUN sed -i "s/3389/3389/g" /etc/xrdp/xrdp.ini

COPY ./entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

EXPOSE 3389
CMD ["sleep", "infinity"]
# /entrypoint.sh
