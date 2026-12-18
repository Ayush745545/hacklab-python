# Lesson 3: Log Parser - SOC Analyst Skill
# Failed logins dhoondho, brute force pakdo
# Chalao: python3 lesson3_log_parser.py
import re
from collections import Counter

print("=== AYUSH HACKLAB - Lesson 3: Log Parser ===\n")

failed_ips = Counter()
failed_users = Counter()
success = 0

with open("sample_auth.log") as f:
    for line in f:
        if "Failed password" in line:
            ip = re.search(r"from (\d+\.\d+\.\d+\.\d+)", line).group(1)
            user = re.search(r"for (\w+) from", line).group(1)
            failed_ips[ip] += 1
            failed_users[user] += 1
        elif "Accepted password" in line:
            success += 1

print(f"Successful logins: {success}")
print(f"Failed logins    : {sum(failed_ips.values())}\n")

print("Failed attempts by IP:")
for ip, count in failed_ips.most_common():
    flag = "  <-- BRUTE FORCE ALERT!" if count >= 3 else ""
    print(f"  {ip}: {count} baar{flag}")

print("\nTarget kiye gaye usernames:")
for user, count in failed_users.most_common():
    print(f"  {user}: {count} baar")

print("\nSOC me yehi hota hai: log dekho, pattern pakdo, alert banao.")
