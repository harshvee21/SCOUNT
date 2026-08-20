#!/usr/bin/env python3

import sys
import os

from core.banner import show_banner
from core.validator import validate_target
from core.file_manager import create_output_folder

from modules.subfinder import run_subfinder
from modules.httpx import run_httpx
from modules.dnsx import run_dnsx
from modules.katana import run_katana

# =========================
# START SCOUNT
# =========================

show_banner()


# =========================
# CHECK ARGUMENTS
# =========================

if len(sys.argv) != 3:

    print("\nUsage:")
    print("  python3 recon.py <command> <target>")

    print("\nCommands:")
    print("  scan")
    print("  subdomains")
    print("  http")
    print("  dns")
    print("  ports")
    print("  full")

    print("\nExample:")
    print("  python3 recon.py scan example.com")

    sys.exit(1)


# =========================
# GET COMMAND + TARGET
# =========================

command = sys.argv[1]
target = sys.argv[2]


# =========================
# SUPPORTED COMMANDS
# =========================

valid_commands = [
    "scan",
    "subdomains",
    "http",
    "dns",
    "ports",
    "full"
]


if command not in valid_commands:

    print(f"\n[ERROR] Unknown command: {command}")

    print("\nAvailable commands:")

    for item in valid_commands:
        print(f"  {item}")

    sys.exit(1)


# =========================
# DISPLAY TARGET
# =========================

print(f"\n[*] Command : {command}")
print(f"[*] Target  : {target}")


# =========================
# VALIDATE TARGET
# =========================

print("\n[*] Validating target...")


if not validate_target(target):

    print("[ERROR] Invalid domain.")

    sys.exit(1)


print("[SUCCESS] Target is valid.")


# =========================
# SCAN COMMAND
# =========================

if command == "scan":

    print("\n[*] Starting SCOUNT reconnaissance...")


    # =========================
    # CREATE OUTPUT DIRECTORY
    # =========================

    output_folder = create_output_folder(target)

    print(
        f"[INFO] Output directory: "
        f"{output_folder}"
    )


    # ==================================================
    # STAGE 1 — SUBFINDER
    # ==================================================

    print("\n" + "=" * 60)
    print("STAGE 1 — SUBDOMAIN ENUMERATION")
    print("=" * 60)

    subdomains = run_subfinder(target)


    # Save subdomains

    subdomain_file = os.path.join(
        output_folder,
        "subdomains.txt"
    )


    with open(subdomain_file, "w") as file:

        for subdomain in subdomains:

            file.write(
                subdomain.strip() + "\n"
            )


    print(
        f"\n[SUCCESS] Found "
        f"{len(subdomains)} subdomains."
    )

    print(
        f"[INFO] Subdomains saved to: "
        f"{subdomain_file}"
    )


    # ==================================================
    # STAGE 2 — HTTPX
    # ==================================================

    print("\n" + "=" * 60)
    print("STAGE 2 — HTTP/HTTPS DISCOVERY")
    print("=" * 60)


    httpx_output = os.path.join(
        output_folder,
        "live_hosts.txt"
    )


    http_success = run_httpx(
        subdomain_file,
        httpx_output
    )


    if http_success:

        print(
            f"\n[SUCCESS] HTTP results saved to: "
            f"{httpx_output}"
        )

    else:

        print(
            "\n[ERROR] HTTPX stage failed."
        )
    # ==================================================
    # STAGE 3 — KATANA
    # ==================================================

    print("\n" + "=" * 60)
    print("STAGE 3 — WEB CRAWLING")
    print("=" * 60)

    katana_output = os.path.join(
        output_folder,
        "katana_urls.txt"
    )

    if http_success:

        katana_success = run_katana(
            httpx_output,
            katana_output
        )

        if katana_success:

            print(
                f"\n[SUCCESS] Katana results saved to: "
                f"{katana_output}"
            )

        else:

            print(
                "\n[ERROR] Katana stage failed."
            )

    else:

        print(
            "\n[ERROR] Skipping Katana because HTTPX failed."
        )


    # ==================================================
    # STAGE 4 — DNSX
    # ==================================================

    print("\n" + "=" * 60)
    print("STAGE 3 — DNS/IP RESOLUTION")
    print("=" * 60)


    dnsx_output = os.path.join(
        output_folder,
        "dns_results.txt"
    )


    dns_success = run_dnsx(
        subdomain_file,
        dnsx_output
    )


    if dns_success:

        print(
            f"\n[SUCCESS] DNS results saved to: "
            f"{dnsx_output}"
        )

    else:

        print(
            "\n[ERROR] DNSX stage failed."
        )


    # ==================================================
    # FINAL SUMMARY
    # ==================================================

    print("\n" + "=" * 60)
    print("SCOUNT SCAN COMPLETE")
    print("=" * 60)

    print("\n[+] Target:")
    print(f"    {target}")

    print("\n[+] Results:")

    print(
        f"    Subdomains : "
        f"{subdomain_file}"
    )

    print(
        f"    HTTP       : "
        f"{httpx_output}"
    )

    print(
        f"    DNS        : "
        f"{dnsx_output}"
    )

    print(
        f"    Katana     : "
        f"{katana_output}"
    )
    print("\n[+] Output directory:")
    print(f"    {output_folder}")

    print("\n[SUCCESS] Reconnaissance completed.")


# ==================================================
# OTHER COMMANDS — COMING LATER
# ==================================================

elif command == "subdomains":

    print(
        "\n[INFO] Standalone subdomain enumeration "
        "will be added in the next version."
    )


elif command == "http":

    print(
        "\n[INFO] Standalone HTTP reconnaissance "
        "will be added in the next version."
    )


elif command == "dns":

    print(
        "\n[INFO] Standalone DNS reconnaissance "
        "will be added in the next version."
    )


elif command == "ports":

    print(
        "\n[INFO] Port scanning will be added "
        "in a future version."
    )


elif command == "full":

    print(
        "\n[INFO] Full reconnaissance mode "
        "will be added after the individual "
        "modules are completed."
    )

