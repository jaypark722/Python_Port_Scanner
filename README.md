# 🔍 Python Port Scanner

This project is a command-line network scanning tool written in Python. It supports various scan types and provides detailed output for network reconnaissance tasks.

## 🚀 Features

* **Scan Types:** Supports TCP, ARP, and ICMP scans.
* **Flexible Targeting:** Scan a single IP address, an IP range (e.g., `192.168.100.10-192.168.100.20`), or an entire subnet using CIDR notation (e.g., `192.168.100.0/28`).
* **Customizable Port Range:** For TCP scans, specify a single port or a range of ports.
* **Detailed Output:** Prints open ports and active hosts to the terminal and saves a detailed log to `scanner.log`.
* **Docker Test Environment:** Includes a self-contained Docker lab for safe, local testing without impacting the host network.