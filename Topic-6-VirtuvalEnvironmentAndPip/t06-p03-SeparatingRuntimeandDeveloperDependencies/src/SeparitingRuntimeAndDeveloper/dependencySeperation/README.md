# Separating Runtime and Developer Dependencies

## Aim
To separate production dependencies from development dependencies using `pyproject.toml` and demonstrate that normal installation and development installation produce different package lists.

## Requirements
- Python 3
- pip
- Terminal or command prompt

## Project Structure

```text
dependency-separation/
│
├── pyproject.toml
├── README.md
└── app/
    └── __init__.py
```

## Step 1: Create a virtual environment

Linux/macOS:
```bash
python -m venv .venv
source .venv/bin/activate
```

Windows:
```cmd
python -m venv .venv
.venv\Scripts\activate
```

## Step 2: Install the project normally

```bash
pip install .
```

This installs only the runtime dependency `requests`.

## Step 3: Check pytest

Linux/macOS:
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

## Step 4: Install development dependencies

```bash
pip install ".[dev]"
```

This installs:
- pytest – Testing
- ruff – Code linting and formatting
- mypy – Static type checking

## Step 5: Check pytest again

Linux/macOS:
```bash
pip list --format=freeze | grep -c "^pytest=="
```

Windows PowerShell:
```powershell
(pip list --format=freeze | Select-String "^pytest==").Count
```

Expected output:
```text
1
```

## Step 6: Run the Python application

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

Successfully separated runtime and developer dependencies using `pyproject.toml`.

A normal installation includes only production dependencies, while the optional `dev` installation includes testing, linting and type-checking tools.

## Industry Application

This approach reduces unnecessary packages in production containers, resulting in smaller container images, fewer dependencies to maintain and a reduced attack surface.