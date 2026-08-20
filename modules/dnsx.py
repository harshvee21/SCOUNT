import subprocess


def run_dnsx(input_file, output_file):

    print("\n[*] Running DNSX...")
    print("[*] Resolving discovered subdomains...\n")

    command = [
        "dnsx",
        "-l", input_file,
        "-silent",
        "-a",
        "-resp",
        "-o", output_file
    ]

    try:

        result = subprocess.run(
            command,
            text=True,
            check=False
        )

    except FileNotFoundError:

        print("[ERROR] DNSX was not found.")
        return False

    except KeyboardInterrupt:

        print("\n[WARNING] DNSX interrupted.")
        return False

    if result.returncode != 0:

        print("[ERROR] DNSX failed.")
        return False

    return True
