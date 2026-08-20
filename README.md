# SCOUNT

### Smart Cyber Open-source Network Tool

SCOUNT is a lightweight cybersecurity reconnaissance automation tool that combines commonly used reconnaissance tools into a simple command-line workflow.

The goal of SCOUNT is to automate the initial reconnaissance process and organize the results into a structured output directory.

---

## Current Version



**v0.2**


---

## Features

- Subdomain enumeration
- DNS/IP resolution
- HTTP/HTTPS discovery
- Web crawling
- Automatic result organization
- Simple command-line interface

---

## Tools Used

| Tool | Purpose |
|------|---------|
| Subfinder | Subdomain enumeration |
| DNSX | DNS/IP resolution |
| HTTPX | HTTP/HTTPS discovery |
| Katana | Web crawling |

---

## Reconnaissance Workflow

```text
Target
  |
  v
Subfinder
  |
  v
subdomains.txt
  |
  +------------------+
  |                  |
  v                  v
DNSX               HTTPX
  |                  |
  v                  v
dns_results.txt   live_hosts.txt
                       |
                       v
                    Katana
                       |
                       v
                 katana_urls.txt
