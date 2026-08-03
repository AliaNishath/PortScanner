import json
import os
from datetime import datetime

def save_report(results, target, start_port, end_port):
    os.makedirs("reports", exist_ok=True)

    report = {
        "target": target,
        "scan_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "port_range": f"{start_port}-{end_port}",
        "open_ports": len(results),
        "results": results
    }

    with open("reports/report.json", "w") as file:
        json.dump(report, file, indent=4)

    print("\n[✓] JSON report saved.")