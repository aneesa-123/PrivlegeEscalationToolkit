#!/bin/bash
echo "[*] SUID/SGID Binary Scan"
find / -perm /4000 -type f 2>/dev/null

