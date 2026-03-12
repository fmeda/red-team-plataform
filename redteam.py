
import argparse
import os
from core.database import init_db
from modules.network import scan_network
from modules.wifi import wifi_scan
from modules.iot import iot_discovery
from modules.ot import ot_scan

def check_root():
    if os.geteuid() != 0:
        print("Run this tool with root privileges")
        exit()

def main():
    parser = argparse.ArgumentParser(
        description="Enterprise Security Assessment Platform"
    )

    parser.add_argument("--network")
    parser.add_argument("--wifi")
    parser.add_argument("--iot")
    parser.add_argument("--ot")

    args = parser.parse_args()

    init_db()
    check_root()

    if args.network:
        print(scan_network(args.network))

    if args.wifi:
        print(wifi_scan(args.wifi))

    if args.iot:
        print(iot_discovery(args.iot))

    if args.ot:
        print(ot_scan(args.ot))

if __name__ == "__main__":
    main()
