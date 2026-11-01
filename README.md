# Hacking Lab

Personal cybersecurity learning lab. Tools, scripts, writeups and notes
from my journey into penetration testing and red team operations.

## Structure

- `sniffer/` — Raw TCP sniffer for protocol-level packet analysis.
- `writeups/` — Machine writeups organized by platform.

## Author

Sol Serrano — Computer engineer, Santiago, Chile.  
Retraining in cybersecurity. Targeting HTB CPTS + COAE certifications (2027).

---

## Pentesting Lab

| Máquina | Plataforma | Vector | Acceso | Write-up |
|---------|-----------|--------|--------|----------|
| Kioptrix Level 1 | VulnHub | Samba CVE-2003-0201 + mod_ssl CVE-2002-0082 | ✅ root | [Ver](writeups/vulnhub/kioptrix-1/README.md) |
| Kioptrix Level 2 | VulnHub | SQLi + Command Injection + CVE-2009-2692 | ✅ root | [Ver](writeups/vulnhub/kioptrix-2/README.md) |
| Kioptrix Level 3 | VulnHub | SQLi (sqlmap) + sudo ht misconfiguration | ✅ root | [Ver](writeups/vulnhub/kioptrix-3/README.md) |
| Kioptrix Level 4 | VulnHub | SQLi blind + lshell escape + MySQL root | ✅ root | [Ver](writeups/vulnhub/kioptrix-4/README.md) 
