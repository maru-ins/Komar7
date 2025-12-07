import subprocess
import xml.etree.ElementTree as ET
import requests


def run_nmap(scan_id, target):
    cmd = ["nmap", "-sV", "-oX", "scan.xml", target]
    subprocess.run(cmd)

    tree = ET.parse("scan.xml")
    root = tree.getroot()

    findings = []
    for port in root.iter("port"):
        port_num = port.get("portid")
        service = port.find("service").get("name")
        findings.append({
            "port": port_num,
            "service": service,
            "severity": "medium",
            "description": f"Port {port_num} running {service}"
        })

    for f in findings:
        requests.post(f"http://backend:8000/findings/{scan_id}", json=f)