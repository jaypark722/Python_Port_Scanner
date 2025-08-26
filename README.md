# 🔍 Python Port Scanner

This project is a command-line network scanning tool written in Python. It supports various scan types and provides detailed output for network reconnaissance tasks.

## 🚀 Features

- **Scan Types:** Supports TCP, ARP, and ICMP scans.  
- **Flexible Targeting:** Scan a single IP address, an IP range (e.g., `192.168.100.10-192.168.100.20`), or an entire subnet using CIDR notation (e.g., `192.168.100.0/28`).  
- **Customizable Port Range:** For TCP scans, specify a single port or a range of ports.  
- **Detailed Output:** Prints open ports and active hosts to the terminal and saves a detailed log to `scanner.log`.  
- **Docker Test Environment:** Includes a self-contained Docker lab for safe, local testing without impacting the host network.  

---

## 🛠️ Local Setup Instructions

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/port_scanner.git
cd port_scanner
2️⃣ Create and Activate a Virtual Environment
macOS / Linux:

bash
Copy
Edit
python3 -m venv venv
source venv/bin/activate
Windows (CMD):

dos
Copy
Edit
python -m venv venv
venv\Scripts\activate.bat
3️⃣ Install Dependencies
The project relies on scapy, colorama, and other standard Python libraries.

bash
Copy
Edit
pip install -r requirements.txt
▶️ Running the Scanner Locally
bash
Copy
Edit
python3 run_scanner.py
You will be prompted to provide the following inputs:

Scan type: tcp, arp, or icmp

Target: a single IP, a range of IPs, or a subnet (CIDR notation)

Port range: only required for TCP scans (e.g., 22-80,443)

📟 Example Commands
ICMP Example:

yaml
Copy
Edit
Scan type: icmp
Target: 192.168.100.0/28
ARP Example (requires admin privileges):

bash
Copy
Edit
sudo python3 run_scanner.py
yaml
Copy
Edit
Scan type: arp
Target: 192.168.100.0/24
👥 Code Contributions
This project was a collaborative effort. The following outlines the primary contributions:

My Contribution (port_scanner_jay.py)
validate_ip_range: Basic validation of CIDR notation.

validate_ports: Ensures that ports are valid integers within the standard range.

arp_scan: Performs an ARP request to discover all active hosts on a given subnet.

syn_scan: Executes a SYN scan on target ports for a single IP, identifying open ports.

get_user_input: Handles user prompts for IP range and port range, including basic input validation.

Main execution block (if __name__ == "__main__":): Orchestrates the scanning process by first performing an ARP scan to find active hosts, then iterating through each host to perform a TCP SYN scan.

Other Group Members' Contributions
run_scanner.py: Main entry point for the application. Handles initial user interface, validates input, and directs flow to the correct scanning module (arp_scan, icmp_scan, or tcp_scan).

logger.py: Utility for consistent logging to both console and scanner.log.

network_scanner.py: Implements ARP and ICMP scanning logic using scapy, with error handling.

port_scanner.py: Core logic for TCP SYN scanning. Uses ThreadPoolExecutor for multithreaded scanning and includes rate limiting.

scanner_utils.py: Helper module for parsing and validating IPs, CIDR notation, and port ranges.

🐳 Docker Test Environment
A self-contained Docker lab is included for safe testing without affecting your local network.

Container	Role	IP Address	Details
scanner	Scanner CLI	192.168.100.20	Runs this scanner
remote-host	Test server	192.168.100.10	Port 8000 open
remote-host-2	Test server	192.168.100.11	Port 8080 open

🧱 Build Docker Images
From the project root:

bash
Copy
Edit
docker compose build
▶️ Start Containers
bash
Copy
Edit
docker compose up -d
🚫 Stop Containers
bash
Copy
Edit
docker compose down