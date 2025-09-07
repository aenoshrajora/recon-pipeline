import subprocess, os

def fingerprint_web(input_file, output_file):
    subprocess.run(["httpx", "-l", input_file, "-silent", "-o", output_file])
    return output_file
