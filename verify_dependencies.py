import subprocess
import shutil
import sys

def check_version(cmd, name):
    try:
        result = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        output = result.stdout.strip() or result.stderr.strip()
        print(f"[✅] {name} found: {output}")
    except Exception as e:
        print(f"[❌] {name} not found: {e}")

def check_python_packages(packages):
    print("\n🔍 Checking Python packages:")
    for pkg in packages:
        try:
            __import__(pkg)
            print(f"[✅] {pkg} is installed")
        except ImportError:
            print(f"[❌] {pkg} is missing")

def check_binary(name):
    path = shutil.which(name)
    if path:
        print(f"[✅] {name} found at {path}")
    else:
        print(f"[❌] {name} not found")

print("🔧 Verifying system dependencies...\n")

# Rust
check_version(["rustc", "--version"], "Rust Compiler")
check_version(["cargo", "--version"], "Cargo")

# Python
check_version([sys.executable, "--version"], "Python")

# Git
check_version(["git", "--version"], "Git")

# ffmpeg
check_version(["ffmpeg", "-version"], "FFmpeg")

# SoX
check_version(["sox", "--version"], "SoX")

# Python packages
required_packages = ["numpy", "torch", "scipy", "librosa", "soundfile"]
check_python_packages(required_packages)
