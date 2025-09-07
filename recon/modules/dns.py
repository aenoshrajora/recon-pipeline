import subprocess, os

def resolve_dns(input_file, output_file):
    subprocess.run(["dnsx", "-l", input_file, "-silent", "-o", output_file])
    return output_file
