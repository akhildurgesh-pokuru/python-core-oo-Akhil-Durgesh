# Python Dependency Conflict and Resolution

## Aim
To create two local Python packages with conflicting urllib3 dependencies, reproduce the conflict using `pip check`, and resolve it using an updated dependency requirement and `constraints.txt`.

## Requirements
- Python 3
- pip
- Terminal or command prompt

## Packages Used

| Package | Initial dependency |
|---|---|
| legacy-sdk | urllib3<2 |
| modern-sdk | urllib3>=2 |

## Step 1: Create a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
```

Windows:
```cmd
.venv\Scripts\activate
```

## Step 2: Install the conflicting packages

First install the old urllib3 version:

```bash
pip install "urllib3==1.26.18"
```

Install the legacy package:

```bash
pip install --no-deps ./legacy-sdk
```

Install the modern package:

```bash
pip install --no-deps ./modern-sdk
```

## Step 3: Reproduce the conflict

```bash
pip check
```

Expected output:

```text
modern-sdk 1.0 has requirement urllib3>=2, but you have urllib3 1.26.18.
```

## Step 4: Resolve the conflict

Update the legacy SDK dependency in its pyproject.toml:

```toml
dependencies = ["urllib3>=2,<3"]
```

Create `constraints.txt`:

```text
urllib3==2.2.3
```

Install both packages using the constraints file:

```bash
pip install --upgrade --force-reinstall -c constraints.txt ./legacy-sdk ./modern-sdk
```

## Step 5: Verify the solution

```bash
pip check
```

Expected output:

```text
No broken requirements found.
```

Check the installed urllib3 version:

```bash
pip show urllib3
```

Expected version:

```text
Version: 2.2.3
```

## Result

Successfully created two local Python packages, reproduced their dependency conflict, updated the legacy package's dependency compatibility, and used constraints.txt to install a compatible urllib3 version.

## Industry Application

Dependency management prevents incompatible package versions from breaking applications during deployment. Using constraints files helps maintain consistent and predictable dependency versions across development and production environments.