
# Red Team Security Platform

Framework for security assessment of:

- Network Infrastructure
- Wireless Networks
- IoT Devices
- OT / Industrial Networks

## Usage

Network scan:
python3 redteam.py --network 192.168.1.0/24

WiFi scan:
sudo python3 redteam.py --wifi wlan0

IoT discovery:
sudo python3 redteam.py --iot 192.168.10.0/24

OT scan:
sudo python3 redteam.py --ot 10.0.0.0/24
