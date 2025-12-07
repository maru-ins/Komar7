import subprocess
import xml.etree.ElementTree as ET

def run_nmap(target):
    try:
        # Run nmap and output XML so we can parse it cleanly
        result = subprocess.run(
            ["nmap", "-sV", "-oX", "-", target],
            capture_output=True,
            text=True
        )

        if result.returncode != 0:
            return {"error": result.stderr}

        xml_output = result.stdout
        root = ET.fromstring(xml_output)

        # Simple parsing example
        ports = []
        for host in root.findall("host"):
            for port in host.find("ports").findall("port"):
                ports.append({
                    "port": port.get("portid"),
                    "protocol": port.get("protocol"),
                    "state": port.find("state").get("state"),
                    "service": port.find("service").get("name")
                })

        return {
            "target": target,
            "ports": ports
        }

    except Exception as e:
        return {"error": str(e)}
