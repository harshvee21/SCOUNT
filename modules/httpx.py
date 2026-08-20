import subprocess


def run_httpx(input_file, output_file):

    print("\n[*] Running HTTPX...")
    print("[*] Checking discovered subdomains...\n")

    command = [
        "httpx",
        "-l", input_file,
        "-silent",
        "-status-code",
        "-title",
        "-timeout", "3",
        "-retries", "1",
        "-threads", "100",
        "-o", output_file
    ]

    try:

        result = subprocess.run(
            command,
            text=True,
            check=False
        )

    except FileNotFoundError:

        print("[ERROR] ProjectDiscovery HTTPX was not found.")
        return False

    except KeyboardInterrupt:

        print("\n[WARNING] HTTPX interrupted.")
        return False

    if result.returncode != 0:

        print("[ERROR] HTTPX failed.")
        return False

    return True
