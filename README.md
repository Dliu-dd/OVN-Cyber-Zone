# OVN Cyber Zone

## Topology

![](images/topology.png)

## Requirements

```bash
sudo apt install -y openvswitch-switch ovn-common ovn-host ovn-central

sudo ovn-nbctl set-connection unix:/var/run/ovn/ovnnb_db.sock
sudo ovs-vsctl set Open_vSwitch . \
    external_ids:ovn-bridge=br-int \
    external_ids:ovn-encap-type=vxlan \
    external_ids:ovn-encap-ip=<local IP> \
    external_ids:ovn-remote=unix:/var/run/ovn/ovnsb_db.sock
```

## Usage

- Install dependencies
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    pip3 install -r requirements.txt
    ```
- Run
    ```bash
    source venv/bin/activate
    python3 zone.py
    ```
