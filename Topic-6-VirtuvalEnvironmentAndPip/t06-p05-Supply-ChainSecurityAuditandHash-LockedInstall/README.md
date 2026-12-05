# Python Dependency Security and Hash Verification

## Aim
To identify vulnerable Python dependencies using pip-audit, upgrade vulnerable packages, generate a hash-pinned requirements file, install dependencies using hash verification, and configure CI security checks.

## Requirements
- Python 3
- pip
- pip-audit
- pip-tools
- GitHub account (for CI)

## Project Structure

```text
secure-python-project/
│
├── app.py
├── requirements.in
├── requirements.lock
├── README.md
│
└── .github/
    └── workflows/
        └── security.yml
```

## Step 1: Create a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
```

Windows:
```powershell
.venv\Scripts\Activate.ps1
```

## Step 2: Install required tools

```bash
pip install pip-audit pip-tools
```

## Step 3: Reproduce a vulnerable dependency

```bash
pip install "urllib3==1.26.5"
```

Run the security audit:

```bash
pip-audit
```

Example output:

```text
Found known vulnerabilities in 1 package
```

The exact result depends on the current vulnerability database.

## Step 4: Upgrade the vulnerable package

```bash
pip install --upgrade urllib3
```

Run the audit again:

```bash
pip-audit
```

Expected output when all installed dependencies are clean:

```text
No known vulnerabilities found
```

## Step 5: Create requirements.in

```text
requests
urllib3
```

## Step 6: Generate requirements.lock

```bash
pip-compile --generate-hashes -o requirements.lock requirements.in
```

The generated file contains exact package versions and SHA-256 hashes.

## Step 7: Install with hash verification

Create a fresh environment and install:

```bash
pip install --require-hashes -r requirements.lock
```

## Step 8: Verify the installation

```bash
pip list
pip-audit -r requirements.lock
```

Expected output:

```text
Successfully installed requests urllib3

No known vulnerabilities found
```

## Step 9: Configure GitHub Actions

Create:

`.github/workflows/security.yml`

Add the CI workflow that installs hash-verified dependencies and runs pip-audit.

Push the project to GitHub:

```bash
git add .
git commit -m "Add Python dependency security checks"
git push origin main
```

Open the GitHub repository and navigate to Actions to check the workflow result.

## Expected Result

1. Vulnerable dependencies identified using pip-audit.
2. Vulnerable package upgraded.
3. Hash-pinned requirements.lock generated.
4. Dependencies installed using --require-hashes.
5. GitHub Actions configured to fail when vulnerabilities are detected.

## Industry Application

This approach improves software supply-chain security by preventing unexpected dependency versions, verifying downloaded package integrity, detecting known vulnerabilities, and automatically checking dependencies during CI/CD deployment.