# Reproducible Build for Deployment

## Aim
To freeze exact Python package versions into `requirements.txt`, create a new virtual environment, install packages from the requirements file, and verify that both environments have identical package versions.

## Requirements
- Python 3 installed
- pip package manager
- Terminal or command prompt

## Project Structure

```text
reproducible-build/
│
├── reproducible_build.py
├── requirements.txt
└── .venv2/
```

## Steps to Execute

### Step 1: Create a project directory

```bash
mkdir reproducible-build
cd reproducible-build
```

### Step 2: Activate your existing Python environment

If you already have a virtual environment:

Linux/macOS:
```bash
source .venv/bin/activate
```

Windows:
```cmd
.venv\Scripts\activate
```

Install the packages required by your application before freezing them.

### Step 3: Run the Python script

```bash
python reproducible_build.py
```

The script automatically:
1. Saves installed package versions into `requirements.txt`.
2. Creates a new virtual environment named `.venv2`.
3. Installs packages using `requirements.txt`.
4. Compares the package versions of both environments.

### Step 4: Verify requirements.txt

```bash
cat requirements.txt
```

Example:

```text
requests==2.32.3
urllib3==2.2.3
certifi==2024.8.30
```

Actual versions depend on the original environment.

### Step 5: Manually verify both environments (Optional)

Original environment:
```bash
pip freeze
```

New environment (Linux/macOS):
```bash
.venv2/bin/pip freeze
```

New environment (Windows):
```cmd
.venv2\Scripts\pip freeze
```

### Step 6: Compare environments manually (Linux/macOS)

```bash
diff <(pip freeze | sort) <(.venv2/bin/pip freeze | sort)
```

If there is no output, both package lists match.

## Expected Output

```text
Step 1: Freezing installed packages...
requirements.txt created successfully!

Step 2: Creating a new virtual environment...

Step 3: Installing packages...

Step 4: Comparing package versions...

SUCCESS: Both environments are identical!
All package versions match.

Build verification completed.
```

## Result

Successfully froze exact package versions into `requirements.txt`, created a fresh virtual environment, installed dependencies from the file, and verified that both environments contain identical package versions.

## Industry Application

Reproducible builds help developers deploy applications reliably by ensuring that development and deployment environments use the same dependency versions.