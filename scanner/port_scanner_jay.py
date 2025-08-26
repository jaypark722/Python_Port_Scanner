from scapy.all import ARP, Ether, IP, TCP, srp, sr1
import sys  # For exiting the script gracefully

def validate_ip_range(ip_range):
    # VERY basic validation — checks if there’s a slash in CIDR notation
    if "/" not in ip_range:
        print("Error: IP range must be in CIDR format like '192.168.1.0/24'")
        return False
    return True

def validate_ports(ports):
    for port in ports:
        if not isinstance(port, int) or port < 1 or port > 65535:
            print(f"Error: Invalid port number {port}. Must be 1-65535.")
            return False
    return True

def arp_scan(ip_range):
    print(f"Scanning network {ip_range} for active hosts...")
    try:
        arp_request = Ether(dst="ff:ff:ff:ff:ff:ff") / ARP(pdst=ip_range)
        answered, _ = srp(arp_request, timeout=3, verbose=0)
    except PermissionError:
        print("Error: You need to run this script with administrative/root privileges.")
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error during ARP scan: {e}")
        sys.exit(1)

    active_hosts = []
    for sent, received in answered:
        print(f"Host found: {received.psrc}")
        active_hosts.append(received.psrc)
    return active_hosts

def syn_scan(ip, ports):
    open_ports = []
    for port in ports:
        print(f"Scanning {ip}:{port}...")
        pkt = IP(dst=ip) / TCP(dport=port, flags="S")
        try:
            resp = sr1(pkt, timeout=0.5, verbose=0)
        except PermissionError:
            print("Error: You need to run this script with administrative/root privileges.")
            sys.exit(1)
        except Exception as e:
            print(f"Unexpected error scanning port {port} on {ip}: {e}")
            continue  # Skip to next port

        if resp is None:
            print(f"Port {port}: No response (filtered or closed)")
        elif resp.haslayer(TCP) and resp.getlayer(TCP).flags == 0x12:
            print(f"Port {port}: Open")
            open_ports.append(port)
            rst_pkt = IP(dst=ip) / TCP(dport=port, flags="R")
            sr1(rst_pkt, timeout=0.5, verbose=0)
        else:
            print(f"Port {port}: Closed or filtered")
    return open_ports

def get_user_input():
    while True:
        ip_range = input("Enter target IP range (CIDR, e.g. 192.168.1.0/24): ")
        if validate_ip_range(ip_range):
            break
        print("Invalid IP range format. Try again.")

    while True:
        ports_input = input("Enter ports to scan (comma separated, e.g. 22,80,443): ")
        try:
            ports = [int(p.strip()) for p in ports_input.split(",")]
        except ValueError:
            print("Ports must be integers. Try again.")
            continue
        if validate_ports(ports):
            break
        print("Invalid port numbers detected. Try again.")

    return ip_range, ports

if __name__ == "__main__":
    target_network, ports_to_scan = get_user_input()

    # Validate inputs before scanning
    if not validate_ip_range(target_network):
        sys.exit(1)
    if not validate_ports(ports_to_scan):
        sys.exit(1)

    try:
        print(f"Step 1: Scanning network {target_network} for active hosts using ARP...")
        active_hosts = arp_scan(target_network)

        if active_hosts:
            print("\nStep 2: Performing TCP SYN scan on active hosts...")
            results = {}

            for host in active_hosts:
                print(f"\nScanning ports on {host}...")
                open_ports = syn_scan(host, ports_to_scan)
                results[host] = open_ports
                if open_ports:
                    print(f"Open ports on {host}: {open_ports}")
                else:
                    print(f"No open ports found on {host} among the scanned ports.")

            print("\n--- Scan Results ---")
            for ip, open_ports_list in results.items():
                print(f"IP: {ip}, Open Ports: {open_ports_list}")
        else:
            print("No active hosts found on the network using ARP.")
    except KeyboardInterrupt:
        print("\nScan interrupted by user. Exiting.")
        sys.exit(0)