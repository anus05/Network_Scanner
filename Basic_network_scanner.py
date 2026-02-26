import socket

target = input("Enter target IP address or Domain Name: ")

print("\nScanning Target:", target)
print("\nPlease wait.....\n")

for port in range(1,101):

    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)

    try:
        s.connect((target, port))
        print(f"[OPEN] Port {port}")

    except:
        pass

    finally:
        s.close()

print("\nScan Completed")