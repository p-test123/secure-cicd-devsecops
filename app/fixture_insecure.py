# TEST FIXTURE - intentionally insecure pattern, never imported by the app
import subprocess

def run_command(cmd):
    return subprocess.call(cmd, shell=True)
