import subprocess
from xml.etree import ElementTree as ET

def run_nmap_scan(target: str, args: str='-sS -sV'):
    cmd = ['nmap'] + args.split() + [target, '-oX', '-']
    proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
    xml = proc.stdout
    return parse_nmap_xml(xml)

def parse_nmap_xml(xml_text: str):
    results = []
    try:
        root = ET.fromstring(xml_text)
    except Exception:
        return results
    for host in root.findall('host'):
        addr_elem = host.find('address')
        ip = addr_elem.attrib.get('addr') if addr_elem is not None else None
        ports = host.find('ports')
        if ports is None:
            continue
        for port in ports.findall('port'):
            portid = int(port.attrib.get('portid', 0))
            state_elem = port.find('state')
            state = state_elem.attrib.get('state') if state_elem is not None else ''
            service_elem = port.find('service')
            servname = service_elem.attrib.get('name') if service_elem is not None else ''
            product = service_elem.attrib.get('product') if service_elem is not None else ''
            version = service_elem.attrib.get('version') if service_elem is not None else ''
            detail = f"state={state}; product={product}; version={version}"
            results.append({'host': ip, 'port': portid, 'service': servname, 'detail': detail})
    return results

def heuristics_to_severity(service_name: str, detail: str) -> str:
    low = ['http', 'https']
    high = ['ftp', 'telnet']
    s = service_name.lower() if service_name else ''
    if any(h in s for h in high):
        return 'high'
    if any(h in s for h in low):
        return 'medium'
    return 'low'
