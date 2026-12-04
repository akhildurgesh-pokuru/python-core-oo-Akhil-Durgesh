# Suspicious IP Extraction from Server Logs

A lightweight Python script demonstrating log analysis fundamentals. It parses raw server logs to identify unique IP addresses generating server-side errors (HTTP status `500` and above) and tallies the total error count per IP using **set** and **dictionary comprehensions**.

## Problem Statement

Security analysts often need to isolate problematic traffic from raw web server logs quickly. Given a list of formatted log entries, this script extracts:
1. A sorted list of unique IP addresses responsible for `5xx` server errors.
2. A frequency mapping showing how many errors each flagged IP triggered.

## Prerequisites

* **Python 3.6+** (uses f-strings and standard comprehensions; no external libraries required).

## Usage

1. Save the code to a file named `extract_ips.py`:

```python
logs = [
    '10.0.0.1 GET /home 200',
    '10.0.0.2 POST /pay 500',
    '10.0.0.3 GET /cart 502',
    '10.0.0.2 GET /pay 503',
]

# 1. Parse each line into (ip, status_code)
parsed_logs = [
    (parts[0], int(parts[-1])) for line in logs for parts in [line.split()]
]

# 2. Set comprehension for unique IPs with status >= 500
unique_ips = {ip for ip, status in parsed_logs if status >= 500}

# 3. Dict comprehension for error counts per IP
counts = {
    ip: sum(1 for log_ip, status in parsed_logs if log_ip == ip and status >= 500)
    for ip in unique_ips
}

# Format output
ips = sorted(unique_ips)
print(f"ips = {ips}")
print(f"counts = {counts}")
```

2. Run the script from your terminal:

```bash
python extract_ips.py
```

## Example Input & Output

### Input
```python
[
    '10.0.0.1 GET /home 200',
    '10.0.0.2 POST /pay 500',
    '10.0.0.3 GET /cart 502',
    '10.0.0.2 GET /pay 503',
]
```

### Output
```text
ips = ['10.0.0.2', '10.0.0.3']
counts = {'10.0.0.2': 2, '10.0.0.3': 1}
```

## How It Works

* **Log Parsing:** Each space-delimited log string is split into tokens, extracting the leading IP address (`parts[0]`) and converting the trailing HTTP status code (`parts[-1]`) to an integer.
* **Set Comprehension (`unique_ips`):** Filters entries where `status >= 500` and stores the IP addresses in a `set` to automatically eliminate duplicates.
* **Dictionary Comprehension (`counts`):** Iterates over the deduplicated `unique_ips` set and counts how many `500+` errors each IP produced.
* **Sorting:** Converts the unordered `set` into a sorted `list` for clean, deterministic output.
