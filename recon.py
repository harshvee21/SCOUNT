#!/usr/bin/env python3

import sys

from core.banner import show_banner
from core.validator import validate_target

show_banner()

# Check number of arguments
if len(sys.argv) != 3:
    print("\nUsage:")
    print("python3 recon.py <command> <target>\n")
    print("Commands:")
    print("  scan")
    print("  subdomains")
    print("  http")
    print("  ports")
    print("  dns")
    print("  full")
    sys.exit()

command = sys.argv[1]
target = sys.argv[2]

# Supported commands
valid_commands = [
    "scan",
    "subdomains",
    "http",
    "ports",
    "dns",
    "full"
]

if command not in valid_commands:
    print(f"\n[ERROR] Unknown command: {command}")
    sys.exit()

print(f"\n[*] Command : {command}")

print(f"[*] Target  : {target}")

print("\n[*] Validating target...")

if not validate_target(target):
    print("[ERROR] Invalid domain.")
    sys.exit()

print("[SUCCESS] Target is valid.")

print("\n[*] Ready to execute:", command)
