from port_scanner import get_open_ports

print("Scanning...")
print(get_open_ports("scanme.nmap.org", [20, 60], True, show_progress=True))
print("Done")