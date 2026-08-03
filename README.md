# PortScanner — Network Port Scanner

A Python-based multi-threaded TCP port scanner that scans a target host for open ports, identifies common services, performs basic banner grabbing, and generates a JSON report.

---

## Features

- Scan a target IP address or domain
- Custom port range
- Multi-threaded scanning
- Service detection
- Basic banner grabbing
- JSON report generation
- Rich CLI interface
- Input validation
- Scan summary

---

## Technologies Used

- Python 3
- Socket Programming
- concurrent.futures
- Rich
- JSON

---

## Project Structure

```
PortScanner/
│
├── assets/
├── reports/
│   └── report.json
├── scanner/
│   ├── scanner.py
│   └── report.py
├── tests/
├── main.py
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

---

## Installation

```bash
git clone https://github.com/<your-username>/PortScanner.git
cd PortScanner

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt
```

---

## Run

```bash
python main.py
```

Example:

```
Target : scanme.nmap.org

Start Port : 1
End Port   : 100
```

---

## Sample Output

```
Port 22 | ssh | No Banner

✓ Scan Completed Successfully

Target : scanme.nmap.org
Ports Scanned : 100
Open Ports Found : 2
```

---

## Concepts Used

- Socket Programming
- TCP Connections
- Port Scanning
- Multi-threading
- Service Identification
- Banner Grabbing
- JSON Report Generation

---

## Future Improvements

- UDP scanning
- OS Detection
- Banner enhancement
- Export to CSV
- GUI
- Nmap integration

---

## License

MIT License

---

## Author

**Alia Nishath**