
import os
import sys
import subprocess
import venv
from pathlib import Path

# Create virtual environment
venv_path = Path(".venv")

if not venv_path.exists():
    print("Creating virtual environment...")
    venv.create(venv_path, with_pip=True)
else:
    print("Virtual environment already exists.")

# Get virtual environment Python interpreter
if os.name == "nt":
    python_path = venv_path / "Scripts" / "python.exe"
else:
    python_path = venv_path / "bin" / "python"

# Install requests inside virtual environment
print("\nInstalling requests...")
subprocess.run(
    [str(python_path), "-m", "pip", "install", "requests"],
    check=True
)

# Display interpreter location
print("\nPython interpreter location:")
subprocess.run([str(python_path), "-c",
                "import sys; print(sys.executable)"])

# Display installed packages
print("\nInstalled packages:")
subprocess.run([str(python_path), "-m", "pip", "list"])

# Verify requests
print("\nVerifying requests package:")
subprocess.run([
    str(python_path), "-c",
    "import requests; print('Requests version:', requests.__version__)"
])

print("\nVirtual environment setup completed successfully!")
