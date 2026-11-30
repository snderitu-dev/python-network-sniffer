import os
import time
from colorama import init, Fore, Style
from scapy.all import sniff, IP, TCP, UDP, ICMP

init(autoreset=True)

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

# Statistics dictionary
stats = {
    "total_packets": 0,
    "tcp": 0,
    "udp": 0,
    "icmp": 0,
    "other": 0
}

def process_packet(packet):
    """This function runs every time a packet is captured."""
    global stats
    stats["total_packets"] += 1

    # Check if the packet has an IP layer
    if IP in packet:
        src_ip = packet[IP].src
        dst_ip = packet[IP].dst

        protocol_name = "OTHER"
        protocol_color = Fore.YELLOW

        # Check what transport layer protocol is being used
        if TCP in packet:
            protocol_name = "TCP"
            protocol_color = Fore.GREEN
            stats["tcp"] += 1
            info = f"Port: {packet[TCP].sport} -> {packet[TCP].dport}"

        elif UDP in packet:
            protocol_name = "UDP"
            protocol_color = Fore.BLUE
            stats["udp"] += 1
            info = f"Port: {packet[UDP].sport} -> {packet[UDP].dport}"

        elif ICMP in packet:
            protocol_name = "ICMP (Ping)"
            protocol_color = Fore.MAGENTA
            stats["icmp"] += 1
            info = "Echo Request/Reply"

        else:
            stats["other"] += 1
            info = "Unknown Payload"

        # Format and print the packet info
        print(f"{Fore.WHITE}[{stats['total_packets']}] {protocol_color}{protocol_name:<12} | {src_ip:<15} -> {dst_ip:<15} | {Fore.LIGHTBLACK_EX}{info}")

        # Every 20 packets, show a summary
        if stats["total_packets"] % 20 == 0:
            print_summary()

def print_summary():
    """Prints a summary of the captured traffic."""
    print("\n" + Fore.CYAN + "="*70)
    print(Fore.CYAN + "                     📊 NETWORK TRAFFIC SUMMARY 📊")
    print(Fore.CYAN + "="*70)
    print(f" Total Packets: {stats['total_packets']}")
    print(f" TCP Packets:   {Fore.GREEN}{stats['tcp']}")
    print(f" UDP Packets:   {Fore.BLUE}{stats['udp']}")
    print(f" ICMP Packets:  {Fore.MAGENTA}{stats['icmp']}")
    print(f" Other:         {Fore.YELLOW}{stats['other']}")
    print(Fore.CYAN + "="*70 + "\n")

def main():
    clear_screen()
    print(Fore.MAGENTA + "="*70)
    print(Fore.CYAN + "         🕵️‍♀️ CYBER-SECURITY PACKET SNIFFER v1.0 🕵️‍♀️")
    print(Fore.MAGENTA + "="*70)
    print(Fore.WHITE + "This tool will capture network packets on your machine.")
    print(Fore.WHITE + "Press Ctrl+C at any time to stop capturing and view the final report.")
    print(Fore.MAGENTA + "="*70)

    print(Fore.YELLOW + "\n[*] Starting packet capture in 3 seconds...")
    time.sleep(1)
    print(Fore.YELLOW + "[*] 2...")
    time.sleep(1)
    print(Fore.YELLOW + "[*] 1...")
    time.sleep(1)
    print(Fore.GREEN + "[+] Sniffing started! Open a website in your browser to generate traffic.\n")

    try:
        # Sniff packets. prn=process_packet tells it what function to run for every packet
        # count=100 means it will stop after 100 packets, set to 0 for infinite.
        sniff(prn=process_packet, store=False, count=0)
    except PermissionError:
        print(Fore.RED + "\n❌ ERROR: Permission Denied.")
        print(Fore.RED + "You MUST run this script as Administrator to capture raw network traffic.")
    except KeyboardInterrupt:
        print(Fore.CYAN + "\n\n[*] Capture stopped by user.")
        print_summary()

if __name__ == "__main__":
    main()