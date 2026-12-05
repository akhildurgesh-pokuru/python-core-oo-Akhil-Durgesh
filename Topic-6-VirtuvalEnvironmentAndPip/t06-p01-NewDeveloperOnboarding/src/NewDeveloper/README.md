# Python Virtual Environment Setup

## Aim
To create a Python virtual environment, activate it, install the `requests` package, and verify that the environment's Python interpreter is being used instead of the system interpreter.

## Requirements
- Python 3 installed
- Terminal or command prompt
- pip package manager

## Files
- `setup_env.py` – Python script to create the virtual environment and install requests.
- `.venv/` – Virtual environment directory created automatically.

## Steps to Execute

### Step 1: Create the project directory
```bash
mkdir python-venv-project
cd python-venv-project
```

### Step 2: Run the Python script
```bash
python setup_env.py
```

### Step 3: Activate the virtual environment

**Linux / macOS:**
```bash
source .venv/bin/activate
```

**Windows CMD:**
```cmd
.venv\Scripts\activate
```

**Windows PowerShell:**
```powershell
.venv\Scripts\Activate.ps1
```

### Step 4: Verify Python interpreter

Linux / macOS:
```bash
which python
```

Windows:
```cmd
where python
```

The output should point to the `.venv` directory.

### Step 5: Check installed packages
```bash
pip list
```

### Step 6: Verify requests
```bash
python -c "import requests; print(requests.__version__)"
```

## Expected Output

Python interpreter:
```text
/home/asha/project/.venv/bin/python
```

Installed packages:
```text
Package    Version
---------- -------
pip        24.x
requests   2.x
```

*Additional dependencies of requests may also appear.*

## Result
Successfully created a Python virtual environment, installed the requests package, and verified that the virtual environment's interpreter is being used instead of the system Python interpreter.