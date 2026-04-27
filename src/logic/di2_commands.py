import subprocess

DI2SAVE_PATH = r"C:\Editor\di2save.exe"

def run_command(save_path, args):
    cmd = [DI2SAVE_PATH] + args + ["--file", save_path]
    result = subprocess.run(cmd, capture_output=True, text=True)
    return result.stdout