import pandas as pd

# 1. Load the dataset
df = pd.read_csv("network_logs.csv")
df["timestamp"] = pd.to_datetime(df["timestamp"])

print("=== SECURITY ALERT REPORT ===\n")

# -------------------------------------------------
# RULE 1: Detect Brute-Force Attacks (Port 22 SSH)
# -------------------------------------------------
# Filter only FAILED requests on port 22
failed_ssh = df[(df["port"] == 22) & (df["status"] == "FAILED")]

# Count failed attempts per IP address
ssh_counts = failed_ssh["source_ip"].value_counts()

# Flag any IP with 10 or more failed attempts
brute_force_ips = ssh_counts[ssh_counts >= 10]

print("[1] Brute-Force Attack Detection (10+ failed SSH logins):")
if len(brute_force_ips) > 0:
    for ip, count in brute_force_ips.items():
        print(f"  ALERT! IP {ip} had {count} failed SSH attempts.")
else:
    print("  No brute-force attacks detected.")

# -------------------------------------------------
# RULE 2: Detect Port Scans
# -------------------------------------------------
# Count how many DIFFERENT ports each IP tried to access
unique_ports_per_ip = df.groupby("source_ip")["port"].nunique()

# Flag any IP that hit 10 or more unique ports
port_scan_ips = unique_ports_per_ip[unique_ports_per_ip >= 10]

print("\n[2] Port Scan Detection (10+ unique ports hit):")
if len(port_scan_ips) > 0:
    for ip, port_count in port_scan_ips.items():
        print(f"  ALERT! IP {ip} scanned {port_count} different ports.")
else:
    print("  No port scans detected.")

# -------------------------------------------------
# Save suspicious logs to a separate report CSV
# -------------------------------------------------
suspicious_ips = list(brute_force_ips.index) + list(port_scan_ips.index)
suspicious_logs = df[df["source_ip"].isin(suspicious_ips)]
suspicious_logs.to_csv("suspicious_report.csv", index=False)

print(f"\nSaved {len(suspicious_logs)} suspicious log entries to 'suspicious_report.csv'.")