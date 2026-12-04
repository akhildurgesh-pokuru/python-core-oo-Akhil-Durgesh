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

# Format output as shown in sample
ips = sorted(unique_ips)
print(f"ips = {ips}")
print(f"counts = {counts}")
