import subprocess, os

def enum_subdomains(domain, output_dir, subfinder_path="subfinder", amass_path="amass"):
    subfinder_file = os.path.join(output_dir, "subfinder.txt")
    amass_file = os.path.join(output_dir, "amass.txt")
    all_file = os.path.join(output_dir, "all_subs.txt")

    # Subfinder
    subprocess.run([subfinder_path, "-d", domain, "-silent", "-o", subfinder_file])
    # Amass passive
    subprocess.run([amass_path, "enum", "-passive", "-d", domain, "-o", amass_file])

    # Merge & sort unique
    with open(all_file, "w") as outfile:
        lines = set()
        for f in [subfinder_file, amass_file]:
            with open(f) as infile:
                lines.update([line.strip() for line in infile])
        outfile.write("\n".join(sorted(lines)))
    return all_file
