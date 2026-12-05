# TOPIC 6 – Python Virtual Environment and pip

This document contains all five practical exercises covering Python virtual environments, dependency management, reproducible builds, dependency conflict resolution, and supply-chain security.

# T06-P01: New Developer Onboarding – Virtual Environment Setup

## Aim
Create a Python virtual environment, activate it, install the `requests` package, and verify that the environment's interpreter is being used instead of the system interpreter.

## Requirements
- Python 3
- pip package manager
- Terminal or VS Code

## Python Code – setup_env.py

```python
import os
import subprocess
import venv
from pathlib import Path

# Create virtual environment
venv_path = Path(".venv")

if not venv_path.exists():
    print("Creating virtual environment...")
    venv.create(venv_path, with_pip=True)

# Get virtual environment Python
if os.name == "nt":
    python_path = venv_path / "Scripts" / "python.exe"
else:
    python_path = venv_path / "bin" / "python"

# Install requests
print("\nInstalling requests...")
subprocess.run(
    [str(python_path), "-m", "pip", "install", "requests"],
    check=True
)

# Display interpreter location
print("\nPython interpreter location:")
subprocess.run([
    str(python_path), "-c",
    "import sys; print(sys.executable)"
])

# Display installed packages
print("\nInstalled packages:")
subprocess.run([str(python_path), "-m", "pip", "list"])

# Verify requests
print("\nVerifying requests:")
subprocess.run([
    str(python_path), "-c",
    "import requests; print(requests.__version__)"
])

print("\nVirtual environment setup completed!")
```

## Steps to Execute

### Step 1: Create project directory

```bash
mkdir python-venv-project
cd python-venv-project
```

### Step 2: Run Python script

```bash
python setup_env.py
```

On macOS:

```bash
python3 setup_env.py
```

### Step 3: Activate virtual environment

Linux/macOS:

```bash
source .venv/bin/activate
```

Windows:

```cmd
.venv\Scripts\activate
```

### Step 4: Verify interpreter

```bash
which python
```

Windows:

```cmd
where python
```

### Step 5: Check installed packages

```bash
pip list
```

### Step 6: Verify requests

```bash
python -c "import requests; print(requests.__version__)"
```

## Expected Output

```text
/home/asha/project/.venv/bin/python
```

Example package list:

```text
Package    Version
---------- -------
pip        24.x
requests   2.x
```

Additional dependencies may also appear.

## Result

Successfully created a Python virtual environment, installed the requests package, and verified that the virtual environment's interpreter is being used instead of the system Python interpreter.

## Industry Application

Virtual environments prevent dependency conflicts by keeping project-specific packages separate from system-wide Python packages.

---

# T06-P02: Reproducible Build for Deployment

## Aim

Freeze exact Python package versions into `requirements.txt`, create a new virtual environment, install packages from the file, and verify that both environments contain identical package versions.

## Requirements

- Python 3
- pip
- Terminal or VS Code

## Python Code – reproducible_build.py

```python
import os
import subprocess
import sys
import venv
from pathlib import Path

# Get current Python interpreter
current_python = Path(sys.executable)

# Freeze packages into requirements.txt
print("Freezing installed packages...")

with open("requirements.txt", "w") as file:
    subprocess.run(
        [str(current_python), "-m", "pip", "freeze"],
        stdout=file,
        check=True
    )

print("requirements.txt created!")

# Create new virtual environment
print("\nCreating new environment...")

venv_path = Path(".venv2")
venv.create(venv_path, with_pip=True)

# Get new environment interpreter
if os.name == "nt":
    new_python = venv_path / "Scripts" / "python.exe"
else:
    new_python = venv_path / "bin" / "python"

# Install packages
print("\nInstalling packages...")

subprocess.run(
    [str(new_python), "-m", "pip", "install",
     "-r", "requirements.txt"],
    check=True
)

# Get new environment packages
new_packages = subprocess.run(
    [str(new_python), "-m", "pip", "freeze"],
    capture_output=True,
    text=True,
    check=True
).stdout.splitlines()

# Get original environment packages
original_packages = subprocess.run(
    [str(current_python), "-m", "pip", "freeze"],
    capture_output=True,
    text=True,
    check=True
).stdout.splitlines()

# Compare environments
print("\nComparing environments...")

if sorted(original_packages) == sorted(new_packages):
    print("SUCCESS: Both environments are identical!")
else:
    print("ERROR: Package versions do not match!")

print("\nBuild verification completed.")
```

## Steps to Execute

### Step 1: Create virtual environment

macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows:

```cmd
python -m venv .venv
.venv\Scripts\activate
```

### Step 2: Run Python script

```bash
python reproducible_build.py
```

### Step 3: Check requirements.txt

```bash
cat requirements.txt
```

Example:

```text
requests==2.32.3
urllib3==2.2.3
certifi==2024.8.30
```

Actual versions depend on your environment.

### Step 4: Compare environments manually

Original environment:

```bash
pip freeze
```

New environment (macOS/Linux):

```bash
.venv2/bin/pip freeze
```

Compare:

```bash
diff <(pip freeze | sort) <(.venv2/bin/pip freeze | sort)
```

No output and exit code `0` means both package lists match.

## Expected Output

```text
Freezing installed packages...
requirements.txt created!

Creating new environment...

Installing packages...

Comparing environments...

SUCCESS: Both environments are identical!

Build verification completed.
```

## Result

Successfully froze package versions, created a fresh virtual environment, installed packages from the requirements file, and verified that both environments contain identical package versions.

## Industry Application

Reproducible builds help developers avoid deployment failures caused by different package versions between development and production environments.

---

# T06-P03: Separating Runtime and Developer Dependencies

## Aim

Create `pyproject.toml` declaring runtime dependency `requests` and optional development dependencies `pytest`, `ruff`, and `mypy`. Demonstrate that normal installation and development installation produce different package lists.

## Requirements

- Python 3
- pip
- setuptools

## Project Structure

```text
t06-p03/
│
├── pyproject.toml
├── README.md
└── app/
    └── __init__.py
```

## Configuration File – pyproject.toml

```toml
[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.build_meta"

[project]
name = "dependency-separation"
version = "1.0.0"
description = "Runtime and development dependency separation"
requires-python = ">=3.9"
dependencies = [
    "requests"
]

[project.optional-dependencies]
dev = [
    "pytest",
    "ruff",
    "mypy"
]

[tool.setuptools.packages.find]
include = ["app*"]
```

## Python Code – app/__init__.py

```python
import requests

def check_connection():
    print("Requests version:", requests.__version__)
    return True

if __name__ == "__main__":
    check_connection()
```

## Steps to Execute

### Step 1: Create virtual environment

macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows:

```cmd
python -m venv .venv
.venv\Scripts\activate
```

### Step 2: Install the project normally

```bash
pip install .
```

This installs only the runtime dependency `requests`.

### Step 3: Check pytest

macOS/Linux:

```bash
pip list --format=freeze | grep -c "^pytest=="
```

Windows PowerShell:

```powershell
(pip list --format=freeze | Select-String "^pytest==").Count
```

Expected output:

```text
0
```

### Step 4: Install development dependencies

```bash
pip install ".[dev]"
```

This installs:

- pytest – Testing
- ruff – Code linting and formatting
- mypy – Static type checking

### Step 5: Check pytest again

```bash
pip list --format=freeze | grep -c "^pytest=="
```

Expected output:

```text
1
```

### Step 6: Run application

```bash
python -m app
```

Expected output:

```text
Requests version: 2.x
```

## Expected Output Summary

| Installation | pytest count |
|---|---:|
| pip install . | 0 |
| pip install ".[dev]" | 1 |

## Result

Successfully separated runtime and development dependencies using `pyproject.toml`.

## Industry Application

Separating dependencies reduces unnecessary packages in production containers, reduces maintenance overhead, and helps reduce the production attack surface.

## Important Concepts

| Term | Meaning |
|---|---|
| pyproject.toml | Python project configuration |
| dependencies | Packages needed to run the application |
| optional-dependencies | Additional packages installed when requested |
| dev | Development dependency group |
| pip install . | Installs runtime dependencies |
| pip install ".[dev]" | Installs runtime and development dependencies |

---

# T06-P04: Resolving a Dependency Conflict

## Aim

Create two local Python packages, `legacy-sdk` and `modern-sdk`, with conflicting urllib3 requirements. Reproduce the conflict using `pip check` and resolve it by updating package compatibility and using `constraints.txt`.

## Requirements

- Python 3
- pip
- Terminal or VS Code

## Initial Package Requirements

| Package | Dependency |
|---|---|
| legacy-sdk | urllib3<2 |
| modern-sdk | urllib3>=2 |

These requirements are incompatible because no urllib3 version can satisfy both.

## Project Structure

```text
t06-p04/
│
├── legacy-sdk/
│   ├── pyproject.toml
│   └── legacy_sdk/
│       └── __init__.py
│
├── modern-sdk/
│   ├── pyproject.toml
│   └── modern_sdk/
│       └── __init__.py
│
├── constraints.txt
└── README.md
```

## A. Legacy Package – legacy-sdk/pyproject.toml

Initial configuration:

```toml
[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.build_meta"

[project]
name = "legacy-sdk"
version = "1.0"
dependencies = [
    "urllib3<2"
]

[tool.setuptools.packages.find]
include = ["legacy_sdk*"]
```

## B. Legacy Python Code – legacy_sdk/__init__.py

```python
def legacy_message():
    return "Legacy SDK is working!"
```

## C. Modern Package – modern-sdk/pyproject.toml

```toml
[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.build_meta"

[project]
name = "modern-sdk"
version = "1.0"
dependencies = [
    "urllib3>=2"
]

[tool.setuptools.packages.find]
include = ["modern_sdk*"]
```

## D. Modern Python Code – modern_sdk/__init__.py

```python
def modern_message():
    return "Modern SDK is working!"
```

## Steps to Execute

### Step 1: Create virtual environment

macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows:

```cmd
python -m venv .venv
.venv\Scripts\activate
```

### Step 2: Install older urllib3

```bash
pip install "urllib3==1.26.18"
```

### Step 3: Install both packages without dependencies

```bash
pip install --no-deps ./legacy-sdk
pip install --no-deps ./modern-sdk
```

### Step 4: Check dependency conflict

```bash
pip check
```

Expected output:

```text
modern-sdk 1.0 has requirement urllib3>=2,
but you have urllib3 1.26.18.
```

## Resolve the Conflict

A constraints file alone cannot resolve incompatible requirements. First, the package requirements must be made compatible.

### Step 5: Update legacy-sdk/pyproject.toml

Change the dependency to:

```toml
dependencies = [
    "urllib3>=2,<3"
]
```

Now both packages support urllib3 2.x.

### Step 6: Create constraints.txt

```text
urllib3==2.2.3
```

### Step 7: Reinstall packages

```bash
pip install --upgrade --force-reinstall -c constraints.txt ./legacy-sdk ./modern-sdk
```

### Step 8: Verify the solution

```bash
pip check
```

Expected output:

```text
No broken requirements found.
```

Check the installed version:

```bash
pip show urllib3
```

Expected version:

```text
Version: 2.2.3
```

## Result

Successfully created two local Python packages, reproduced their dependency conflict, updated the legacy package's dependency compatibility, and used `constraints.txt` to install a compatible urllib3 version.

## Industry Application

Dependency management prevents incompatible package versions from breaking applications during deployment. Constraints files help maintain consistent package versions across environments.

## Important Concepts

| Term | Meaning |
|---|---|
| Dependency conflict | Two packages require incompatible versions |
| pip check | Checks installed packages for broken requirements |
| constraints.txt | Specifies version constraints |
| --no-deps | Installs without automatically installing dependencies |
| --force-reinstall | Forces package reinstallation |

---

# T06-P05: Supply-Chain Security Audit and Hash-Locked Install

## Aim

Run `pip-audit` on the Python environment, upgrade vulnerable packages, generate a hash-pinned requirements file, install using `--require-hashes`, and configure a CI step that fails when vulnerabilities are detected.

## Requirements

- Python 3
- pip
- pip-audit
- pip-tools
- GitHub account for CI

## Project Structure

```text
t06-p05/
│
├── app.py
├── requirements.in
├── requirements.txt
├── requirements.lock
├── README.md
│
└── .github/
    └── workflows/
        └── security.yml
```

## Python Code – app.py

```python
import requests
import urllib3

def check_security_setup():
    print("Application is running successfully!")

    print("Requests version:", requests.__version__)
    print("urllib3 version:", urllib3.__version__)

    response = requests.get(
        "https://example.com",
        timeout=10
    )

    print("HTTP Status Code:", response.status_code)


if __name__ == "__main__":
    check_security_setup()
```

## Step 1: Create virtual environment

macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows:

```cmd
python -m venv .venv
.venv\Scripts\activate
```

## Step 2: Install required tools

```bash
python -m pip install --upgrade pip
python -m pip install pip-audit pip-tools
```

## Step 3: Run security audit

To demonstrate an older urllib3 version:

```bash
pip install "urllib3==1.26.5"
```

Run:

```bash
pip-audit
```

Example output:

```text
Found known vulnerabilities in 1 package
urllib3
```

The actual vulnerability count depends on the current vulnerability database.

## Step 4: Upgrade vulnerable package

```bash
pip install --upgrade urllib3
```

Check version:

```bash
pip show urllib3
```

Run the audit again:

```bash
pip-audit
```

Expected output if all packages are free of known vulnerabilities:

```text
No known vulnerabilities found
```

## Step 5: Create requirements.in

```text
requests
urllib3
```

This file contains direct project dependencies.

## Step 6: Generate requirements.lock

```bash
pip-compile --generate-hashes -o requirements.lock requirements.in
```

The generated file contains exact package versions and SHA-256 hashes.

Example structure (illustrative only):

```text
requests==<resolved-version> \
    --hash=sha256:<generated-hash>

urllib3==<resolved-version> \
    --hash=sha256:<generated-hash>
```

Use the actual generated versions and hashes. Do not copy these placeholders.

## Step 7: Install with hash verification

Deactivate and recreate the virtual environment.

macOS/Linux:

```bash
deactivate
rm -rf .venv
python3 -m venv .venv
source .venv/bin/activate
```

Windows PowerShell:

```powershell
deactivate
Remove-Item -Recurse -Force .venv
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Install packages:

```bash
python -m pip install --require-hashes -r requirements.lock
```

Verify:

```bash
pip-audit -r requirements.lock
pip list
```

## Step 8: GitHub Actions CI Workflow

Create `.github/workflows/security.yml`:

```yaml
name: Python Dependency Security

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  security-check:
    runs-on: ubuntu-latest

    steps:
      - name: Checkout repository
        uses: actions/checkout@v4

      - name: Setup Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.12"

      - name: Install locked dependencies
        run: |
          python -m pip install --upgrade pip
          pip install --require-hashes -r requirements.lock

      - name: Install pip-audit
        run: pip install pip-audit

      - name: Run security audit
        run: pip-audit -r requirements.lock
```

If `pip-audit` finds a known vulnerability, it returns a non-zero exit code and the GitHub Actions job fails.

## Step 9: Push to GitHub

```bash
git add .
git commit -m "Add Python dependency security checks"
git push origin main
```

Open your GitHub repository and select the Actions tab to check the workflow result.

## Expected Results

1. Vulnerable dependencies identified using pip-audit.
2. Vulnerable packages upgraded.
3. Hash-pinned requirements.lock generated.
4. Dependencies installed using --require-hashes.
5. GitHub Actions configured to fail when vulnerabilities are detected.

## Result

Successfully performed a Python dependency security audit, upgraded vulnerable dependencies, generated a hash-pinned lock file, installed dependencies with hash verification, and configured a CI security check.

## Industry Application

This approach improves software supply-chain security by preventing unexpected dependency versions, verifying downloaded package integrity, detecting known vulnerabilities, and automatically checking dependencies during CI/CD deployment.

## Important Concepts

| Term | Meaning |
|---|---|
| pip-audit | Checks Python packages for known vulnerabilities |
| Vulnerable package | A package version with a known security weakness |
| pip-compile | Generates a locked dependency file |
| Hash | Digital fingerprint used to verify package integrity |
| --require-hashes | Requires package hashes to match the requirements file |
| CI | Continuous Integration; automatically checks code changes |

**Important:** Hash verification checks package-file integrity. It does not prove that a package is secure. Use both `pip-audit` and `--require-hashes`.

---

# OVERALL TOPIC 6 SUMMARY

| Practical | Topic | Main verification command |
|---|---|---|
| T06-P01 | Virtual Environment Setup | `which python` |
| T06-P02 | Reproducible Build | `diff` |
| T06-P03 | Runtime and Developer Dependencies | `pip list` |
| T06-P04 | Dependency Conflict Resolution | `pip check` |
| T06-P05 | Supply-Chain Security | `pip-audit` |

## Important Commands for Revision

### Virtual Environment

```bash
python3 -m venv .venv
source .venv/bin/activate
which python
pip list
```

### Reproducible Build

```bash
pip freeze > requirements.txt
pip install -r requirements.txt
```

### Dependency Separation

```bash
pip install .
pip install ".[dev]"
```

### Dependency Conflict

```bash
pip check
pip install -c constraints.txt ./legacy-sdk ./modern-sdk
```

### Supply-Chain Security

```bash
pip-audit
pip-compile --generate-hashes -o requirements.lock requirements.in
pip install --require-hashes -r requirements.lock
```

## Final Conclusion

Through these five practical exercises, we learned how to create isolated Python environments, manage dependencies, reproduce application installations, resolve dependency conflicts, identify vulnerable packages, verify package integrity, and automate security checks using GitHub Actions.

These practices are important in real-world software development because they make Python applications more reliable, maintainable, reproducible, and secure.