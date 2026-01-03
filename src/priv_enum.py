
import subprocess, os, time

LOG = "logs/scan_results.txt"

def write_log(text):
    with open("logs/scan_results.txt", "a") as out:
        out.write(text + "\n")

write_log("[*] Starting scan...\n")
write_log("== System Info ==\n")

 
write_log(run_cmd("uname -a") + "\n")
out.write(run_cmd("cat /etc/os-release") + "\n")

out.write("== SUID/SGID ==\n")
out.write(run_cmd("find / -perm /4000 -type f 2>/dev/null") + "\n")

out.write("== World Writable ==\n")
out.write(run_cmd("find / -writable -type d 2>/dev/null") + "\n")

out.write("== Critical Permissions ==\n")
out.write(run_cmd("ls -la /etc/passwd /etc/shadow") + "\n")

out.write("== Sudo Configuration ==\n")
out.write(run_cmd("sudo -l") + "\n")

print("[*] Scan complete. Output in logs/scan_results.txt")
