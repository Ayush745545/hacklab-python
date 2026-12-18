# Lesson 5: Subdomain Finder - Recon
# Certificate logs se subdomains dhoondho (passive recon, koi attack nahi)
# Chalao: python3 lesson5_subdomain_finder.py
import json
import urllib.request

print("=== AYUSH HACKLAB - Lesson 5: Subdomain Finder ===\n")

domain = input("Domain likho (jaise example.com): ").strip()
url = f"https://crt.sh/?q=%25.{domain}&output=json"
print(f"\n{domain} ke subdomains dhoondh raha hu...\n")

try:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    data = json.loads(urllib.request.urlopen(req, timeout=60).read())
    subs = sorted({name for entry in data for name in entry["name_value"].split("\n")})
    for s in subs[:30]:
        print(f"  [+] {s}")
    print(f"\nTotal {len(subs)} subdomains mile.")
except Exception as e:
    print(f"Error: {e} - crt.sh busy ho sakta hai, thodi der baad try karo")

print("\nRecon ka pehla step: target ki surface samjho, bina chhuye.")
