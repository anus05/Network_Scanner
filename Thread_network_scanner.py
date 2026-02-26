import socket
from concurrent.futures import ThreadPoolExecutor


print("========== MINI NMAP SCANNER ==========")

target = input("Enter Target IP or Domain: ")

start_port = int(input("Start Port: "))
end_port = int(input("End Port: "))

open_ports = []

print("\nScanning Target:", target)
print("Please wait...\n")


# -------------------------------
# Banner Grabbing Function
# -------------------------------
def grab_banner(ip, port):
    try:
        s = socket.socket()
        s.settimeout(2)
        s.connect((ip, port))

        if port == 80 or port == 8080:
            request = f"GET / HTTP/1.1\r\nHost:{ip}\r\n\r\n"
            s.send(request.encode())

        banner = s.recv(4096).decode(errors="ignore")

        # Extract only Server line
        for line in banner.split("\n"):
            if "Server:" in line:
                return line.strip()

        return "HTTP Service"

    except:
        return "Unknown Service"


# -------------------------------
# Port Scanning Function
# -------------------------------
def scan_port(port):

    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)

    try:
        s.connect((target, port))

        banner = grab_banner(target, port)

        print(f"[OPEN] Port {port}")
        print(f" Service: {banner}\n")

        open_ports.append((port, banner))

    except:
        pass

    finally:
        s.close()


# -------------------------------
# Multithreaded Scanning
# -------------------------------
with ThreadPoolExecutor(max_workers=100) as executor:
    executor.map(scan_port, range(start_port, end_port + 1))


# -------------------------------
# Report Generation
# -------------------------------
report_file = "scan_report.txt"

with open(report_file, "w") as report:

    report.write("=========== MINI NMAP REPORT ===========\n\n")
    report.write(f"Target: {target}\n")
    report.write(f"Ports Scanned: {start_port}-{end_port}\n\n")

    if len(open_ports) == 0:
        report.write("No open ports found.\n")
    else:
        report.write("OPEN PORTS & SERVICES:\n\n")

        for port, banner in open_ports:
            report.write(f"Port {port} -> {banner}\n")

print("\n✅ Scan Completed!")
print("📄 Report saved as:", report_file)