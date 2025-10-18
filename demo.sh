#!/bin/bash

openssl s_client -nocommands -quiet -connect mail.project.com:25 -starttls smtp
EHLO dd
AUTH LOGIN
echo -n alice | base64
MAIL FROM: alice@project.com
RCPT TO: bob@project.com
DATA
Subject: Hello World
From: alice@project.com
To: bob@project.com

Hello World

.

openssl s_client -nocommands -quiet -connect mail.project.com:143 -starttls imap
a LOGIN bob bob
a SELECT INBOX
a FETCH 1 BODY[HEADER]



docker images
docker ps
tree -I 'venv|__pycache__'

source venv/bin/activate
python3 zone.py

docker ps
docker logs intra-db
docker logs intra-web

./shell.sh
./shell.sh intra-client

nslookup project.com

curl -i http://project.com
curl -i http://project.com/login/
curl -i -X POST --data 'username=admin&password=adminadmin' http://project.com/login/

openssl s_client -nocommands -quiet -connect mail.project.com:25 -starttls smtp
EHLO dd
AUTH LOGIN
echo -n alice | base64
MAIL FROM: alice@project.com
RCPT TO: bob@project.com
DATA
Subject: Hello World
From: alice@project.com
To: bob@project.com

Hello World

.

openssl s_client -nocommands -quiet -connect mail.project.com:143 -starttls imap
a LOGIN bob bob
a SELECT INBOX
a FETCH 1 BODY[HEADER]
