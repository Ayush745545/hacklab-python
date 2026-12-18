# Lesson 1: IP Checker - Python for Hacking
# Chalao: python3 lesson1_ip_checker.py
import socket

print("=== AYUSH HACKLAB - Lesson 1 ===")

# 1. Apna hostname aur IP
hostname = socket.gethostname()
my_ip = socket.gethostbyname(hostname)
print(f"Hostname : {hostname}")
print(f"Mera IP  : {my_ip}")

# 2. Kisi website ka IP nikalo (DNS lookup)
domain = input("\nDomain likho (jaise google.com): ")
try:
    ip = socket.gethostbyname(domain)
    print(f"{domain} ka IP hai: {ip}")
except socket.gaierror:
    print("Domain nahi mila - spelling check karo")

print("\nLesson 1 complete! Yehi DNS lookup hai jo 'dns' command karta tha.")
