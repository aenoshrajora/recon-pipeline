import subprocess, os

def take_screenshots(input_file, output_dir):
    subprocess.run(["gowitness", "file", input_file, "collect", "-P", output_dir, "--disable-db"])
