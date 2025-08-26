# 🔍 Python Port Scanner

This project is a command-line network scanning tool written in Python. It supports various scan types and provides detailed output for network reconnaissance tasks.

## 🚀 Features

* **Scan Types:** Supports TCP, ARP, and ICMP scans.
* **Flexible Targeting:** Scan a single IP address, an IP range (e.g., `192.168.100.10-192.168.100.20`), or an entire subnet using CIDR notation (e.g., `192.168.100.0/28`).
* **Customizable Port Range:** For TCP scans, specify a single port or a range of ports.
* **Detailed Output:** Prints open ports and active hosts to the terminal and saves a detailed log to `scanner.log`.
* **Docker Test Environment:** Includes a self-contained Docker lab for safe, local testing without impacting the host network.

## 🛠️ Local Setup Instructions

### 1️⃣ Clone the Repository

```bash
git clone [https://github.com/your-username/port_scanner.git](https://github.com/your-username/port_scanner.git)
cd port_scanner
2️⃣ Create and Activate a Virtual Environment
🔹 macOS / Linux:
Bash

python3 -m venv venv
source venv/bin/activate
🔹 Windows (CMD):
DOS

python -m venv venv
venv\Scripts\activate.bat
3️⃣ Install Dependencies
The project relies on scapy, colorama, and other standard Python libraries.

Bash

pip install -r requirements.txt
▶️ Running the Scanner Locally
Bash

python3 run_scanner.py
You will be prompted to provide the following inputs:

Scan type: tcp, arp, or icmp

Target: a single IP, a range of IPs, or a subnet (CIDR notation)

Port range: only required for TCP scans (e.g., 22-80, 443)

📟 Example Commands
ICMP Example:

Scan type: icmp
Target: 192.168.100.0/28
ARP Example (requires admin privileges):

Bash

sudo python3 run_scanner.py
Scan type: arp
Target: 192.168.100.0/24


👥 Code Contributions
This project was a collaborative effort. The following outlines the primary contributions:

My Contribution (port_scanner_jay.py)
validate_ip_range: A function for basic validation of CIDR notation.

validate_ports: Ensures that a list of ports are valid integers within the standard range.

arp_scan: Performs an ARP request to discover all active hosts on a given subnet.

syn_scan: Executes a SYN scan on a list of target ports for a single IP, identifying open ports.

get_user_input: Handles the user prompts for IP range and port range, including basic input validation.

Main execution block (if __name__ == "__main__":): Orchestrates the scanning process by first performing an ARP scan to find active hosts, then iterating through each host to perform a TCP SYN scan on the specified ports.

Other Group Members' Contributions
run_scanner.py: The main entry point for the application. It handles the initial user interface, validates input, and directs the program flow to the correct scanning module (arp_scan, icmp_scan, or tcp_scan).

logger.py: A utility module for setting up a consistent logging system. It configures a logger that outputs messages to both the console and a file named scanner.log.

network_scanner.py: Implements the ARP and ICMP scanning logic using the scapy library. It includes error handling for permission issues and other exceptions.

port_scanner.py: Contains the core logic for the TCP SYN scan. It uses a ThreadPoolExecutor to perform multithreaded port scanning for improved speed, and includes a rate-limiting mechanism.

scanner_utils.py: A helper module that centralizes input parsing and validation logic, including parsing of IP addresses, CIDR notation, and port ranges.

🐳 Docker Test Environment
A self-contained Docker lab is included for easy testing without affecting your local network.

Container       Role              IP Address       Details
scanner         Scanner CLI       192.168.100.20   Runs this scanner
remote-host     HTTP test server  192.168.100.10   Port 8000 open
remote-host-2   HTTP test server  192.168.100.11   Port 8080 open

Export to Sheets
🧱 Build Docker Images
From the project root:

Bash

docker compose build
▶️ Start Containers
Bash

docker compose up -d
🚫 Stop Containers
Bash

docker compose down
