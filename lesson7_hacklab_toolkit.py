# Lesson 7: HackLab Toolkit - Capstone
# Saare tools ek menu me
# Chalao: python3 lesson7_hacklab_toolkit.py
import hashlib
import socket

def ip_checker():
    domain = input("Domain: ")
    try:
        print(f"{domain} -> {socket.gethostbyname(domain)}")
    except socket.gaierror:
        print("Domain nahi mila")

def port_scanner():
    print("Apne Mac (127.0.0.1) ke ports scan kar raha hu...")
    for port in [21, 22, 23, 25, 53, 80, 443, 445, 3306, 3389, 5432, 8000, 8080]:
        s = socket.socket()
        s.settimeout(0.5)
        if s.connect_ex(("127.0.0.1", port)) == 0:
            print(f"  [+] {port} OPEN")
        s.close()

def hash_text():
    text = input("Text: ")
    print(hashlib.sha256(text.encode()).hexdigest())

def my_info():
    print(f"Hostname: {socket.gethostname()}")
    print(f"Local IP: {socket.gethostbyname(socket.gethostname())}")

while True:
    print("\n=== AYUSH HACKLAB TOOLKIT ===")
    print("1. IP Checker")
    print("2. Port Scanner (localhost)")
    print("3. Hash banao")
    print("4. Meri info")
    print("0. Exit")
    choice = input("\nChoice likho: ")
    if choice == "1": ip_checker()
    elif choice == "2": port_scanner()
    elif choice == "3": hash_text()
    elif choice == "4": my_info()
    elif choice == "0":
        print("Bye Ayush, hacklab band!")
        break
    else:
        print("Galat choice, 0-4 me se likho")
