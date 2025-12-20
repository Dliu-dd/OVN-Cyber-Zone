# OVN Cyber Zone

## Topology

![](./images/topology.png)

## Prepare

- OVN
  ```shell
  sudo apt install -yq openvswitch-switch ovn-common ovn-host ovn-central

  sudo ovn-nbctl set-connection ptcp:6641:0.0.0.0
  sudo ovs-vsctl set Open_vSwitch . external_ids:ovn-bridge=br-int external_ids:ovn-remote=unix:/var/run/ovn/ovnsb_db.sock external_ids:ovn-encap-type=vxlan external_ids:ovn-encap-ip=127.0.0.1
  ```
- Poetry
  ```shell
  poetry lock
  poetry install
  ```
- Docker image
  ```shell
  poetry run setup
  ```

## Run

- OVN Cyber Zone
  ```shell
  poetry run zone
  ```
- Visual Agent (run when the OVN Cyber Zone startup completed)
  ```shell
  cd visual
  docker compose up -d
  sudo su
  ../.venv/bin/python3 agent.py
  ```

## Test

- Intra Client
  1. Open Remmina
  2. Type in 172.19.0.2:3389
  3. Use `user` / `user` to login
  4. Test internal web (DNS, DB, MFA) / internal mail (Postfix, Dovecot) / company's web (DNS) / data leakage (Internet)
- Inter Client 1 & 2
  1. Run `./shell.sh client-1` or `./shell.sh client-2`
  2. Run `python3 client.py` in container
  3. Ping `192.168.0.1`
