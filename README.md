# 🕵️ Python Network Packet Sniffer

A Cybersecurity and Network Analysis tool built with Python and Scapy. This script captures live network packets traversing the host machine's network interface and analyzes their protocols in real-time.

## 🛠️ Technologies Used
* **Python 3**
* **Scapy** (for low-level packet manipulation and sniffing)
* **Colorama** (for color-coded terminal output)
* **Npcap** (Windows driver required for raw packet capture)

## ⚙️ Features
* **Real-time Packet Capture:** Sniffs packets directly from the network interface.
* **Protocol Analysis:** Differentiates and color-codes TCP (Green), UDP (Blue), and ICMP (Magenta) packets.
* **IP Address Extraction:** Displays the Source IP and Destination IP for every captured packet.
* **Port Inspection:** Extracts source and destination ports for TCP and UDP traffic.
* **Traffic Summary:** Automatically generates a summary report of total packets captured by protocol type every 20 packets.

## 🚀 How to Run
1. Clone this repository.
2. Install the required Python libraries:
   ```bash
   pip install scapy colorama
