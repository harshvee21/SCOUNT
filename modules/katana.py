import subprocess


def run_katana(httpx_file, output_file):

    print("[*] Preparing URLs for Katana...")

    try:

        # HTTPX output contains:
        # https://example.com [200] [Title]
        #
        # Katana needs only:
        # https://example.com

        clean_urls = []

        with open(httpx_file, "r") as file:

            for line in file:

                line = line.strip()

                if not line:
                    continue

                url = line.split()[0]

                if url.startswith("http://") or url.startswith("https://"):
                    clean_urls.append(url)

        if not clean_urls:

            print("[ERROR] No valid URLs found for Katana.")
            return False

        # Temporary input file
        temp_file = httpx_file + ".katana_input"

        with open(temp_file, "w") as file:

            for url in clean_urls:
                file.write(url + "\n")

        print(
            f"[+] {len(clean_urls)} URLs prepared for Katana."
        )

        result = subprocess.run(
            [
                "katana",
		"-list",
		temp_file,
		"-silent",
		"-d", "1",
		"-timeout", "5",
		"-c", "10",
		"-o",
		output_file
            ],
            capture_output=True,
            text=True
        )

        # Remove temporary file
        subprocess.run(
            ["rm", "-f", temp_file]
        )

        if result.returncode != 0:

            print("[ERROR] Katana failed.")

            if result.stderr:
                print(result.stderr)

            return False

        print(
            f"[+] Katana results saved to: "
            f"{output_file}"
        )

        return True

    except FileNotFoundError:

        print(
            "[ERROR] Katana not found. "
            "Make sure Katana is installed and available in PATH."
        )

        return False

    except Exception as error:

        print(f"[ERROR] Katana error: {error}")

        return False
