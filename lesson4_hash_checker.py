# Lesson 4: Hash Checker - File Integrity
# File badli to nahi? Hash se pata karo
# Chalao: python3 lesson4_hash_checker.py
import hashlib

print("=== AYUSH HACKLAB - Lesson 4: Hash Checker ===\n")

def file_hash(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while chunk := f.read(8192):
            h.update(chunk)
    return h.hexdigest()

# 1. Apni lesson file ka hash
path = "lesson1_ip_checker.py"
digest = file_hash(path)
print(f"File  : {path}")
print(f"SHA256: {digest}\n")

# 2. Text ka hash (password aise hi store hote hain - hash me, plain nahi)
text = input("Koi word likho, uska hash banata hu: ")
print(f"'{text}' ka SHA256: {hashlib.sha256(text.encode()).hexdigest()}")
print("\nEk letter bhi badla to poora hash badal jayega - try karke dekho!")
print("SOC me hash se malware pehchante hain aur file tampering pakadte hain.")
