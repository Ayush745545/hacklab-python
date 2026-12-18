# Lesson 2: Port Scanner - Python for Hacking
# SIRF apne computer (127.0.0.1) par chalao
# Chalao: python3 lesson2_port_scanner.py
import socket

print("=== AYUSH HACKLAB - Lesson 2: Port Scanner ===")

target = "127.0.0.1"  # tumhara apna Mac (localhost)
ports = [21, 22, 23, 25, 53, 80, 443, 445, 3306, 3389, 5432, 8000, 8080]
services = {21:"FTP",22:"SSH",23:"Telnet",25:"SMTP",53:"DNS",80:"HTTP",443:"HTTPS",445:"SMB",3306:"MySQL",3389:"RDP",5432:"PostgreSQL",8000:"HTTP-Alt",8080:"HTTP-Alt"}

print(f"Scanning {target} ...\n")
open_ports = []

for port in ports:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.5)
    result = s.connect_ex((target, port))  # 0 matlab port OPEN
    if result == 0:
        print(f"[+] Port {port} OPEN  ({services.get(port, 'unknown')})")
        open_ports.append(port)
    s.close()

print(f"\nScan complete. Open ports: {open_ports if open_ports else 'koi nahi - Mac secure hai!'}")
print("Yehi kaam nmap karta hai, bas Python se khud banaya.")
