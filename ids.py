from scapy.all import sniff, IP, TCP, ICMP
from collections import defaultdict
import datetime

scan_counter = defaultdict(int)

print("Network IDS Started...")

def detect_packet(packet):

    if packet.haslayer(IP):

        src_ip = packet[IP].src

        # ICMP Detection
        if packet.haslayer(ICMP):
            print(f"[ALERT] ICMP Ping Detected from {src_ip}")

            with open("alerts.log", "a") as f:
                f.write(f"{datetime.datetime.now()} ICMP Alert: {src_ip}\n")

        # Port Scan Detection
        if packet.haslayer(TCP):
            scan_counter[src_ip] += 1

            if scan_counter[src_ip] > 20:

                print(f"[WARNING] Possible Port Scan: {src_ip}")

                with open("alerts.log", "a") as f:
                    f.write(
                        f"{datetime.datetime.now()} Port Scan Alert: {src_ip}\n"
                    )

sniff(prn=detect_packet, store=False)