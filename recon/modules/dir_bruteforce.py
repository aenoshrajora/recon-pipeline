import subprocess, os
from concurrent.futures import ThreadPoolExecutor

def brute_dirs(hosts_file, wordlist, output_dir, threads=20):
    results = []
    with open(hosts_file) as f:
        hosts = [line.strip() for line in f]

    def run_ffuf(host):
        outfile = os.path.join(output_dir, f"ffuf_{host}.json")
        subprocess.run(["ffuf", "-u", f"https://{host}/FUZZ", "-w", wordlist,
                        "-t", str(threads), "-o", outfile, "-of", "json"])
        results.append(outfile)

    with ThreadPoolExecutor(max_workers=threads) as executor:
        executor.map(run_ffuf, hosts)

    return results
