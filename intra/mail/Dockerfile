FROM ubuntu:22.04

RUN apt update && apt install -yq net-tools iputils-ping iproute2 curl dnsutils

RUN DEBIAN_FRONTEND=noninteractive apt install -yq expect

RUN DEBIAN_FRONTEND=noninteractive echo "postfix postfix/mailname string project.com" | debconf-set-selections && \
    echo "postfix postfix/main_mailer_type string 'Internet Site'" | debconf-set-selections && \
    apt -yq install postfix dovecot-core dovecot-imapd dovecot-lmtpd

COPY ./ssl/mail.crt /etc/ssl/certs/
COPY ./ssl/mail.key /etc/ssl/private/

COPY ./postfix/* /etc/postfix/
RUN postmap /etc/postfix/virtual_mailbox

COPY ./dovecot/dovecot.conf ./dovecot/users /etc/dovecot
COPY ./dovecot/conf.d/* /etc/dovecot/conf.d/
RUN chmod 640 /etc/dovecot/users && chown root:dovecot /etc/dovecot/users
RUN adduser --system --home /var/vmail/ --uid 800 --group vmail

COPY ./entrypoint.sh /
RUN chmod +x /entrypoint.sh

CMD ["sleep", "infinity"]
