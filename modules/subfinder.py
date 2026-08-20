import subprocess


def run_subfinder(target):
    """
    Run Subfinder against the target domain.
    Returns a list of discovered subdomains.
    """

    print("\n[*] Running Subfinder...")

    command = [
        "subfinder",
        "-d",
        target,
        "-silent"
    ]

    result = subprocess.run(
        command,
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        print("[ERROR] Failed to execute Subfinder.")
        return []

    return result.stdout.splitlines()