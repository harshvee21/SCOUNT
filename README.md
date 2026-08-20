# SCOUNT

### Smart Cyber Open-source Network Tool

SCOUNT is a Python-based reconnaissance automation tool that combines multiple open-source security tools into a single workflow.

## Current Version

**v0.2**

## Features

- Subdomain enumeration
- DNS/IP resolution
- HTTP/HTTPS discovery
- Web crawling
- Organized reconnaissance results

## Tools Used

| Tool | Purpose |
|---|---|
| Subfinder | Subdomain enumeration |
| DNSX | DNS/IP resolution |
| HTTPX | HTTP/HTTPS discovery |
| Katana | Web crawling |

---

## Requirements

- Kali Linux / Linux
- Python 3
- Git
- Subfinder
- DNSX
- HTTPX
- Katana

> Subfinder, DNSX, HTTPX and Katana are external tools and must be installed separately.

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/harshvee21/SCOUNT.git
cd SCOUNT
```

### 2. Create a Python virtual environment

```bash
python3 -m venv venv
```

This creates an isolated Python environment for SCOUNT.

### 3. Activate the environment

```bash
source venv/bin/activate
```

You should see `(venv)` in your terminal.

### 4. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 5. Verify external tools

```bash
subfinder -version
dnsx -version
httpx -version
katana -version
```

Each command should return a version number.

---

## Usage

Run a reconnaissance scan with:

```bash
python3 recon.py scan <authorized-domain>
```

Example:

```bash
python3 recon.py scan example.com
```

> Only scan domains or systems that you own or have explicit authorization to test.

---

## Reconnaissance Workflow

```text
Target
  ↓
Subfinder
  ↓
DNSX
  ↓
HTTPX
  ↓
Katana
  ↓
Results
```

---

## Output

Results are automatically saved under:

```text
output/<target>/
```

Example:

```text
output/example.com/
├── subdomains.txt
├── dns_results.txt
├── live_hosts.txt
└── katana_urls.txt
```

- **subdomains.txt** — discovered subdomains
- **dns_results.txt** — DNS/IP resolution results
- **live_hosts.txt** — HTTP/HTTPS discovery results
- **katana_urls.txt** — URLs discovered through web crawling

---

## Using SCOUNT Again

After the initial setup:

```bash
cd SCOUNT
source venv/bin/activate
python3 recon.py scan <authorized-domain>
```

When finished:

```bash
deactivate
```

---

## Legal & Responsible Use

SCOUNT is intended for educational purposes, security research, and authorized security testing.

Do not scan or assess systems without appropriate permission.

The user is responsible for complying with applicable laws, regulations, and the target's security-testing policy.
