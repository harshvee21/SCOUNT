#!/usr/bin/env python3

import sys

from core.banner import show_banner
from core.validator import validate_target


show_banner()

if len(sys.argv) != 2:

    print("\nUsage:\n")
    print("python3 recon.py <domain>\n")
    print("Example:\n")
    print("python3 recon.py google.com")

    sys.exit()


target = sys.argv[1]

print("\n[*] Validating target...\n")

if validate_target(target):

    print("[+] Target :", target)

    print("\n[+] Target looks valid.")

    print("\n[*] Ready for Reconnaissance...")

else:

    print("[!] Invalid Domain.")

    sys.exit()