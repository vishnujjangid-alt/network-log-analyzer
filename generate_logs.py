import random
from datetime import datetime,timedelta
import pandas as pd 

# 1. Setup basic data 
normal_ips = ["192.168.1.10", "192.168.1.12", "192.168.1.15", "192.168.1.20", "192.168.1.25"]
attacker_ips = ["203.0.113.55"] # brute force attacker Ip
scanner_ip = "192.51.100.77" #port Scanner Ip 
comman_ports = [80,443,22,53] #common ports

logs = []
starts_time = datetime(2026,12,29,9,0,0)

for i in range(200):
    timestamp = starts_time + timedelta(seconds=random.randint(1,3600))
    logs.append({
        "timestamp": timestamp.strftime("%Y-%m-%d %H:%M:%S"),
        "source_ip": random.choice(normal_ips),
        "ports" : random.choice(comman_ports),
        "status": random.choice(["SUCCESS","FAILED"], weights=[95,5][0]),
        "bytes_sent": random.randint(200,5000)
        
    })
    
# 2. Add brute force attack logs

attack_start_time = starts_time + timedelta(minutes=25)
for i in range(50):
    timestamp = attack_start_time + timedelta(seconds=i*2)
    logs.append({
        "timestamp" : timestamp.strftime("%Y-%m-%d %H:%M:%S"),
        "source_ip" :attacker_ip ,
        "port" : 22 , 
        "status" :"FAILED",
        "bytes_sent" : random.randint(100,300)
    })
    
scan_time = starts_time + timedelta(minutes= 45)
for port in range(20,45):
    timestamp = scan_time + timedelta(seconds=port)
    logs.append({
        "timestamp" : timestamp.strftime("%Y-%m-%d %H:%M:%S"),
        "source_ip" : scanner_ip,
        "port" : port,
        "status" : "FAILED",
        "bytes_sent" : 64
        })
    
# 3. Save logs to CSV
df = pd.DataFrame(logs)
df = df.sort_values("timestamp").reset_index(drop=True)
df.to_csv("network_logs.csv", index=False)

print(f"Done ! Created network_logs.csv with {len(df)} log entries")