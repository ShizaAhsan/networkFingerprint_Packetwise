from scapy.all import sniff
from collections import deque
import threading

packet_buffer = deque(maxlen=300)
running = False

def process_packet(packet):
    if packet.haslayer("IP"):
        proto = "OTHER"
        if packet.haslayer("TCP"):
            proto = "TCP"
        elif packet.haslayer("UDP"):
            proto = "UDP"

        packet_buffer.append({
            "src": packet["IP"].src,
            "dst": packet["IP"].dst,
            "proto": proto,
            "length": len(packet),
            "time": packet.time
        })

def start_sniffing():
    global running
    running = True
    sniff(prn=process_packet, store=False, stop_filter=lambda x: not running)

def stop_sniffing():
    global running
    running = False