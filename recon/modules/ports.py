import subprocess, os

def port_scan(input_file, output_dir, masscan_rate=50):
    masscan_file = os.path.join(output_dir, "masscan.txt")
    nmap_file = os.path.join(output_dir, "nmap.txt")

    # Masscan fast scan
    subprocess.run(["masscan", "-p1-65535", "-iL", input_file, "--rate", str(masscan_rate), "-oG", masscan_file])

    # Nmap detailed scan on top ports
    subprocess.run(["nmap", "-iL", input_file, "-p", "80,443,8080,22", "-sV", "-oN", nmap_file])
    return masscan_file, nmap_file
